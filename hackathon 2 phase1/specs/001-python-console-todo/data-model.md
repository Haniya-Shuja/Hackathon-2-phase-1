# Data Model: In-Memory Python Console Todo Application

**Feature**: 001-python-console-todo
**Date**: 2026-01-02
**Source**: Derived from functional requirements and research decisions

## Todo Entity

### Definition

The Todo entity represents a single task in the system. It is implemented as a Python dataclass for simplicity and type safety.

```python
from dataclasses import dataclass

@dataclass
class Todo:
    """Represents a single task in the todo application.

    Attributes:
        id: Unique sequential identifier (starting from 1)
        title: Task description (1-1000 characters, non-empty)
        completed: Completion status (False by default, can be toggled)
    """

    id: int
    title: str
    completed: bool
```

### Fields

| Field | Type | Range/Constraint | Description | Default |
|-------|------|------------------|-------------|----------|
| id | int | Positive integer, sequential starting from 1 | Unique identifier within session | N/A (assigned by store) |
| title | str | 1-1000 characters, non-empty string | Task description | N/A (required on creation) |
| completed | bool | True or False | Completion status | False |

### Validation Rules

**ID Validation**:
- Automatically assigned by `TodoStore.next_id()` - not user-provided
- Must be positive integer (>=1)
- Unique within session (no duplicate IDs)
- Sequential (no gaps in identifier sequence)

**Title Validation**:
- Must be non-empty string (after stripping whitespace)
- Length: 1-1000 characters
- Preserved exactly as entered (no trimming or modification except stripping for validation)
- Special characters are allowed and preserved
- Leading/trailing whitespace is stripped for validation but original may be stored (clarify in implementation)

**Completed Validation**:
- Boolean value (True or False)
- Defaults to False on creation
- Can only transition from False to True via `mark_complete` operation
- No transition from True to False (completed todos stay completed)

### State Transitions

```text
[Created]
    |
    | mark_complete()
    v
[Completed]
    |
    | mark_complete() (no-op)
    v
[Completed]

Any state:
    | update_title(new_title)
    v
[Same state with updated title]

Any state:
    | delete()
    v
[Removed from system]
```

**Transition Rules**:
1. **Creation**: Todo starts in `[Created]` state with `completed=False`
2. **Completion**: `mark_complete()` changes `completed` from False to True
3. **Re-completion**: Calling `mark_complete()` on already-completed todo is a no-op (state remains `[Completed]`)
4. **Update**: `update_title()` preserves current state, only changes title
5. **Deletion**: `delete()` removes todo from system entirely

### Invariants

1. **ID Uniqueness**: No two todos in the same session can have the same ID
2. **ID Sequentiality**: IDs are assigned sequentially (1, 2, 3, ...) with no gaps
3. **Title Non-Empty**: All todos must have non-empty title strings
4. **Completed Monotonicity**: Once a todo is completed, it cannot become incomplete

---

## TodoStore Interface

### Definition

The TodoStore manages the in-memory collection of Todo items. It provides CRUD operations and maintains the sequential ID counter.

```python
from typing import List, Optional
from .todo import Todo

class TodoStore:
    """In-memory storage for Todo items.

    Manages a sequential ID counter and provides CRUD operations
    for Todo entities. All state is lost when application exits.
    """

    def add(self, todo: Todo) -> Todo:
        """Add a new todo to storage and return it.

        Args:
            todo: Todo instance to add (id may be ignored and assigned)

        Returns:
            Todo with assigned ID
        """
        pass

    def get_by_id(self, id: int) -> Optional[Todo]:
        """Retrieve a todo by its ID.

        Args:
            id: Todo identifier to retrieve

        Returns:
            Todo if found, None otherwise
        """
        pass

    def get_all(self) -> List[Todo]:
        """Retrieve all todos in storage.

        Returns:
            List of all todos (empty list if none)
        """
        pass

    def update(self, id: int, **kwargs) -> Optional[Todo]:
        """Update todo fields by ID.

        Args:
            id: Todo identifier to update
            **kwargs: Fields to update (e.g., title="new title")

        Returns:
            Updated Todo if found, None otherwise
        """
        pass

    def delete(self, id: int) -> bool:
        """Delete a todo by ID.

        Args:
            id: Todo identifier to delete

        Returns:
            True if deleted, False if not found
        """
        pass

    def mark_complete(self, id: int) -> Optional[Todo]:
        """Mark a todo as completed by ID.

        Args:
            id: Todo identifier to mark complete

        Returns:
            Updated Todo if found, None otherwise
        """
        pass

    def next_id(self) -> int:
        """Get the next sequential ID for a new todo.

        Returns:
            Next ID to assign (increments internal counter)
        """
        pass
```

### Implementation Details

**Storage Strategy**:
- Use Python list to store Todo instances
- Maintain internal counter (`_next_id: int`) starting at 1
- List index 0 maps to todo ID 1 (1-based user-facing IDs)

**Internal Structure**:
```python
class TodoStore:
    def __init__(self):
        self._todos: List[Todo] = []  # Internal storage
        self._next_id: int = 1        # Next ID to assign
```

**ID Mapping**:
- User-facing ID: 1-based (as specified in requirements)
- Internal list index: 0-based (Python standard)
- Conversion: `list_index = user_id - 1`

---

## Service Layer Exceptions

### Exception Types

```python
class TodoError(Exception):
    """Base exception for todo-related errors."""
    pass


class TodoNotFoundError(TodoError):
    """Raised when attempting to operate on non-existent todo ID."""
    pass


class TodoValidationError(TodoError):
    """Raised when todo data fails validation."""
    pass
```

### Exception Usage

**TodoNotFoundError**:
- Raised by `TodoService` when `get_by_id()` returns None
- Caught by CLI layer and displayed as user-friendly error
- Example: "Error: Todo not found. Please enter a valid todo ID."

**TodoValidationError**:
- Raised by `TodoService` when validation fails (e.g., empty title)
- Caught by CLI layer and displayed as user-friendly error
- Example: "Error: Todo title cannot be empty. Please try again."

---

## Data Flow Examples

### Create Todo Flow

```
User Input (CLI)
    │
    v
[get_todo_title(prompt)] - validate non-empty
    │
    v
[TodoService.create_todo(title)]
    │
    ├─> validate title (raises TodoValidationError if empty)
    ├─> [TodoStore.next_id()] - get next ID
    ├─> create Todo instance (id, title, completed=False)
    └─> [TodoStore.add(todo)]
            │
            v
        Return Todo to CLI
            │
            v
        [display_message("✓ Todo added...")]
```

### View Todos Flow

```
[CLI Menu Option 1 selected]
    │
    v
[TodoService.list_todos()]
    │
    v
[TodoStore.get_all()]
    │
    v
Return List[Todo] to CLI
    │
    v
[display_todos(todos)]
    │
    ├─> If empty list: display "No todos exist"
    └─> If non-empty: format and display each todo with [✓]/[ ] status
```

### Mark Complete Flow

```
[get_todo_id(prompt)] - validate integer
    │
    v
[TodoService.mark_complete(id)]
    │
    ├─> [TodoStore.get_by_id(id)]
    │       │
    │       ├─> None found → raise TodoNotFoundError
    │       └─> Todo found → continue
    ├─> todo.completed = True
    ├─> [TodoStore.update(id, completed=True)]
    └─> Return updated Todo
            │
            v
        [display_message("✓ Todo X marked complete")]
```

---

## Summary

The data model consists of:
1. **Todo Entity**: Simple dataclass with id, title, completed fields
2. **TodoStore**: In-memory storage with CRUD operations and sequential ID management
3. **Custom Exceptions**: TodoNotFoundError and TodoValidationError for business logic errors

All decisions align with:
- **Phase I constraints**: In-memory only, no external frameworks
- **Clean architecture principles**: Clear separation between data, service, and presentation layers
- **Simplicity principle**: Simplest appropriate structures for Phase I scope
- **Success criteria**: Supports 100+ tasks, sequential IDs, all CRUD operations
