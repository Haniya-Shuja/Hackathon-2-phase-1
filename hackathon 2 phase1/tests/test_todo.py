import pytest
import sys
import os

# Ensure project root is in path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.services.todo_service import TodoService, TodoNotFoundError, TodoValidationError
from src.store.todo_store import TodoStore
from src.models.todo import Todo

@pytest.fixture
def todo_service():
    store = TodoStore()
    return TodoService(store)

def test_add_todo(todo_service):
    todo = todo_service.create_todo("Buy groceries")
    assert todo.id == 1
    assert todo.title == "Buy groceries"
    assert not todo.completed

    todos = todo_service.list_todos()
    assert len(todos) == 1
    assert todos[0].title == "Buy groceries"

def test_add_todo_validation(todo_service):
    with pytest.raises(TodoValidationError):
        todo_service.create_todo("   ")

def test_view_todos(todo_service):
    todo_service.create_todo("Task 1")
    todo_service.create_todo("Task 2")
    todos = todo_service.list_todos()
    assert len(todos) == 2
    assert todos[0].title == "Task 1"
    assert todos[1].title == "Task 2"

def test_update_todo(todo_service):
    todo = todo_service.create_todo("Original Title")
    updated_todo = todo_service.update_todo(todo.id, "Updated Title")
    assert updated_todo.title == "Updated Title"

    # Verify persistence
    todos = todo_service.list_todos()
    assert todos[0].title == "Updated Title"

def test_update_todo_not_found(todo_service):
    with pytest.raises(TodoNotFoundError):
        todo_service.update_todo(99, "New Title")

def test_mark_complete(todo_service):
    todo = todo_service.create_todo("Incomplete Task")
    assert not todo.completed

    updated_todo = todo_service.mark_complete(todo.id)
    assert updated_todo.completed

    # Verify persistence
    todos = todo_service.list_todos()
    assert todos[0].completed

def test_mark_complete_not_found(todo_service):
    with pytest.raises(TodoNotFoundError):
        todo_service.mark_complete(99)

def test_delete_todo(todo_service):
    todo = todo_service.create_todo("To be deleted")
    todo_service.delete_todo(todo.id)
    assert len(todo_service.list_todos()) == 0

def test_delete_todo_not_found(todo_service):
    with pytest.raises(TodoNotFoundError):
        todo_service.delete_todo(99)
