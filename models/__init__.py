"""Модели данных системы учёта обучения персонала."""
from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field


class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    login: str = Field(index=True)
    full_name: str
    email: str = Field(index=True)
    password_hash: str
    role: str = Field(default="employee")
    status: str = Field(default="active")
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)


class Course(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: Optional[str] = Field(default=None)
    type: str = Field(default="Профессиональный")
    category: str = Field(default="Общее")
    duration_modules: int = Field(default=0)
    is_active: bool = Field(default=True)
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)


class CourseUpdate(SQLModel):
    """Тело для PUT (как EventUpdate в ПЗ №7)."""
    title: Optional[str] = None
    description: Optional[str] = None
    type: Optional[str] = None
    category: Optional[str] = None
    duration_modules: Optional[int] = None
    is_active: Optional[bool] = None


class Assignment(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    employee_id: int
    course_id: int
    deadline: str
    status: str = Field(default="assigned")
    assigned_by: int
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)


class CourseProgress(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    employee_id: int
    course_id: int
    percent: int = Field(default=0)
    status: str = Field(default="in_progress")
    updated_at: Optional[datetime] = Field(default_factory=datetime.utcnow)


class TestAttempt(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    employee_id: int
    course_id: int
    score: int = Field(default=0)
    passed: bool = Field(default=False)
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)


class Certificate(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    employee_id: int
    course_id: int
    issued_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    file_url: Optional[str] = Field(default=None)


class TrainingRequest(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    employee_id: int
    course_id_or_text: str
    justification: str
    status: str = Field(default="pending")
    reviewed_by: Optional[int] = Field(default=None)
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)


class Notification(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    recipient_id: int
    type: str
    text: str
    status: str = Field(default="sent")
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)