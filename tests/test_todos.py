import json
import os
import unittest
import uuid
from fastapi.testclient import TestClient

from src.main import app
from src.models.todo import TodoCreate


class TestTodoEndpoints(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)
        self.test_file = f"test_todos_{uuid.uuid4()}.json"
        
        # Override the storage file path for testing
        from src.api.todos import storage
        storage.file_path = self.test_file
        
        # Create a sample todo for testing
        self.sample_todo = {
            "name": "Test Todo",
            "description": "This is a test todo",
            "priority": 3
        }

    def tearDown(self):
        # Clean up the test file
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_create_todo(self):
        """Test creating a new todo."""
        response = self.client.post("/todos/", json=self.sample_todo)
        self.assertEqual(response.status_code, 201)
        data = response.json()
        self.assertEqual(data["name"], self.sample_todo["name"])
        self.assertEqual(data["description"], self.sample_todo["description"])
        self.assertEqual(data["priority"], self.sample_todo["priority"])
        self.assertTrue("id" in data)
        
        # Save the ID for other tests
        self.todo_id = data["id"]
        return self.todo_id

    def test_get_todos(self):
        """Test getting all todos."""
        # Create a todo first
        self.test_create_todo()
        
        # Get all todos
        response = self.client.get("/todos/")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(isinstance(data, list))
        self.assertGreaterEqual(len(data), 1)

    def test_get_todo(self):
        """Test getting a specific todo."""
        # Create a todo first
        todo_id = self.test_create_todo()
        
        # Get the todo
        response = self.client.get(f"/todos/{todo_id}")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["id"], todo_id)
        self.assertEqual(data["name"], self.sample_todo["name"])

    def test_update_todo(self):
        """Test updating a todo."""
        # Create a todo first
        todo_id = self.test_create_todo()
        
        # Update the todo
        update_data = {"name": "Updated Todo", "priority": 5}
        response = self.client.put(f"/todos/{todo_id}", json=update_data)
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["name"], update_data["name"])
        self.assertEqual(data["priority"], update_data["priority"])
        # Description should remain unchanged
        self.assertEqual(data["description"], self.sample_todo["description"])

    def test_delete_todo(self):
        """Test deleting a todo."""
        # Create a todo first
        todo_id = self.test_create_todo()
        
        # Delete the todo
        response = self.client.delete(f"/todos/{todo_id}")
        self.assertEqual(response.status_code, 204)
        
        # Verify it's gone
        response = self.client.get(f"/todos/{todo_id}")
        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main() 