# Implementation Plan: In-Memory Python Console Todo Application

**Branch**: `001-python-console-todo` | **Date**: 2026-01-02 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-python-console-todo/spec.md`

## Summary

Build a command-line interface Todo application with in-memory storage that enables users to create, view, update, delete, and mark tasks as complete. The application follows a modular architecture with clear separation between CLI presentation, business logic (service layer), and data (model/store), aligning with Phase I constitution requirements for simplicity, clean architecture, and deterministic behavior.

## Technical Context

**Language/Version**: Python 3.13+ (latest stable)
**Primary Dependencies**: None - Python standard library only (per Phase I constraint: no external frameworks)
**Storage**: In-memory (Python list or dict)
**Testing**: Python built-in testing or pytest (optional, Phase I)
**Target Platform**: Any Python 3.13+ environment (Windows, Linux, macOS) via console/terminal
**Project Type**: Single project (console application)
**Performance Goals**: All operations complete within 2 seconds for 100+ tasks (SC-005), <10 seconds per operation (SC-001)
**Constraints**: In-memory only (no files/databases), synchronous execution, single-process, no external frameworks
**Scale/Scope**: Single-user application, 100+ tasks supported, clean code principles

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Phase I Principles Compliance

- ✅ **Simplicity First**: No external frameworks, standard library only, YAGNI principles followed
- ✅ **Clean Architecture**: Clear separation of concerns (CLI, Service, Model/Store layers)
- ✅ **Deterministic Behavior**: All state explicit (in-memory), no hidden state, synchronous execution
- ✅ **Incremental Enhancement**: Phase I independently complete and deliverable as MVP
- ✅ **Production-Readiness**: Not yet required (Phase I is learning/practice, not production)

### Phase I Constraints Compliance

- ✅ **Language**: Python (latest stable) - Using Python 3.13+
- ✅ **Architecture**: Modular, function-based or class-based - Design follows clean architecture
- ✅ **State**: In-memory only (lists/dictionaries) - Using Python list or dict
- ✅ **Input**: Command-line interface - Menu-driven CLI
- ✅ **Output**: Clear, user-friendly console messages - Structured output with clear formatting

### Phase I Strict Constraints Compliance

- ✅ **No databases or file storage** - In-memory only
- ✅ **No external frameworks** - Standard library only
- ✅ **No asynchronous complexity** - Synchronous execution

### Global Constraints Compliance

- ✅ **Code quality enforced** - Clean code principles (SC-007)
- ✅ **Clear documentation** - Docstrings and comments required
- ✅ **No hard-coded secrets** - No secrets required for in-memory app
- ✅ **Error handling explicit** - User-friendly error messages (FR-011)

**RESULT**: ✅ ALL GATES PASS - Proceed to Phase 0 research

## Project Structure

### Documentation (this feature)

```text
specs/001-python-console-todo/
├── spec.md              # Feature specification
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command) - N/A for console app
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── models/
│   └── todo.py          # Todo data model (id, title, completed)
├── services/
│   └── todo_service.py   # Business logic (add, update, delete, complete, list)
├── store/
│   └── todo_store.py     # In-memory storage implementation
├── cli/
│   ├── __init__.py
│   ├── renderer.py        # Console output formatting
│   └── menu.py           # CLI loop and input handling
└── main.py               # Application entry point

tests/
├── unit/
│   ├── test_todo_model.py
│   ├── test_todo_service.py
│   └── test_todo_store.py
└── integration/
    └── test_cli.py       # End-to-end CLI flow testing

pyproject.toml              # UV project configuration
README.md                  # Setup and usage instructions
```

**Structure Decision**: Single project structure with clear layer separation:
- `models/` - Data structures representing Todo items
- `services/` - Business logic layer
- `store/` - Data persistence (in-memory) layer
- `cli/` - Presentation layer (rendering, menu, input handling)
- `main.py` - Application entry point coordinating all layers

This follows clean architecture principles with unidirectional flow: CLI → Service → Store, and Store → Service → CLI for queries.

## Complexity Tracking

> No violations found - all constitution gates passed. Complexity tracking not required.

## Phase 0: Research & Technology Decisions

*(Output to research.md)*

### Research Topics

All technology decisions are clear from Phase I constitution constraints and user requirements. No NEEDS CLARIFICATION items identified.

**Decisions Made**:
1. **Python Standard Library Only** - Per Phase I constraint (no external frameworks)
2. **In-Memory Storage with List** - Simple and efficient for Phase I scope
3. **Function-Based Architecture** - Simpler than classes for this scope, easier for beginners
4. **Synchronous Execution** - Per Phase I constraint (no asynchronous complexity)
5. **Menu-Driven CLI** - Standard pattern for console applications

**Alternatives Considered**:
- Dict-based storage: More complex than list for sequential identifiers, rejected for simplicity
- Class-based architecture: Valid alternative but functions simpler for this scope
- Rich text libraries (rich, click): External frameworks, violates Phase I constraint

**Rationale**: All decisions align with Phase I principles (simplicity, clean architecture, deterministic behavior) and constraints (no external frameworks, in-memory only, synchronous execution).

## Phase 1: Design & Contracts

### Data Model

*(Output to data-model.md)*

**Todo Entity**

```
Todo:
  Fields:
    - id: int (sequential, starting from 1)
    - title: str (1-1000 characters, non-empty)
    - completed: bool (False by default)

  Validation Rules:
    - id: Automatically assigned by store, unique within session
    - title: Must be non-empty string, preserved as-is (special characters allowed)
    - completed: Boolean, defaults to False, can be toggled via operations

  State Transitions:
    Created → (mark_complete) → Completed
    Completed → (mark_complete) → Completed (no-op)
    Any state → (update_title) → Same state with new title
    Any state → (delete) → Removed from store
```

**Store Interface**

```
TodoStore:
  Methods:
    - add(todo: Todo) -> Todo
    - get_by_id(id: int) -> Todo | None
    - get_all() -> List[Todo]
    - update(id: int, **kwargs) -> Todo | None
    - delete(id: int) -> bool (success)
    - mark_complete(id: int) -> Todo | None
    - next_id() -> int (incremental identifier)
```

### Service Layer Design

**TodoService**

```
TodoService(store: TodoStore):
  Methods:
    - create_todo(title: str) -> Todo
      Validates title non-empty, creates Todo with next_id, stores and returns
    - list_todos() -> List[Todo]
      Returns all todos from store
    - update_todo(id: int, title: str) -> Todo | None
      Validates id exists, updates title, returns updated Todo
    - mark_complete(id: int) -> Todo | None
      Validates id exists, toggles completed to True, returns updated Todo
    - delete_todo(id: int) -> bool
      Validates id exists, deletes from store, returns success

  Error Handling:
      Raises TodoNotFoundError for invalid IDs
      Raises TodoValidationError for invalid input (empty title)
```

### CLI Interface Design

**Renderer Module** (`cli/renderer.py`)

```
Functions:
    - display_menu() -> None
      Prints numbered menu options

    - display_todos(todos: List[Todo]) -> None
      Prints formatted todo list with [✓]/[ ] status indicators

    - display_message(message: str, type: str = 'info') -> None
      Prints colored/formatted messages (info, error, success)

    - display_error(message: str) -> None
      Prints error message (alias for display_message with type='error')
```

**Menu Module** (`cli/menu.py`)

```
Functions:
    - get_menu_choice() -> str
      Prompts user, validates input against menu options, returns choice

    - get_todo_title(prompt: str) -> str
      Prompts user for todo title, validates non-empty, returns title

    - get_todo_id(prompt: str) -> int | None
      Prompts user for todo ID, validates integer, returns int or None for invalid

    - confirm_action(prompt: str) -> bool
      Prompts user for yes/no confirmation, returns bool
```

### Contracts

*(Output to contracts/ - N/A for this feature)*

Since this is a pure console application with no external API contracts, the contracts directory will be empty. All "contracts" are defined in the Service Layer interface above (TodoStore, TodoService).

## Phase 1: Quickstart Guide

*(Output to quickstart.md)*

### Setting Up the Development Environment

1. **Prerequisites**
   - Python 3.13+ installed
   - UV package manager (per constraints)

2. **Initialize Project**
   ```bash
   # Create UV project
   uv init --name console-todo

   # Set Python version
   uv python pin 3.13
   ```

3. **Install Dependencies**
   ```bash
   # No external dependencies required (standard library only)
   # UV manages virtual environment automatically
   uv sync
   ```

### Running the Application

```bash
# Activate virtual environment (if needed)
source .venv/bin/activate  # Linux/mac
.venv\Scripts\activate      # Windows

# Run the application
python -m src.main
```

### Sample Session

```
=== Todo App ===

1. View Todos
2. Add Todo
3. Update Todo
4. Mark Complete
5. Delete Todo
6. Exit

Select an option: 2

Enter todo title: Buy groceries

✓ Todo added: "Buy groceries" (ID: 1)

=== Todo App ===

1. View Todos
2. Add Todo
3. Update Todo
4. Mark Complete
5. Delete Todo
6. Exit

Select an option: 1

[ ] 1: Buy groceries

=== Todo App ===

...

Select an option: 4

Enter todo ID to mark complete: 1

✓ Todo 1 marked complete

=== Todo App ===

...

Select an option: 1

[✓] 1: Buy groceries
```

### Project Structure Overview

```
src/
├── models/todo.py        # Todo dataclass
├── services/todo_service.py  # Business logic
├── store/todo_store.py    # In-memory storage
├── cli/
│   ├── renderer.py      # Output formatting
│   └── menu.py         # Input handling
└── main.py              # Entry point
```

### Development Workflow

1. **Start with model**: Define `Todo` dataclass in `models/todo.py`
2. **Add storage**: Implement `TodoStore` with in-memory list in `store/todo_store.py`
3. **Build service**: Implement `TodoService` in `services/todo_service.py`
4. **Create CLI**: Implement `renderer.py` and `menu.py` in `cli/`
5. **Wire together**: Create `main.py` to coordinate all components
6. **Test manually**: Run application and verify all 5 features work

### Clean Code Guidelines

- Use descriptive function names (e.g., `get_todo_title` not `get_input`)
- Single responsibility per function/module
- Add docstrings to all public functions
- Type hints for function signatures
- Keep functions under 20 lines when possible
- Use dataclasses for simple data structures
- Error messages should be actionable and user-friendly
