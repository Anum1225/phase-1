---
description: "Task list for 001-console-todo-app implementation"
---

# Tasks: 001-console-todo-app

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests optional - not explicitly requested for TDD in spec.

**Organization**: Tasks grouped by user story for independent implementation/testing.

## Format: `[ID] [P?] [Story] Description`
- **[P]**: Parallelizable (different files, no deps)
- **[Story]**: US1, US2, etc. from spec.md

## Path Conventions
- src/, tests/ at repo root per plan.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Initialize project structure and tooling.

- [X] T001 Create directory structure: src/models/, src/services/, src/cli/, tests/unit/, tests/integration/
- [X] T002 Initialize pyproject.toml with Python 3.13+ and pytest dev dependency via UV
- [X] T003 [P] Add .gitignore for Python/UV project

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core model/service/CLI skeleton - blocks all stories.

**⚠️ CRITICAL**: Complete before user stories.

- [X] T004 Implement TodoItem dataclass in src/models/todo_item.py per data-model.md
- [X] T005 Implement TodoService class with all methods (add, get_all, get_by_id, update, mark_complete, delete, count) in src/services/todo_service.py per contracts/todo_service.md
- [ ] T006 Create CLI skeleton with menu loop, input validation, service instantiation in src/cli/main.py per contracts/cli.md

**Checkpoint**: Service CRUD works; basic menu displays/reprompts invalid input.

---

## Phase 3: User Story 1 - Add a Todo Item (Priority: P1) 🎯 MVP

**Goal**: Users add tasks via menu option 1.

**Independent Test**: Launch app, select 1, enter desc, list (option 2) shows new todo.

### Implementation for User Story 1
- [ ] T007 [US1] Implement "Add Todo" menu handler (option 1) calling service.add() with validation in src/cli/main.py
- [ ] T008 [US1] Add success/error messages for add operation per contracts/cli.md

**Checkpoint**: Add works end-to-end, shows in list.

---

## Phase 4: User Story 2 - List All Todos (Priority: P1)

**Goal**: Users view all tasks with ID/status.

**Independent Test**: Add items, select 2, see formatted list [ ]/[x] or "No tasks".

### Implementation for User Story 2
- [ ] T009 [US2] Implement "List Todos" menu handler (option 2) calling service.get_all() with formatting in src/cli/main.py
- [ ] T010 [US2] Handle empty list message

**Checkpoint**: List displays correctly.

---

## Phase 5: User Story 3 - Complete a Todo (Priority: P2)

**Goal**: Mark task complete by ID.

**Independent Test**: Add item, list (unchecked), select 3/5, list shows checked.

### Implementation for User Story 3
- [ ] T011 [US3] Implement "Complete Todo" menu handler (option 3?) calling service.mark_complete() with ID prompt/validation in src/cli/main.py

**Checkpoint**: Complete toggles status.

---

## Phase 6: User Story 4 - Delete a Todo (Priority: P2)

**Goal**: Remove task by ID.

**Independent Test**: Add item, delete by ID, list excludes it.

### Implementation for User Story 4
- [ ] T012 [US4] Implement "Delete Todo" menu handler (option 4) calling service.delete() with ID prompt/validation in src/cli/main.py

**Checkpoint**: Delete removes item.

---

## Phase 7: User Story 5 - Mark Todo Complete (Priority: P3)

**Goal**: Mark complete by ID (duplicate US3, but per spec).

**Independent Test**: Same as US3.

### Implementation for User Story 5
- [ ] T013 [US5] Implement "Mark Complete" menu handler (option 5) calling service.mark_complete() in src/cli/main.py (if distinct from US3)

**Checkpoint**: Mark complete works.

---

## Phase 8: User Story 6 - Update a Todo (Priority: P3)

**Goal**: Edit description by ID.

**Independent Test**: Add item, update desc, list shows new desc.

### Implementation for User Story 6
- [ ] T014 [US6] Implement "Update Todo" menu handler (option 3?) calling service.update() with ID/new desc prompts/validation in src/cli/main.py

**Checkpoint**: Update changes desc.

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Finalize app entrypoint, edge cases, docs.

- [ ] T015 Create __init__.py files in src subdirs if needed
- [ ] T016 Add app entrypoint: if __name__ == "__main__" in src/cli/main.py
- [ ] T017 [P] Handle all edge cases: non-numeric input, empty desc, invalid ID, long desc in CLI handlers
- [ ] T018 Update quickstart.md with run command: uv run python src/cli/main.py
- [ ] T019 Add inline comments/docstrings matching constitution simplicity

---

## Dependencies & Execution Order

### Phase Dependencies
- Setup (1) → Foundational (2) → All User Stories parallel post-2
- Polish after stories

### User Story Dependencies
- All US independent post-Foundational (shared service/CLI)

### Within Story
- Handlers sequential but [P] where possible (none here)

### Parallel Opportunities
- Setup T003 [P]
- User stories parallel after Phase 2
- Polish T017 [P]

## Parallel Example: User Story 1
```
Task: T007 [US1] Add handler src/cli/main.py
Task: T008 [US1] Messages (same file, sequential)
```

## Implementation Strategy

### MVP First (US1)
1. Phase 1+2+3 → MVP: add+list

### Incremental
Add stories sequentially, each testable.

### Parallel Team
Post-Phase 2: assign devs to US3/US4/etc.

## Notes
- Commit per task/group
- Validate checkpoints independently
- No tests tasks (optional)
- Align menu options: 1=add,2=list,3=update,4=delete,5=mark,6=exit per contracts/cli.md