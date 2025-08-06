import json
import os
import uuid
from typing import Dict, List, Optional

from src.models.todo import TodoCreate, TodoUpdate


class JSONStorage:
    """A simple JSON file-based storage for Todo items."""

    def __init__(self, file_path: str = "todos.json"):
        """Initialize the storage with the given file path."""
        self.file_path = file_path
        self._ensure_file_exists()

    def _ensure_file_exists(self) -> None:
        """Create the storage file if it doesn't exist."""
        if not os.path.exists(self.file_path):
            with open(self.file_path, "w") as f:
                json.dump({}, f)

    def _read_data(self) -> Dict:
        """Read all data from the storage file."""
        with open(self.file_path, "r") as f:
            return json.load(f)

    def _write_data(self, data: Dict) -> None:
        """Write data to the storage file."""
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=2)

    def get_all(self) -> List[Dict]:
        """Get all todo items."""
        data = self._read_data()
        return [{"id": id, **item} for id, item in data.items()]

    def get_by_id(self, item_id: str) -> Optional[Dict]:
        """Get a todo item by its ID."""
        data = self._read_data()
        if item_id not in data:
            return None
        return {"id": item_id, **data[item_id]}

    def create(self, todo: TodoCreate) -> Dict:
        """Create a new todo item."""
        data = self._read_data()
        item_id = str(uuid.uuid4())
        data[item_id] = todo.model_dump()
        self._write_data(data)
        return {"id": item_id, **data[item_id]}

    def update(self, item_id: str, todo: TodoUpdate) -> Optional[Dict]:
        """Update an existing todo item."""
        data = self._read_data()
        if item_id not in data:
            return None

        # Only update fields that are provided
        todo_data = todo.model_dump(exclude_unset=True)
        for key, value in todo_data.items():
            if value is not None:
                data[item_id][key] = value

        self._write_data(data)
        return {"id": item_id, **data[item_id]}

    def delete(self, item_id: str) -> bool:
        """Delete a todo item."""
        data = self._read_data()
        if item_id not in data:
            return False
        del data[item_id]
        self._write_data(data)
        return True 