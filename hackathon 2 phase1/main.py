from src.store.todo_store import TodoStore
from src.services.todo_service import (
    TodoService,
    TodoNotFoundError,
    TodoValidationError,
)
from src.cli.renderer import display_menu, display_todos, display_message, display_error
from src.cli.menu import get_menu_choice, get_todo_title, get_todo_id


def main() -> None:
    """Main application loop."""
    store = TodoStore()
    service = TodoService(store)

    while True:
        display_menu()
        choice = get_menu_choice()

        if choice == "1":
            # View Todos
            todos = service.list_todos()
            display_todos(todos)

        elif choice == "2":
            # Add Todo
            title = get_todo_title("Enter todo title: ")
            todo = service.create_todo(title)
            display_message(f'Todo added: "{todo.title}" (ID: {todo.id})', "success")

        elif choice == "3":
            # Update Todo
            todo_id = get_todo_id("Enter todo ID to update: ")
            if todo_id:
                new_title = get_todo_title("Enter new title: ")
                try:
                    service.update_todo(todo_id, new_title)
                    display_message(f"Todo {todo_id} updated: '{new_title}'", "success")
                except TodoNotFoundError as e:
                    display_error(str(e))
                except TodoValidationError as e:
                    display_error(str(e))

        elif choice == "4":
            # Mark Complete
            todo_id = get_todo_id("Enter todo ID to mark complete: ")
            if todo_id:
                try:
                    service.mark_complete(todo_id)
                    display_message(f"Todo {todo_id} marked complete", "success")
                except TodoNotFoundError as e:
                    display_error(str(e))

        elif choice == "5":
            # Delete Todo
            todo_id = get_todo_id("Enter todo ID to delete: ")
            if todo_id:
                try:
                    service.delete_todo(todo_id)
                    display_message(f"Todo {todo_id} deleted", "success")
                except TodoNotFoundError as e:
                    display_error(str(e))

        elif choice == "6":
            # Exit
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nGoodbye!")
