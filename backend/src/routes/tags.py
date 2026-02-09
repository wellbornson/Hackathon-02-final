from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select
from typing import List

from src.db import get_session
from src.models import Tag, TagBase, Task
from src.auth import get_current_user_id

router = APIRouter(prefix="/api")

def validate_user(user_id: str, current_user: str):
    if user_id != current_user:
        raise HTTPException(status_code=403, detail="Not authorized to access these tags")

@router.get("/{user_id}/tags", response_model=List[Tag])
def list_tags(
    user_id: str,
    session: Session = Depends(get_session),
    current_user: str = Depends(get_current_user_id)
):
    validate_user(user_id, current_user)
    query = select(Tag).where(Tag.user_id == user_id)
    return session.exec(query).all()

@router.post("/{user_id}/tags", response_model=Tag, status_code=201)
def create_tag(
    user_id: str,
    tag: TagBase,
    session: Session = Depends(get_session),
    current_user: str = Depends(get_current_user_id)
):
    validate_user(user_id, current_user)
    
    # Check uniqueness
    existing = session.exec(select(Tag).where(Tag.user_id == user_id, Tag.name == tag.name)).first()
    if existing:
        return existing
        
    db_tag = Tag(**tag.model_dump(), user_id=user_id)
    session.add(db_tag)
    session.commit()
    session.refresh(db_tag)
    return db_tag

@router.delete("/{user_id}/tags/{tag_id}", status_code=204)
def delete_tag(
    user_id: str,
    tag_id: int,
    session: Session = Depends(get_session),
    current_user: str = Depends(get_current_user_id)
):
    validate_user(user_id, current_user)
    tag = session.get(Tag, tag_id)
    if not tag or tag.user_id != user_id:
        raise HTTPException(status_code=404, detail="Tag not found")
        
    session.delete(tag)
    session.commit()
