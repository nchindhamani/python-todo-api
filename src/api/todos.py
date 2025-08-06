from fastapi import APIRouter, HTTPException, status
from typing import List

from src.models.todo import TodoCreate, TodoResponse, TodoUpdate
from src.utils.storage import JSONStorage
from src.utils.logging import setup_logger

# Set up logger
logger = setup_logger("todo_api")

# Create router
router = APIRouter(prefix="/todos", tags=["todos"])

# Initialize storage
storage = JSONStorage()


@router.get("/", response_model=List[TodoResponse])
async def get_todos():
    """Get all todo items."""
    logger.info("Getting all todos")
    return storage.get_all()


@router.get("/{todo_id}", response_model=TodoResponse)
async def get_todo(todo_id: str):
    """Get a todo item by ID."""
    logger.info(f"Getting todo with ID: {todo_id}")
    todo = storage.get_by_id(todo_id)
    if todo is None:
        logger.warning(f"Todo with ID {todo_id} not found")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Todo with ID {todo_id} not found",
        )
    return todo


@router.post("/", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
async def create_todo(todo: TodoCreate):
    """Create a new todo item."""
    logger.info(f"Creating new todo: {todo.name}")
    return storage.create(todo)


@router.put("/{todo_id}", response_model=TodoResponse)
async def update_todo(todo_id: str, todo: TodoUpdate):
    """Update an existing todo item."""
    logger.info(f"Updating todo with ID: {todo_id}")
    updated_todo = storage.update(todo_id, todo)
    if updated_todo is None:
        logger.warning(f"Todo with ID {todo_id} not found")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Todo with ID {todo_id} not found",
        )
    return updated_todo


@router.delete("/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_todo(todo_id: str):
    """Delete a todo item."""
    logger.info(f"Deleting todo with ID: {todo_id}")
    if not storage.delete(todo_id):
        logger.warning(f"Todo with ID {todo_id} not found")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Todo with ID {todo_id} not found",
        )
    return None 