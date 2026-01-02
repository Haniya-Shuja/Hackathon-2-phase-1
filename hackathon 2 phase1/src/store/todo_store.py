from typing import List, Optional
from ..models.todo import Todo


class TodoStore:
    """In-memory storage for Todo items.

    Manages a sequential ID counter and provides CRUD operations
    for Todo entities. All state is lost when application exits.
    """

    def __init__(self):
        self._todos: List[Todo] = []
        self._next_id: int = 1

    def add(self, todo: Todo) -> Todo:
        """Add a new todo to storage and return it.

        Args:
            todo: Todo instance to add (id may be ignored and assigned)

        Returns:
            Todo with assigned ID
        """
        self._todos.append(todo)
        return todo

    def get_by_id(self, id: int) -> Optional[Todo]:
        """Retrieve a todo by its ID.

        Args:
            id: Todo identifier to retrieve

        Returns:
            Todo if found, None otherwise
        """
        index = id - 1
        if 0 <= index < len(self._todos):
            return self._todos[index]
        return None

    def get_all(self) -> List[Todo]:
        """Retrieve all todos in storage.

        Returns:
            List of all todos (empty list if none)
        """
        return self._todos.copy()

    def update(self, id: int, **kwargs) -> Optional[Todo]:
        """Update todo fields by ID.

        Args:
            id: Todo identifier to update
            **kwargs: Fields to update (e.g., title="new title")

        Returns:
            Updated Todo if found, None otherwise
        """
        todo = self.get_by_id(id)
        if todo:
            for key, value in kwargs.items():
                setattr(todo, key, value)
        return todo

    def delete(self, id: int) -> bool:
        """Delete a todo by ID.

        Args:
            id: Todo identifier to delete

        Returns:
            True if deleted, False if not found
        """
        index = id - 1
        if 0 <= index < len(self._todos):
            del self._todos[index]
            return True
        return False

    def mark_complete(self, id: int) -> Optional[Todo]:
        """Mark a todo as completed by ID.

        Args:
            id: Todo identifier to mark complete

        Returns:
            Updated Todo if found, None otherwise
        """
        todo = self.get_by_id(id)
        if todo:
            todo.completed = True
        return todo

    def next_id(self) -> int:
        """Get the next sequential ID for a new todo.

        Returns:
            Next ID to assign (increments internal counter)
        """
        current_id = self._next_id
        self._next_id += 1
        return current_id
