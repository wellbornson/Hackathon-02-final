from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select
from typing import List, Optional

from src.db import get_session
from src.models import Task, TaskCreate, TaskRead, TaskUpdate, TaskReminder, Tag, TaskTag
from src.auth import get_current_user_id

from dateutil.rrule import rrulestr

router = APIRouter(prefix="/api")

def validate_user(user_id: str, current_user: str):
    if user_id != current_user:
        raise HTTPException(status_code=403, detail="Not authorized to access these tasks")

def validate_recurrence(rule: str):
    try:
        rrulestr(rule)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid recurrence rule format")

@router.post("/{user_id}/tasks", response_model=TaskRead, status_code=201)
def create_task(
    user_id: str,
    task: TaskCreate,
    session: Session = Depends(get_session),
    current_user: str = Depends(get_current_user_id)
):
    validate_user(user_id, current_user)
    
    if task.recurrence_rule:
        validate_recurrence(task.recurrence_rule)
        
    db_task = Task(**task.model_dump(exclude={"reminders", "tags"}), user_id=user_id)
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    
    if task.reminders:
        for remind_at in task.reminders:
            reminder = TaskReminder(task_id=db_task.id, remind_at=remind_at)
            session.add(reminder)
            
    if task.tags:
        for tag_name in task.tags:
            # Find or create tag
            tag = session.exec(select(Tag).where(Tag.name == tag_name, Tag.user_id == user_id)).first()
            if not tag:
                tag = Tag(name=tag_name, user_id=user_id)
                session.add(tag)
                session.commit()
                session.refresh(tag)
            
            # Create link
            task_tag = TaskTag(task_id=db_task.id, tag_id=tag.id)
            session.add(task_tag)
            
    session.commit()
    session.refresh(db_task)
        
    return db_task

from sqlalchemy import case, or_

# ... imports

@router.get("/{user_id}/tasks", response_model=List[TaskRead])
def list_tasks(
    user_id: str,
    status: Optional[str] = Query(None, enum=["pending", "completed"]),
    sort: Optional[str] = Query(None, enum=["asc", "desc"]),
    search: Optional[str] = Query(None),
    priority: Optional[List[str]] = Query(None),
    tags: Optional[List[str]] = Query(None),
    sort_by: Optional[str] = Query(None),
    sort_order: Optional[str] = Query("asc", enum=["asc", "desc"]),
    session: Session = Depends(get_session),
    current_user: str = Depends(get_current_user_id)
):
    validate_user(user_id, current_user)
    query = select(Task).where(Task.user_id == user_id)
    
    if status == "pending":
        query = query.where(Task.completed == False)
    elif status == "completed":
        query = query.where(Task.completed == True)
        
    if search:
        search_filter = f"%{search}%"
        query = query.where(or_(
            Task.title.ilike(search_filter),
            Task.description.ilike(search_filter)
        ))
        
    if priority:
        query = query.where(Task.priority.in_(priority))
        
    if tags:
        # Filter tasks that have at least one of these tags
        query = query.join(Task.tags).where(Tag.name.in_(tags))
        
    # Manual sort override
    if sort_by:
        field = getattr(Task, sort_by, None)
        if field:
            if sort_order == "desc":
                query = query.order_by(field.desc())
            else:
                query = query.order_by(field.asc())
        
    # Default sort logic: Due Date (Asc), Priority (High->Low), Created At (Desc)
    # Priority mapping: high=1, medium=2, low=3
    priority_order = case(
        (Task.priority == "high", 1),
        (Task.priority == "medium", 2),
        (Task.priority == "low", 3),
        else_=4
    )
    
    if not sort_by:
        if sort == "asc":
            query = query.order_by(Task.created_at.asc())
        elif sort == "desc":
            query = query.order_by(Task.created_at.desc())
        else:
            # Default smart sort
            # Null due_dates last
            query = query.order_by(
                Task.due_date.asc().nullslast(),
                priority_order.asc(),
                Task.created_at.desc()
            )
        
    tasks = session.exec(query).all()
    return tasks

@router.get("/{user_id}/tasks/{task_id}", response_model=TaskRead)
def get_task(
    user_id: str,
    task_id: int,
    session: Session = Depends(get_session),
    current_user: str = Depends(get_current_user_id)
):
    validate_user(user_id, current_user)
    task = session.get(Task, task_id)
    if not task or task.user_id != user_id:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.put("/{user_id}/tasks/{task_id}", response_model=TaskRead)
def update_task(
    user_id: str,
    task_id: int,
    task_update: TaskUpdate,
    session: Session = Depends(get_session),
    current_user: str = Depends(get_current_user_id)
):
    validate_user(user_id, current_user)
    db_task = session.get(Task, task_id)
    if not db_task or db_task.user_id != user_id:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task_data = task_update.model_dump(exclude_unset=True, exclude={"reminders", "tags"})
    for key, value in task_data.items():
        setattr(db_task, key, value)
        
    if task_update.reminders is not None:
        # Clear existing unsent reminders to replace with new set
        # In a real app, might want more granular control, but this is simple sync
        existing = session.exec(select(TaskReminder).where(TaskReminder.task_id == task_id, TaskReminder.sent == False)).all()
        for r in existing:
            session.delete(r)
            
        for remind_at in task_update.reminders:
            reminder = TaskReminder(task_id=db_task.id, remind_at=remind_at)
            session.add(reminder)
            
    if task_update.tags is not None:
        # Clear existing tags links (not the tags themselves)
        existing_links = session.exec(select(TaskTag).where(TaskTag.task_id == task_id)).all()
        for link in existing_links:
            session.delete(link)
            
        for tag_name in task_update.tags:
            # Find or create tag
            tag = session.exec(select(Tag).where(Tag.name == tag_name, Tag.user_id == user_id)).first()
            if not tag:
                tag = Tag(name=tag_name, user_id=user_id)
                session.add(tag)
                session.commit()
                session.refresh(tag)
            
            # Create link
            task_tag = TaskTag(task_id=db_task.id, tag_id=tag.id)
            session.add(task_tag)
        
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

@router.delete("/{user_id}/tasks/{task_id}", status_code=204)
def delete_task(
    user_id: str,
    task_id: int,
    session: Session = Depends(get_session),
    current_user: str = Depends(get_current_user_id)
):
    validate_user(user_id, current_user)
    db_task = session.get(Task, task_id)
    if not db_task or db_task.user_id != user_id:
        raise HTTPException(status_code=404, detail="Task not found")
    
    session.delete(db_task)
    session.commit()

@router.patch("/{user_id}/tasks/{task_id}/complete", response_model=TaskRead)
def toggle_complete(
    user_id: str,
    task_id: int,
    completed_data: dict, # Expect {"completed": bool}
    session: Session = Depends(get_session),
    current_user: str = Depends(get_current_user_id)
):
    validate_user(user_id, current_user)
    db_task = session.get(Task, task_id)
    if not db_task or db_task.user_id != user_id:
        raise HTTPException(status_code=404, detail="Task not found")
    
    completed = completed_data.get("completed")
    if completed is not None:
        # Check if we are completing a recurring task
        if completed and not db_task.completed and db_task.recurrence_rule:
            # Generate next occurrence
            try:
                # Use current due_date or created_at as base
                base_date = db_task.due_date or db_task.created_at
                # Ensure base_date is timezone aware for rrule
                if base_date.tzinfo is None:
                    from datetime import timezone
                    base_date = base_date.replace(tzinfo=timezone.utc)
                
                rule = rrulestr(db_task.recurrence_rule, dtstart=base_date)
                next_date = rule.after(datetime.now(base_date.tzinfo))
                
                if next_date:
                    new_task = Task(
                        title=db_task.title,
                        description=db_task.description,
                        priority=db_task.priority,
                        tags=db_task.tags, # Relationship handling might need care, usually copied
                        recurrence_rule=db_task.recurrence_rule,
                        due_date=next_date,
                        user_id=user_id,
                        parent_task_id=db_task.id # Link to completed task
                    )
                    session.add(new_task)
            except Exception as e:
                print(f"Failed to generate recurring task: {e}")

        db_task.completed = completed
        
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task
