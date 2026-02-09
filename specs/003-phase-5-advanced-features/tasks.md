# Tasks: Phase V Part A - Advanced Features

**Input**: Design documents from `/specs/003-phase-5-advanced-features/`
**Prerequisites**: plan.md (required), spec.md (required)

**Organization**: Tasks are grouped by foundational work and user stories to enable incremental delivery.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel
- **[Story]**: Which user story this task belongs to

## Phase 1: Setup

**Purpose**: Project initialization and environment configuration

- [x] T001 Create project structure for new services in services/notification-service and services/recurring-service
- [x] T002 Configure Python dependencies (python-dateutil) in backend/requirements.txt and service requirements
- [x] T003 Setup local development environment for testing multiple microservices

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure and database schema updates

- [x] T004 Create migration script backend/src/migrations/001_phase5_schema.sql adding priority, due_date, recurrence_rule, parent_task_id to tasks table
- [x] T005 [P] Add SQL for tags, task_tags, and task_reminders tables to migration script backend/src/migrations/001_phase5_schema.sql
- [x] T006 Execute migration script against Neon database
- [x] T007 [P] Update Task model in backend/src/models.py with new metadata fields
- [x] T008 [P] Implement Tag and TaskReminder models in backend/src/models.py
- [x] T009 Update Task creation logic in backend/src/routes/tasks.py to handle new fields

---

## Phase 3: User Story 1 - Recurring Tasks (Priority: P1) 🎯 MVP

**Goal**: Automate routine tasks with flexible schedules

**Independent Test**: Create a "Daily" task, mark complete, verify next instance appears for tomorrow

- [x] T010 [US1] Implement RFC 5545 recurrence calculation logic in services/recurring-service/src/recurrence.py
- [x] T011 [US1] Update POST /api/{user_id}/tasks to validate recurrence_rule in backend/src/routes/tasks.py
- [x] T012 [US1] Add logic to trigger next-occurrence generation in backend/src/routes/tasks.py when status is patched to 'completed'
- [x] T013 [US1] Implement recurrence worker in services/recurring-service/src/worker.py that creates next task instance
- [x] T014 [US1] Add recurrence pattern selector to TaskForm in frontend/src/components/TaskForm.tsx

---

## Phase 4: User Story 2 - Due Dates & Reminders (Priority: P1) 🎯 MVP

**Goal**: Time-based task management and proactive notifications

**Independent Test**: Set a reminder for 5 minutes from now, verify notification triggers

- [x] T015 [US2] Update backend/src/routes/tasks.py to support remind_at and reminder offsets
- [x] T016 [US2] Implement reminder checker background job in services/notification-service/src/reminders.py
- [x] T017 [US2] Create Kubernetes CronJob manifest infrastructure/k8s/reminder-job.yaml
- [x] T018 [US2] Add DateTimePicker for due_date in frontend/src/components/TaskForm.tsx
- [x] T019 [US2] Implement browser notification permission and trigger in frontend/src/lib/notifications.ts

---

## Phase 5: User Story 3 - Priority Management (Priority: P2)

**Goal**: Visual differentiation and sorting by importance

- [x] T020 [US3] Implement priority field validation in backend/src/routes/tasks.py
- [x] T021 [US3] Add priority selector (High, Medium, Low) to frontend/src/components/TaskForm.tsx
- [x] T022 [US3] Add priority badges and color coding to frontend/src/components/TaskCard.tsx
- [x] T023 [US3] Update default sort order to Due Date then Priority in backend/src/routes/tasks.py

---

## Phase 6: User Story 4 - Tags & Categories (Priority: P2)

**Goal**: Flexible organization via user-defined labels

- [x] T024 [US4] Implement Tag CRUD endpoints in backend/src/routes/tags.py
- [x] T025 [US4] Update Task CRUD logic to manage many-to-many associations in backend/src/routes/tasks.py
- [x] T026 [US4] Create TagInput component with autocomplete in frontend/src/components/TagInput.tsx
- [x] T027 [US4] Add tag badges to TaskCard in frontend/src/components/TaskCard.tsx

---

## Phase 7: User Story 5 - Search Functionality (Priority: P2)

**Goal**: Fast retrieval of tasks by keyword

- [x] T028 [US5] Implement PostgreSQL tsvector search on title and description in backend/src/routes/tasks.py
- [x] T029 [US5] Add search query parameter handling to list tasks API in backend/src/routes/tasks.py
- [x] T030 [US5] Create SearchBar component with debounce in frontend/src/components/SearchBar.tsx
- [x] T031 [US5] Integrate SearchBar into TaskList view in frontend/src/app/tasks/page.tsx

---

## Phase 8: User Story 6 - Sort & Filter (Priority: P3)

**Goal**: Enhanced list management via multi-criteria operations

- [x] T032 [US6] Extend backend/src/routes/tasks.py to support sort_by and sort_order parameters
- [x] T033 [US6] Implement filter logic for priority and tags in backend/src/routes/tasks.py
- [x] T034 [US6] Create FilterPanel sidebar in frontend/src/components/FilterPanel.tsx
- [x] T035 [US6] Connect FilterPanel state to task list API calls in frontend/src/app/tasks/page.tsx

---

## Phase 9: Polish & Chatbot Integration

**Purpose**: Exposing advanced features through the AI interface

- [x] T036 Update Chatbot MCP tools in frontend/src/components/Chatbot.tsx to support new metadata
- [x] T037 Add natural language examples for recurring tasks and reminders to Chatbot instructions
- [x] T038 Conduct final E2E validation of recurring task chains and reminder delivery
- [x] T039 Update user documentation in docs/advanced-features.md

---

## Dependencies & Execution Order

### Phase Dependencies

1. **Phase 1 (Setup)**: No dependencies.
2. **Phase 2 (Foundational)**: Depends on Phase 1. **BLOCKS** all user stories.
3. **Phase 3-7 (User Stories)**: Depend on Phase 2. Can proceed in parallel after foundation is set.
4. **Phase 8 (Sort & Filter)**: Depends on Phase 5 and 6 (Priority and Tags fields).
5. **Phase 9 (Polish)**: Depends on all User Stories completion.

### Story Completion Order

- **US1 & US2 (P1)**: Highest priority for MVP.
- **US3, US4, US5 (P2)**: Next incremental value.
- **US6 (P3)**: Final UX optimization.

---

## Implementation Strategy

### MVP First (User Story 1 & 2)

1. Complete Setup and Foundational database work.
2. Implement Recurring Tasks (US1).
3. Implement Due Dates & Reminders (US2).
4. **STOP and VALIDATE**: Verify that tasks can be scheduled and repeated automatically.

### Incremental Delivery

1. Add Priority Management (US3).
2. Add Tagging system (US4).
3. Add Search (US5).
4. Add Advanced Filtering/Sorting (US6).
5. Integrate with Chatbot.