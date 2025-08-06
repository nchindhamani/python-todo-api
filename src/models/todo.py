from pydantic import BaseModel, Field
from typing import Optional


class TodoBase(BaseModel):
    """Base model for Todo items."""
    name: str = Field(..., description="The name of the todo item")
    description: str = Field(..., description="A description of the todo item")
    priority: int = Field(default=1, ge=1, le=5, description="Priority from 1 (low) to 5 (high)")


class TodoCreate(TodoBase):
    """Model for creating a new Todo item."""
    pass


class TodoUpdate(BaseModel):
    """Model for updating an existing Todo item."""
    name: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[int] = Field(None, ge=1, le=5)


class TodoResponse(TodoBase):
    """Model for Todo item responses."""
    id: str = Field(..., description="Unique identifier for the todo item") 