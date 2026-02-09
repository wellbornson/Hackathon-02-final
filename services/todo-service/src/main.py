from fastapi import FastAPI, HTTPException, Depends, Body
from typing import List, Optional
import json
import uuid
import sys
import os
from datetime import datetime
from pydantic import BaseModel

# Add root directory to sys.path to allow imports from services.common
root_path = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if root_path not in sys.path:
    sys.path.append(root_path)

try:
    from services.common.dapr_client import publish_event
    from services.common.models import TaskBase, TaskEvent, EventType
    from services.todo-service.src.jobs import handle_reminder_job
except ImportError:
    # Fallback
    class TaskBase(BaseModel):
        title: str
        description: Optional[str] = None
        priority: str = "MEDIUM"
        tags: List[str] = []
        due_date: Optional[datetime] = None
        remind_at: Optional[datetime] = None
        recurring_interval: str = "NONE"
    
    def publish_event(topic: str, event_data: dict):
        print(f"MOCK PUBLISH to {topic}: {event_data}")
    
    async def handle_reminder_job(task_id: str, user_id: str):
        print(f"MOCK REMINDER JOB for {task_id}")

app = FastAPI(title="Todo Service")

TOPIC_NAME = "task-events"

@app.post("/tasks")
async def create_task(task: TaskBase):
    task_id = str(uuid.uuid4())
    user_id = "system" # Should come from Auth
    
    # Schedule reminder if remind_at is present
    if task.remind_at:
        # In real app: client.schedule_job(name=f"remind-{task_id}", ...)
        pass
    
    # Publish CREATED event
    event = {
        "event_id": str(uuid.uuid4()),
        "event_type": "CREATED",
        "timestamp": datetime.utcnow().isoformat(),
        "user_id": user_id,
        "task_id": task_id,
        "payload": task.dict()
    }
    
    publish_event(TOPIC_NAME, event)
    
    return {"id": task_id, "status": "created"}

@app.post("/reminder-trigger/{task_id}")
async def reminder_trigger(task_id: str, user_id: str = "system"):
    """
    Callback for Dapr Jobs API to trigger a reminder.
    """
    await handle_reminder_job(task_id, user_id)
    return {"status": "ok"}

@app.patch("/tasks/{task_id}")
async def update_task(task_id: str, task_update: dict):
    # Publish UPDATED event
    event = {
        "event_id": str(uuid.uuid4()),
        "event_type": "UPDATED",
        "timestamp": datetime.utcnow().isoformat(),
        "user_id": "system",
        "task_id": task_id,
        "payload": task_update
    }
    
    publish_event(TOPIC_NAME, event)
    
    return {"id": task_id, "status": "updated"}

@app.delete("/tasks/{task_id}")
async def delete_task(task_id: str):
    # Publish DELETED event
    event = {
        "event_id": str(uuid.uuid4()),
        "event_type": "DELETED",
        "timestamp": datetime.utcnow().isoformat(),
        "user_id": "system",
        "task_id": task_id,
        "payload": None
    }
    
    publish_event(TOPIC_NAME, event)
    
    return {"id": task_id, "status": "deleted"}

@app.post("/tasks/{task_id}/complete")
async def complete_task(task_id: str):
    # Publish COMPLETED event
    event = {
        "event_id": str(uuid.uuid4()),
        "event_type": "COMPLETED",
        "timestamp": datetime.utcnow().isoformat(),
        "user_id": "system",
        "task_id": task_id,
        "payload": {"status": "COMPLETED"}
    }
    
    publish_event(TOPIC_NAME, event)
    
    return {"id": task_id, "status": "completed"}