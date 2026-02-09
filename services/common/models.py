from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum

class Priority(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"

class Status(str, Enum):
    PENDING = "PENDING"
    COMPLETED = "COMPLETED"

class RecurringInterval(str, Enum):
    NONE = "NONE"
    DAILY = "DAILY"
    WEEKLY = "WEEKLY"
    MONTHLY = "MONTHLY"

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    priority: Priority = Priority.MEDIUM
    tags: List[str] = []
    due_date: Optional[datetime] = None
    remind_at: Optional[datetime] = None
    recurring_interval: RecurringInterval = RecurringInterval.NONE

class Task(TaskBase):
    id: str
    user_id: str
    status: Status = Status.PENDING
    created_at: datetime
    updated_at: datetime

class EventType(str, Enum):
    CREATED = "CREATED"
    UPDATED = "UPDATED"
    DELETED = "DELETED"
    COMPLETED = "COMPLETED"

class TaskEvent(BaseModel):
    event_id: str
    event_type: EventType
    timestamp: datetime
    user_id: str
    task_id: str
    payload: Optional[dict] = None
