# Tasks: Console Todo App

**Feature**: Console Todo App
**Branch**: 001-console-todo-app
**Generated**: 2025-12-28
**Input**: specs/001-console-todo-app/spec.md, specs/001-console-todo-app/plan.md

## Implementation Strategy

**MVP Approach**: Implement User Story 1 first (Add and View Tasks) to deliver core functionality, then incrementally add other stories.

**Dependencies**: Each user story builds on the foundational components (models and manager).

**Parallel Opportunities**: UI components can be developed in parallel with service layer components after models are established.

## Phase 1: Setup

**Goal**: Initialize project structure and foundational files

- [X] T001 Create src directory structure
- [X] T002 Create src/__init__.py file
- [X] T003 Create src/models.py file
- [X] T004 Create src/todo_manager.py file
- [X] T005 Create src/main.py file
- [X] T006 Create README.md with setup and run instructions
- [X] T007 Create CLAUDE.md with instructions for Claude Code

## Phase 2: Foundational Components

**Goal**: Implement core models and manager that will be used by all user stories

- [X] T008 [P] Implement Task dataclass in src/models.py with id, title, description, completed, created_at
- [X] T009 [P] Implement TodoManager class in src/todo_manager.py with _tasks list and _next_id counter
- [X] T010 [P] Implement add_task method in TodoManager to create new tasks with auto-generated ID and timestamp
- [X] T011 [P] Implement get_all_tasks method in TodoManager to return all tasks
- [X] T012 [P] Implement get_task_by_id method in TodoManager with proper error handling for invalid IDs

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1)

**Goal**: Implement core functionality for adding and viewing tasks

**Independent Test**: Can be fully tested by adding tasks and viewing the list, delivering the fundamental value of task tracking.

- [X] T013 [US1] Implement add task functionality in main.py menu option 1
- [X] T014 [US1] Implement list tasks functionality in main.py menu option 2
- [X] T015 [US1] Add input validation for task title (required field)
- [X] T016 [US1] Format task list display with ID, status emoji, title, and created date
- [X] T017 [US1] Test adding and viewing tasks to verify basic functionality

## Phase 4: User Story 2 - Update and Complete Tasks (Priority: P1)

**Goal**: Implement functionality to update tasks and toggle completion status

**Independent Test**: Can be fully tested by updating task details and toggling completion status, delivering the value of task management.

- [X] T018 [US2] Implement update_task method in TodoManager to modify title or description by ID
- [X] T019 [US2] Implement toggle_complete method in TodoManager to flip completion status by ID
- [X] T020 [US2] Implement update task functionality in main.py menu option 4
- [X] T021 [US2] Implement toggle complete functionality in main.py menu option 6
- [X] T022 [US2] Add input validation for update operations
- [X] T023 [US2] Test updating tasks and toggling completion status

## Phase 5: User Story 3 - View and Delete Specific Tasks (Priority: P2)

**Goal**: Implement functionality to view detailed task information and delete tasks

**Independent Test**: Can be fully tested by viewing task details and deleting tasks, delivering the value of detailed task management.

- [X] T024 [US3] Implement view task details functionality in main.py menu option 3
- [X] T025 [US3] Implement delete_task method in TodoManager to remove tasks by ID
- [X] T026 [US3] Implement delete task functionality in main.py menu option 5
- [X] T027 [US3] Add error handling for invalid task IDs in view/delete operations
- [X] T028 [US3] Format detailed task display with all attributes
- [X] T029 [US3] Test viewing and deleting tasks

## Phase 6: Menu System and Error Handling

**Goal**: Complete the menu interface and implement comprehensive error handling

- [X] T030 Implement main menu loop in main.py with all 7 options (1-7)
- [X] T031 Add quit functionality to menu option 7
- [X] T032 Implement comprehensive error handling for invalid menu choices
- [X] T033 Add error handling for invalid inputs (empty titles, invalid IDs, etc.)
- [X] T034 Ensure application continues running after errors (no crashes)
- [X] T035 Test complete menu flow with all options

## Phase 7: Polish & Cross-Cutting Concerns

**Goal**: Final touches and quality improvements

- [X] T036 Add type hints to all functions in main.py
- [X] T037 Add docstrings to all functions and classes
- [X] T038 Improve user interface formatting and readability
- [X] T039 Test complete application workflow (add, list, view, update, delete, toggle, quit)
- [X] T040 Update README.md with complete usage instructions
- [X] T041 Perform final integration testing of all features

## Dependencies

- **User Story 2** depends on foundational components from Phase 2 (Task model and TodoManager)
- **User Story 3** depends on foundational components from Phase 2 (Task model and TodoManager)
- **Phase 6** (Menu system) depends on all user story implementations

## Parallel Execution Examples

- **Phase 2**: Tasks T008-T012 can be developed in parallel (different components)
- **User Stories**: Once foundational components are complete, US1, US2, and US3 can be developed with some parallelization
- **Phase 7**: Documentation and polish tasks can be done in parallel with functional testing