from typing import List
from ..models.todo import Todo
from ..store.todo_store import TodoStore


class TodoError(Exception):
    """Base exception for todo-related errors."""
    pass


class TodoNotFoundError(TodoError):
    """Raised when attempting to operate on non-existent todo ID."""
    pass


class TodoValidationError(TodoError):
    """Raised when todo data fails validation."""
    pass


class TodoService:
    """Business logic for todo operations."""

    def __init__(self, store: TodoStore):
        self.store = store

    def create_todo(self, title: str) -> Todo:
        """Create a new todo.

        Args:
            title: The title for the new todo

        Returns:
            The created Todo instance

        Raises:
            TodoValidationError: If title is empty after stripping
        """
        title = title.strip()
        if not title:
            raise TodoValidationError("Todo title cannot be empty.")

        todo_id = self.store.next_id()
        todo = Todo(id=todo_id, title=title, completed=False)
        return self.store.add(todo)

    def list_todos(self) -> List[Todo]:
        """Get all todos.

        Returns:
            List of all Todo instances
        """
        return self.store.get_all()

    def update_todo(self, id: int, title: str) -> Todo:
        """Update todo title.

        Args:
            id: The ID of the todo to update
            title: The new title for the todo

        Returns:
            The updated Todo instance

        Raises:
            TodoNotFoundError: If todo ID does not exist
            TodoValidationError: If title is empty after stripping
        """
        todo = self.store.get_by_id(id)
        if not todo:
            raise TodoNotFoundError(f"Todo {id} not found.")

        title = title.strip()
        if not title:
            raise TodoValidationError("Todo title cannot be empty.")

        return self.store.update(id, title=title)

    def mark_complete(self, id: int) -> Todo:
        """Mark a todo as completed.

        Args:
            id: The ID of the todo to mark complete

        Returns:
            The updated Todo instance

        Raises:
            TodoNotFoundError: If todo ID does not exist
        """
        todo = self.store.get_by_id(id)
        if not todo:
            raise TodoNotFoundError(f"Todo {id} not found.")

        return self.store.mark_complete(id)

    def delete_todo(self, id: int) -> bool:
        """Delete a todo.

        Args:
            id: The ID of the todo to delete

        Returns:
            True if deleted successfully

        Raises:
            TodoNotFoundError: If todo ID does not exist
        """
        todo = self.store.get_by_id(id)
        if not todo:
            raise TodoNotFoundError(f"Todo {id} not found.")

        return self.store.delete(id)
