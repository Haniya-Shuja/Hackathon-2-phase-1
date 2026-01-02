from typing import Optional


def get_menu_choice() -> str:
    """Get and validate menu choice from user.

    Returns:
        Valid menu choice string (1-6)
    """
    valid_choices = {"1", "2", "3", "4", "5", "6"}

    while True:
        choice = input("\nSelect an option: ").strip()
        if choice in valid_choices:
            return choice
        print("Invalid choice. Please enter a number between 1 and 6.")


def get_todo_title(prompt: str) -> str:
    """Get and validate todo title from user.

    Args:
        prompt: The prompt to display to the user

    Returns:
        Valid non-empty todo title
    """
    while True:
        title = input(prompt).strip()
        if title:
            return title
        print("Todo title cannot be empty. Please try again.")


def get_todo_id(prompt: str) -> Optional[int]:
    """Get and validate todo ID from user.

    Args:
        prompt: The prompt to display to the user

    Returns:
        Valid positive todo ID, or None if input is empty
    """
    while True:
        id_str = input(prompt).strip()

        if not id_str:
            return None

        try:
            todo_id = int(id_str)
            if todo_id > 0:
                return todo_id
            print("Todo ID must be a positive number.")
        except ValueError:
            print("Please enter a valid number.")


def confirm_action(prompt: str) -> bool:
    """Get confirmation from user.

    Args:
        prompt: The prompt to display to the user

    Returns:
        True if user confirms, False otherwise
    """
    while True:
        response = input(prompt + " (y/n): ").strip().lower()
        if response == "y":
            return True
        elif response == "n":
            return False
        print("Please enter 'y' or 'n'.")
