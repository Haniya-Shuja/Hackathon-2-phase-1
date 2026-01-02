from typing import List
from ..models.todo import Todo


def display_menu() -> None:
    """Display the main menu."""
    print("\n=== Todo App ===")
    print("1. View Todos")
    print("2. Add Todo")
    print("3. Update Todo")
    print("4. Mark Complete")
    print("5. Delete Todo")
    print("6. Exit")


def display_todos(todos: List[Todo]) -> None:
    """Display all todos with status indicators.

    Args:
        todos: List of Todo instances to display
    """
    if not todos:
        print("\nNo todos exist.")
        return

    print()
    for todo in todos:
        status = "[X]" if todo.completed else "[ ]"
        print(f"{status} {todo.id}: {todo.title}")


def display_message(message: str, message_type: str = "info") -> None:
    """Display a message.

    Args:
        message: The message to display
        message_type: Type of message ("info", "error", "success")
    """
    if message_type == "error":
        print(f"\nError: {message}")
    elif message_type == "success":
        print(f"\nSuccess: {message}")
    else:
        print(f"\n{message}")


def display_error(message: str) -> None:
    """Display an error message.

    Args:
        message: The error message to display
    """
    display_message(message, "error")
