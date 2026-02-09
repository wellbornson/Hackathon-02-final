from typing import Optional, List
from sqlmodel import Field, SQLModel, Relationship
from datetime import datetime
from pydantic import EmailStr
from enum import Enum

class PriorityEnum(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"

# Junction table for Many-to-Many relationship between Task and Tag
class TaskTag(SQLModel, table=True):
    __tablename__ = "task_tags"
    id: Optional[int] = Field(default=None, primary_key=True)
    task_id: int = Field(foreign_key="tasks.id")
    tag_id: int = Field(foreign_key="tags.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)

class TagBase(SQLModel):
    name: str = Field(index=True)
    color: Optional[str] = None

class Tag(TagBase, table=True):
    __tablename__ = "tags"
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    tasks: List["Task"] = Relationship(back_populates="tags", link_model=TaskTag)

class TaskReminderBase(SQLModel):
    remind_at: datetime
    sent: bool = Field(default=False)

class TaskReminder(TaskReminderBase, table=True):
    __tablename__ = "task_reminders"
    id: Optional[int] = Field(default=None, primary_key=True)
    task_id: int = Field(foreign_key="tasks.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    task: "Task" = Relationship(back_populates="reminders")

class UserBase(SQLModel):
    email: EmailStr = Field(unique=True, index=True)
    name: str

class User(UserBase, table=True):
    __tablename__ = "users"
    id: Optional[int] = Field(default=None, primary_key=True)
    hashed_password: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

class UserCreate(UserBase):
    password: str

class UserRead(UserBase):
    id: int
    created_at: datetime

class UserLogin(SQLModel):
    email: EmailStr
    password: str

class Token(SQLModel):
    access_token: str
    token_type: str

class TaskBase(SQLModel):
    title: str = Field(index=True)
    description: Optional[str] = None
    priority: str = Field(default="medium") # stored as string, validated as enum in logic
    due_date: Optional[datetime] = None
    recurrence_rule: Optional[str] = None # RFC 5545 string
    completed: bool = Field(default=False)

class Task(TaskBase, table=True):
    __tablename__ = "tasks"
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    parent_task_id: Optional[int] = Field(default=None, foreign_key="tasks.id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    tags: List[Tag] = Relationship(back_populates="tasks", link_model=TaskTag)
    reminders: List[TaskReminder] = Relationship(back_populates="task")
    parent_task: Optional["Task"] = Relationship(sa_relationship_kwargs={"remote_side": "Task.id"})

class TaskCreate(TaskBase):
    reminders: Optional[List[datetime]] = None
    tags: Optional[List[str]] = None

class TaskRead(TaskBase):
    id: int
    user_id: str
    created_at: datetime
    updated_at: datetime
    tags: List[Tag] = []
    reminders: List[TaskReminder] = []

class TaskUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[str] = None
    due_date: Optional[datetime] = None
    recurrence_rule: Optional[str] = None
    completed: Optional[bool] = None
    reminders: Optional[List[datetime]] = None
    tags: Optional[List[str]] = None