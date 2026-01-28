from pydantic import BaseModel
from typing import Optional
from datetime import datetime


# Base schema
class TodoBase(BaseModel):
    title: str
    description: Optional[str] = None


# Create request
class TodoCreate(TodoBase):
    pass


# Update request
class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    is_completed: Optional[bool] = None


# Response schema
class TodoResponse(TodoBase):
    id: int
    is_completed: bool
    created_at: datetime

    class Config:
        orm_mode = True
