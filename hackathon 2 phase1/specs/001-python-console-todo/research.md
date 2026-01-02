# Research & Technology Decisions

**Feature**: In-Memory Python Console Todo Application (Phase I)
**Date**: 2026-01-02

## Overview

All technology decisions for Phase I are derived from constitutional Phase I constraints and user requirements. No NEEDS CLARIFICATION items identified - all requirements are clear and can be resolved using standard practices.

## Technology Decisions

### 1. Python Standard Library Only

**Decision**: Use Python 3.13+ standard library only. No external dependencies or frameworks.

**Rationale**:
- Phase I constitution constraint explicitly prohibits external frameworks
- Simplifies dependency management and project setup
- Reduces learning curve for target audience (beginner Python developers)
- Forces focus on clean code principles rather than framework-specific patterns
- Ensures application runs anywhere Python 3.13+ is available

**Alternatives Considered**:
- **Rich/Text libraries** (rich, click, prompt_toolkit): Rejected - violates "no external frameworks" constraint
- **Third-party CLI frameworks** (typer, argparse extras): Rejected - violates constraint, adds unnecessary complexity
- **Build with dependencies**: Rejected - Phase I explicitly requires simplicity and no external frameworks

**Conclusion**: Standard library only is mandated by Phase I constraints and aligns with simplicity principles.

---

### 2. In-Memory Storage with Python List

**Decision**: Store todos in a Python list with sequential indexing.

**Rationale**:
- Phase I constraint: "in-memory only (no files, no databases)"
- List provides natural sequential indexing (0-based) for todo IDs (can map to 1-based for user)
- Simple, well-understood data structure for target audience
- Efficient for Phase I scope (100+ tasks, all operations O(1) or O(n))
- Easy to debug and test - state is explicit and inspectable

**Alternatives Considered**:
- **Dict with ID as key**: Rejected - adds complexity of key management, list is simpler for sequential IDs
- **Object-oriented collection (custom class)**: Rejected - over-engineering for Phase I scope, violates YAGNI
- **Linked list or other structures**: Rejected - no performance benefit for Phase I scope, adds complexity

**Conclusion**: Python list is simplest appropriate structure for sequential, in-memory storage.

---

### 3. Function-Based Architecture

**Decision**: Use function-based architecture over class-based architecture for core logic.

**Rationale**:
- Simpler for beginner Python developers to understand and test
- Easier to compose and refactor for Phase I scope
- Functions naturally support single responsibility principle
- Lower cognitive load than understanding classes, methods, and OOP patterns
- Still allows for clean architecture principles (separation of concerns)

**Alternatives Considered**:
- **Class-based architecture**: Valid alternative but rejected for Phase I - classes add complexity (self, methods, inheritance) that isn't needed yet
- **Functional programming patterns**: Rejected - adds complexity with lambda, map/filter for Phase I scope

**Conclusion**: Function-based architecture is simpler and sufficient for Phase I scope. Phase II+ can introduce classes when needed for web application complexity.

---

### 4. Synchronous Execution

**Decision**: Use synchronous, blocking I/O for all operations.

**Rationale**:
- Phase I constraint explicitly prohibits asynchronous complexity
- Console I/O is naturally blocking and synchronous
- Simpler to reason about and debug - execution flow is linear
- No performance issues for Phase I scope (100+ tasks, single user)
- Predictable behavior (constitutional principle III)

**Alternatives Considered**:
- **Async/await**: Rejected - violates Phase I constraint, adds complexity without benefit
- **Threading**: Rejected - violates constraint, unnecessary for single-user console app

**Conclusion**: Synchronous execution is mandated by Phase I constraints and aligns with deterministic behavior principle.

---

### 5. Menu-Driven CLI Pattern

**Decision**: Implement menu-driven CLI with numbered options (1-6) for selecting actions.

**Rationale**:
- Standard pattern for console applications, familiar to users
- Simple to implement with input() and if/elif/else or match/case
- Reduces user error by constraining input to valid choices
- Easy to extend (add new menu options without breaking existing flow)
- Aligns with success criteria (95% of users complete first task in <2 minutes)

**Alternatives Considered**:
- **Command-line arguments** (subcommands like `add`, `delete`): Valid alternative but rejected - menu is simpler for beginners
- **Interactive prompts with free-form input**: Rejected - more complex validation needed, menu is simpler
- **TUI (Text User Interface)** with keyboard navigation: Rejected - requires external frameworks, violates Phase I constraint

**Conclusion**: Menu-driven CLI is simplest appropriate pattern for Phase I scope and target audience.

---

## Architecture Patterns

### Clean Architecture Principles

**Decision**: Separate code into distinct layers with clear data flow.

**Layers**:
1. **Presentation Layer** (`cli/`) - Handles input/output, user interaction
2. **Service Layer** (`services/`) - Business logic, validation
3. **Data Layer** (`models/`, `store/`) - Data structures and storage

**Flow**:
- **Write operations**: Input → CLI → Service → Store → Confirmation → CLI Output
- **Read operations**: CLI → Service → Store → CLI Output

**Rationale**:
- Aligns with constitutional principle II (Clean Architecture)
- Enables independent testing of each layer
- Prevents tight coupling between presentation and business logic
- Makes code easier to understand and modify
- Supports incremental enhancement (Phase II+ can add web UI by replacing presentation layer)

### Separation of Concerns

**Decision**: Each module has single, well-defined responsibility.

**Module Responsibilities**:
- `models/todo.py` - Data structure definition only
- `store/todo_store.py` - In-memory storage implementation only
- `services/todo_service.py` - Business logic and validation only
- `cli/renderer.py` - Output formatting only
- `cli/menu.py` - Input handling and validation only
- `main.py` - Orchestration only (coordinate layers, no business logic)

**Rationale**:
- Single responsibility principle (clean code)
- Easier to test each concern independently
- Clearer code organization and navigation
- Supports beginner understanding of modular design

---

## Data Structures

### Todo Entity

**Decision**: Use Python dataclass for Todo entity.

```python
@dataclass
class Todo:
    id: int
    title: str
    completed: bool
```

**Rationale**:
- Built-in type hints and __repr__ generation
- Simple, declarative syntax
- Easy to serialize/debug (natural string representation)
- No boilerplate code compared to traditional class

**Alternatives Considered**:
- **NamedTuple**: Valid alternative, but dataclass more readable and extensible
- **Dictionary**: Rejected - loses type safety, harder to debug
- **Traditional class**: Rejected - unnecessary boilerplate for simple data structure

---

## Error Handling Strategy

**Decision**: Use custom exceptions for business logic errors, user-friendly messages for presentation.

**Error Types**:
- `TodoNotFoundError` - Invalid todo ID
- `TodoValidationError` - Invalid input (empty title)

**Rationale**:
- Separates business logic errors from system exceptions
- Enables clear error handling patterns in service layer
- Service layer raises exceptions, CLI layer catches and displays user-friendly messages
- Maintains separation of concerns (CLI doesn't need to know validation rules)

**User-Friendly Messages**:
- "Error: Todo not found. Please enter a valid todo ID."
- "Error: Todo title cannot be empty. Please try again."

---

## Testing Approach

**Decision**: Manual testing for Phase I (automated tests optional).

**Rationale**:
- Phase I is beginner-focused learning/practice project
- Manual testing of CLI flows is straightforward
- Focus on code clarity and clean architecture first
- Phase II+ will introduce automated tests for web application
- Reduces complexity for target audience

**Testing Strategy**:
- Test each user story independently
- Verify all acceptance scenarios from spec
- Check edge cases (empty title, invalid ID, 100+ tasks)
- Validate success criteria (performance, error message clarity)

---

## Summary

All technology decisions align with:
- **Phase I constitutional constraints**: No external frameworks, in-memory only, synchronous execution
- **Core principles**: Simplicity first, clean architecture, deterministic behavior
- **Target audience needs**: Beginner Python developers, learning clean code
- **Success criteria**: Performance, usability, code quality

No NEEDS CLARIFICATION items - all requirements clear from context and constraints. Ready for Phase I design and implementation.
