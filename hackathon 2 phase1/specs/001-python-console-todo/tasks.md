---

description: "Task list for feature implementation"
---

# Tasks: In-Memory Python Console Todo Application

**Input**: Design documents from `/specs/001-python-console-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan
- [ ] T002 Initialize Python project with UV dependencies
- [ ] T003 [P] Configure Python 3.13+ version in pyproject.toml

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Create Todo dataclass with id, title, completed fields in src/models/todo.py
- [ ] T005 [P] Create TodoError, TodoNotFoundError, TodoValidationError exceptions in src/services/todo_service.py
- [ ] T006 Implement TodoStore class with add, get_by_id, get_all, update, delete, mark_complete, next_id methods in src/store/todo_store.py
- [ ] T007 Implement TodoService class with create_todo, list_todos, update_todo, mark_complete, delete_todo methods in src/services/todo_service.py (depends on T004, T005, T006)
- [ ] T008 [P] Create display_menu, display_todos, display_message, display_error functions in src/cli/renderer.py
- [ ] T009 [P] Create get_menu_choice, get_todo_title, get_todo_id, confirm_action functions in src/cli/menu.py
- [ ] T010 Create src/cli/__init__.py file
- [ ] T011 Create src/models/__init__.py file
- [ ] T012 Create src/services/__init__.py file
- [ ] T013 Create src/store/__init__.py file

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create and View Todos (Priority: P1) 🎯 MVP

**Goal**: Users can create new tasks and view a list of all tasks in console

**Independent Test**: Can be fully tested by launching application, adding 2-3 tasks with different descriptions, and verifying all tasks appear correctly in list view with sequential identifiers.

### Implementation for User Story 1

- [ ] T014 [US1] Wire create_todo and list_todos service methods in main.py entry point
- [ ] T015 [US1] Implement add todo menu option in main.py (depends on T014)
- [ ] T016 [US1] Implement view todos menu option in main.py (depends on T014)
- [ ] T017 [US1] Create main event loop with menu display and choice handling in main.py (depends on T015, T016)
- [ ] T018 [US1] Add empty state handling for view todos in main.py
- [ ] T019 [US1] Add success message for add todo in main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Mark Todos Complete (Priority: P2)

**Goal**: Users can mark existing tasks as completed to track progress

**Independent Test**: Can be fully tested by creating 3 tasks, marking 1 as complete, and verifying task list shows completed status for only the marked task while others remain incomplete.

### Implementation for User Story 2

- [ ] T020 [US2] Wire mark_complete service method to main.py
- [ ] T021 [US2] Implement mark complete menu option in main.py (depends on T020)
- [ ] T022 [US2] Add error handling for invalid todo IDs in mark complete flow (depends on T021)
- [ ] T023 [US2] Add no-op handling for already-completed todos in mark complete flow (depends on T021)
- [ ] T024 [US2] Add success message for mark complete in main.py
- [ ] T025 [US2] Update display_todos to show [✓]/[ ] status indicators in src/cli/renderer.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Modify and Remove Todos (Priority: P3)

**Goal**: Users can update task descriptions and delete tasks they no longer need

**Independent Test**: Can be fully tested by creating 3 tasks, updating 1, deleting 1, and verifying task list correctly shows 2 tasks (1 original, 1 modified) with no references to deleted task.

### Implementation for User Story 3

- [ ] T026 [US3] Wire update_todo and delete_todo service methods to main.py
- [ ] T027 [US3] Implement update todo menu option in main.py (depends on T026)
- [ ] T028 [US3] Implement delete todo menu option in main.py (depends on T026)
- [ ] T029 [US3] Add error handling for invalid todo IDs in update and delete flows (depends on T027, T028)
- [ ] T030 [US3] Add completion status preservation in update todo flow (depends on T027)
- [ ] T031 [US3] Add success messages for update and delete in main.py
- [ ] T032 [US3] Add exit menu option with graceful shutdown in main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T033 [P] Create README.md with setup and usage instructions
- [ ] T034 Code cleanup and refactoring to follow clean code guidelines
- [ ] T035 Add docstrings to all public functions in all modules
- [ ] T036 Add type hints to all function signatures
- [ ] T037 Run quickstart.md validation - test all 5 features manually
- [ ] T038 Test edge cases: empty title validation, invalid ID handling, 100+ tasks performance
- [ ] T039 Test application restart behavior (should start with empty task list)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-5)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Phase 6)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Models before services
- Services before endpoints/main.py integration
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All functions within a module marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all functions for User Story 1 together:
Task: "Wire create_todo and list_todos service methods in main.py"
Task: "Wire add todo service method to main.py"
Task: "Wire view todos service method to main.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
