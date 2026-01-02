# Quickstart: In-Memory Python Console Todo Application

**Feature**: 001-python-console-todo
**Phase**: I - In-Memory Console App (Python)
**Date**: 2026-01-02

This guide helps you set up, run, and understand the Phase I Console Todo Application.

## Prerequisites

### Required Tools

- **Python 3.13+**: Latest stable Python version
- **UV Package Manager**: For project initialization and dependency management
  - Install UV: `pip install uv` or follow [official installation guide](https://github.com/astral-sh/uv)

### Verify Installation

```bash
# Check Python version (must be 3.13+)
python --version

# Check UV installation
uv --version
```

## Setup Development Environment

### 1. Initialize UV Project

Navigate to your project directory and create a new UV project:

```bash
# Navigate to project root (if not already there)
cd "C:\Users\fattani computer\Desktop\hackathon 2 phase1"

# Initialize UV project
uv init --name console-todo
```

This creates:
- `pyproject.toml` - Project configuration
- `.python-version` - Python version pinning
- `src/` - Source code directory
- `tests/` - Tests directory
- `.venv/` - Virtual environment (created automatically)

### 2. Pin Python Version

Set Python to version 3.13 (latest stable):

```bash
uv python pin 3.13
```

This ensures consistent Python version across environments.

### 3. Install Dependencies

Phase I uses **no external dependencies** - only Python standard library:

```bash
# Sync dependencies (creates/updates virtual environment)
uv sync
```

Since there are no external dependencies, this command simply creates the virtual environment with Python 3.13.

### 4. Verify Project Structure

Your project should now look like:

```text
.
├── .venv/                   # Virtual environment (auto-created)
├── src/
│   └── console_todo/         # Default UV project structure
│       └── __init__.py
├── tests/
│   └── __init__.py
└── pyproject.toml              # Project configuration
```

## Running the Application

### Start the Application

```bash
# Activate virtual environment (optional, UV handles this automatically)
.venv\Scripts\activate      # Windows
source .venv/bin/activate  # Linux/mac

# Run the application
python -m src.main
```

**Note**: UV automatically manages the virtual environment, so activation is often unnecessary.

### Application Menu

When launched, you'll see:

```
=== Todo App ===

1. View Todos
2. Add Todo
3. Update Todo
4. Mark Complete
5. Delete Todo
6. Exit

Select an option: _
```

## Sample Usage Session

### Step 1: Add Your First Todo

```
Select an option: 2

Enter todo title: Buy groceries

✓ Todo added: "Buy groceries" (ID: 1)
```

### Step 2: View Your Todos

```
Select an option: 1

[ ] 1: Buy groceries
```

**Status Indicators**:
- `[ ]` - Incomplete todo
- `[✓]` - Completed todo

### Step 3: Add More Todos

```
Select an option: 2

Enter todo title: Call mom

✓ Todo added: "Call mom" (ID: 2)
```

```
Select an option: 2

Enter todo title: Finish Python project

✓ Todo added: "Finish Python project" (ID: 3)
```

### Step 4: View All Todos

```
Select an option: 1

[ ] 1: Buy groceries
[ ] 2: Call mom
[ ] 3: Finish Python project
```

### Step 5: Mark a Todo Complete

```
Select an option: 4

Enter todo ID to mark complete: 1

✓ Todo 1 marked complete
```

### Step 6: View Updated Todo List

```
Select an option: 1

[✓] 1: Buy groceries
[ ] 2: Call mom
[ ] 3: Finish Python project
```

### Step 7: Update a Todo

```
Select an option: 3

Enter todo ID to update: 2
Enter new title: Call mom about birthday

✓ Todo 2 updated: "Call mom about birthday"
```

### Step 8: Delete a Todo

```
Select an option: 5

Enter todo ID to delete: 3

✓ Todo 3 deleted
```

### Step 9: Final View and Exit

```
Select an option: 1

[✓] 1: Buy groceries
[ ] 2: Call mom about birthday
```

```
Select an option: 6

Goodbye!
```

## Project Architecture

### Code Structure

```text
src/
├── models/
│   └── todo.py              # Todo dataclass (id, title, completed)
├── services/
│   └── todo_service.py        # Business logic (add, update, delete, list)
├── store/
│   └── todo_store.py          # In-memory storage (list of Todo)
├── cli/
│   ├── renderer.py            # Console output formatting
│   └── menu.py                # Input handling and validation
└── main.py                     # Application entry point
```

### Layer Responsibilities

**1. Models (`models/`)**
- Define data structures
- Todo dataclass with id, title, completed fields

**2. Store (`store/`)**
- In-memory storage implementation
- CRUD operations on Todo items
- Maintains sequential ID counter

**3. Services (`services/`)**
- Business logic layer
- Validation rules (non-empty titles, valid IDs)
- Coordinates between CLI and Store

**4. CLI (`cli/`)**
- Presentation layer
- User input handling and validation
- Console output formatting and messages

**5. Main (`main.py`)**
- Application entry point
- Coordinates all layers
- Main event loop (menu → action → repeat)

### Data Flow

```
User Input
    │
    v
[CLI Layer] - menu.py (validate input)
    │
    v
[Service Layer] - todo_service.py (business logic)
    │
    v
[Store Layer] - todo_store.py (in-memory operations)
    │
    v
[CLI Layer] - renderer.py (display results)
    │
    v
User Output
```

## Development Workflow

### Phase 1: Create the Model (10 minutes)

Create `src/models/todo.py`:

```python
from dataclasses import dataclass

@dataclass
class Todo:
    """Represents a single task in the todo application."""

    id: int
    title: str
    completed: bool
```

**Test**: Import and create a Todo instance in Python REPL.

### Phase 2: Create the Store (15 minutes)

Create `src/store/todo_store.py`:

```python
from typing import List, Optional
from ..models.todo import Todo

class TodoStore:
    """In-memory storage for Todo items."""

    def __init__(self):
        self._todos: List[Todo] = []
        self._next_id: int = 1

    def add(self, todo: Todo) -> Todo:
        self._todos.append(todo)
        return todo

    def get_by_id(self, id: int) -> Optional[Todo]:
        # Convert 1-based ID to 0-based index
        index = id - 1
        if 0 <= index < len(self._todos):
            return self._todos[index]
        return None

    def get_all(self) -> List[Todo]:
        return self._todos.copy()

    def update(self, id: int, **kwargs) -> Optional[Todo]:
        todo = self.get_by_id(id)
        if todo:
            for key, value in kwargs.items():
                setattr(todo, key, value)
        return todo

    def delete(self, id: int) -> bool:
        index = id - 1
        if 0 <= index < len(self._todos):
            del self._todos[index]
            return True
        return False

    def mark_complete(self, id: int) -> Optional[Todo]:
        todo = self.get_by_id(id)
        if todo:
            todo.completed = True
        return todo

    def next_id(self) -> int:
        current_id = self._next_id
        self._next_id += 1
        return current_id
```

**Test**: Create a TodoStore instance, add a few todos, retrieve and update them.

### Phase 3: Create the Service (20 minutes)

Create `src/services/todo_service.py`:

```python
from typing import List, Optional
from ..models.todo import Todo
from ..store.todo_store import TodoStore


class TodoError(Exception):
    """Base exception for todo-related errors."""
    pass


class TodoNotFoundError(TodoError):
    """Raised when operating on non-existent todo ID."""
    pass


class TodoValidationError(TodoError):
    """Raised when todo data fails validation."""
    pass


class TodoService:
    """Business logic for todo operations."""

    def __init__(self, store: TodoStore):
        self.store = store

    def create_todo(self, title: str) -> Todo:
        """Create a new todo."""
        title = title.strip()
        if not title:
            raise TodoValidationError("Todo title cannot be empty.")

        todo_id = self.store.next_id()
        todo = Todo(id=todo_id, title=title, completed=False)
        return self.store.add(todo)

    def list_todos(self) -> List[Todo]:
        """Get all todos."""
        return self.store.get_all()

    def update_todo(self, id: int, title: str) -> Todo:
        """Update todo title."""
        todo = self.store.get_by_id(id)
        if not todo:
            raise TodoNotFoundError(f"Todo {id} not found.")

        title = title.strip()
        if not title:
            raise TodoValidationError("Todo title cannot be empty.")

        return self.store.update(id, title=title)

    def mark_complete(self, id: int) -> Todo:
        """Mark a todo as completed."""
        todo = self.store.get_by_id(id)
        if not todo:
            raise TodoNotFoundError(f"Todo {id} not found.")

        return self.store.mark_complete(id)

    def delete_todo(self, id: int) -> bool:
        """Delete a todo."""
        todo = self.store.get_by_id(id)
        if not todo:
            raise TodoNotFoundError(f"Todo {id} not found.")

        return self.store.delete(id)
```

**Test**: Create a TodoService with TodoStore, test all methods with valid and invalid inputs.

### Phase 4: Create the CLI (30 minutes)

Create `src/cli/renderer.py`:

```python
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
    """Display all todos with status indicators."""
    if not todos:
        print("\nNo todos exist.")
        return

    print()
    for todo in todos:
        status = "[✓]" if todo.completed else "[ ]"
        print(f"{status} {todo.id}: {todo.title}")


def display_message(message: str, message_type: str = "info") -> None:
    """Display a message."""
    if message_type == "error":
        print(f"\nError: {message}")
    elif message_type == "success":
        print(f"\n✓ {message}")
    else:
        print(f"\n{message}")


def display_error(message: str) -> None:
    """Display an error message."""
    display_message(message, "error")
```

Create `src/cli/menu.py`:

```python
from typing import Optional


def get_menu_choice() -> str:
    """Get and validate menu choice from user."""
    valid_choices = {"1", "2", "3", "4", "5", "6"}

    while True:
        choice = input("\nSelect an option: ").strip()
        if choice in valid_choices:
            return choice
        print("Invalid choice. Please enter a number between 1 and 6.")


def get_todo_title(prompt: str) -> str:
    """Get and validate todo title from user."""
    while True:
        title = input(prompt).strip()
        if title:
            return title
        print("Todo title cannot be empty. Please try again.")


def get_todo_id(prompt: str) -> Optional[int]:
    """Get and validate todo ID from user."""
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
```

### Phase 5: Wire Everything Together (15 minutes)

Create `src/main.py`:

```python
from store.todo_store import TodoStore
from services.todo_service import (
    TodoService,
    TodoNotFoundError,
    TodoValidationError,
)
from cli.renderer import display_menu, display_todos, display_message, display_error
from cli.menu import get_menu_choice, get_todo_title, get_todo_id


def main() -> None:
    """Main application loop."""
    store = TodoStore()
    service = TodoService(store)

    while True:
        display_menu()
        choice = get_menu_choice()

        if choice == "1":
            todos = service.list_todos()
            display_todos(todos)

        elif choice == "2":
            title = get_todo_title("Enter todo title: ")
            todo = service.create_todo(title)
            display_message(f'Todo added: "{todo.title}" (ID: {todo.id})', "success")

        elif choice == "3":
            todo_id = get_todo_id("Enter todo ID to update: ")
            if todo_id:
                new_title = get_todo_title("Enter new title: ")
                try:
                    service.update_todo(todo_id, new_title)
                    display_message(f"Todo {todo_id} updated: '{new_title}'", "success")
                except TodoNotFoundError as e:
                    display_error(str(e))

        elif choice == "4":
            todo_id = get_todo_id("Enter todo ID to mark complete: ")
            if todo_id:
                try:
                    service.mark_complete(todo_id)
                    display_message(f"Todo {todo_id} marked complete", "success")
                except TodoNotFoundError as e:
                    display_error(str(e))

        elif choice == "5":
            todo_id = get_todo_id("Enter todo ID to delete: ")
            if todo_id:
                try:
                    service.delete_todo(todo_id)
                    display_message(f"Todo {todo_id} deleted", "success")
                except TodoNotFoundError as e:
                    display_error(str(e))

        elif choice == "6":
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nGoodbye!")
```

### Phase 6: Test the Application (15 minutes)

Run the application and test all features:

```bash
python -m src.main
```

**Test Checklist**:
- [ ] Add a todo (try empty title first, should reject)
- [ ] View todos (try with 0 todos, should show message)
- [ ] Add 3-4 more todos
- [ ] View all todos (verify sequential IDs)
- [ ] Mark 2 todos as complete
- [ ] View todos (verify [✓] status indicator)
- [ ] Update a todo title
- [ ] Delete a todo
- [ ] View remaining todos
- [ ] Try invalid operations (invalid ID, empty title)
- [ ] Exit application

## Clean Code Guidelines

### Naming Conventions

- **Functions**: Use descriptive names with verbs (e.g., `get_todo_id`, `display_todos`)
- **Classes**: Use PascalCase (e.g., `TodoService`, `TodoStore`)
- **Variables**: Use snake_case for local variables (e.g., `todo_id`, `new_title`)
- **Constants**: Use UPPER_SNAKE_CASE (e.g., `MAX_TITLE_LENGTH` if needed)

### Function Design

- **Single Responsibility**: Each function does one thing well
- **Short Functions**: Keep under 20 lines when possible
- **Clear Names**: Function names should describe what they do, not how
- **Type Hints**: Add type hints to all function signatures
- **Docstrings**: Add docstrings to all public functions and classes

### Error Messages

- **Be Specific**: Explain what went wrong and why
- **Be Actionable**: Tell user how to fix the issue
- **Be Consistent**: Use similar phrasing for similar errors

**Examples**:
- ✅ "Error: Todo 5 not found. Please enter a valid todo ID."
- ✅ "Todo title cannot be empty. Please try again."
- ❌ "Invalid input"

### Comments

- **Use Docstrings, Not Inline Comments**: Prefer docstrings over `# comments` for function documentation
- **Comment "Why", Not "What"**: Explain reasoning behind complex logic, not what the code does
- **Keep Code Self-Documenting**: If you need a comment to explain what code does, refactor for clarity

## Troubleshooting

### Common Issues

**Issue**: "Module not found" error when running `python -m src.main`

**Solution**: Ensure you're in the project root (where `pyproject.toml` is located).

**Issue**: "Python version too old" error

**Solution**: Run `uv python pin 3.13` to ensure correct Python version.

**Issue**: "Todo not found" error for valid ID

**Solution**: Check if you deleted a todo earlier. IDs are 1-based sequential.

**Issue**: Application won't start

**Solution**: Ensure all files are in correct directories and have proper imports. Check for typos in file names.

## Next Steps

After completing Phase I:

1. **Review Code**: Ensure it follows clean code principles
2. **Test Thoroughly**: Verify all acceptance scenarios from specification
3. **Refactor**: Simplify complex code, improve naming
4. **Document**: Add README.md with setup and usage instructions
5. **Prepare for Phase II**: Consider how to migrate to web application

## Resources

- [Python Documentation](https://docs.python.org/3.13/)
- [UV Package Manager](https://github.com/astral-sh/uv)
- [Clean Code by Robert C. Martin](https://www.oreilly.com/library/view/clean-code-a-handbook-of-agile-software-craftsmanship/9780136083238/)
- [Python Type Hints](https://docs.python.org/3.13/library/typing.html)
