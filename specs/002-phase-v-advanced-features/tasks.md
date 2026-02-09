# Tasks: Phase V Advanced Todo Chatbot Features

**Input**: Design documents from `specs/002-phase-v-advanced-features/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/

**Tests**: Development follows a Test-Driven approach where applicable.

**Organization**: Tasks are grouped by phase and user story to enable incremental delivery.

## Phase 1: Setup (Infrastructure & Structure)

**Purpose**: Initialize the microservices environment and local infrastructure.

- [X] T001 Create services directory structure (todo, notification, recurring, audit) in `services/`
- [X] T002 Initialize FastAPI projects for each service in `services/*/`
- [X] T003 [P] Configure Dapr Pub/Sub component for Kafka in `infrastructure/dapr/pubsub.yaml`
- [X] T004 [P] Configure Dapr State Store for Neon in `infrastructure/dapr/statestore.yaml`
- [ ] T005 [P] Setup Kafka topics (task-events, reminder-events) via Redpanda `rpk` or script
- [X] T006 [P] Create Kubernetes deployment manifests for all services in `infrastructure/k8s/`
- [ ] T007 Initialize Helm chart for local orchestration in `infrastructure/helm/`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Shared logic and core abstractions required by all user stories.

- [X] T008 [P] Define shared Pydantic models for Task and Events in `services/common/models.py`
- [X] T009 [P] Implement Dapr client wrapper for Pub/Sub publishing in `services/common/dapr_client.py`
- [X] T010 Setup Neon DB schema with new fields (priority, tags, due_date, remind_at, recurrence) in `backend/src/models.py`
- [X] T011 Implement Dapr State Store persistence for Chat History in `services/todo-service/src/chat_history.py`

**Checkpoint**: Infrastructure and foundational layers ready.

---

## Phase 3: User Story 1 - Advanced Task Creation & Recurring Logic (Priority: P1) 🎯 MVP

**Goal**: Create tasks with recurrence and automatically generate next instances on completion.

**Independent Test**: Complete a "Daily" task and verify a new one for tomorrow is created in the DB.

- [X] T012 [P] [US1] Update Todo Service to handle `recurring_interval` in `services/todo-service/src/main.py`
- [X] T013 [US1] Implement event publishing on task completion in `services/todo-service/src/main.py`
- [X] T014 [P] [US1] Create Recurring Service listener for `task-event` in `services/recurring-service/src/main.py`
- [X] T015 [US1] Implement recurrence calculation logic in `services/recurring-service/src/engine.py`
- [X] T016 [US1] Implement "Next Task" creation via Dapr Service Invocation in `services/recurring-service/src/main.py`
- [ ] T017 [US1] Add recurrence options to Frontend task form in `frontend/src/components/TaskForm.tsx`

**Checkpoint**: Recurring tasks functional.

---

## Phase 4: User Story 2 - Intelligent Reminders (Priority: P1)

**Goal**: Deliver timely notifications based on `remind_at` time.

**Independent Test**: Set a reminder and verify a `reminder-event` is published at the correct time.

- [X] T018 [P] [US2] Update Todo Service to persist `remind_at` field in `services/todo-service/src/main.py`
- [X] T019 [US2] Implement Dapr Jobs API scheduling in `services/todo-service/src/reminders.py`
- [X] T020 [P] [US2] Create Notification Service callback listener in `services/notification-service/src/main.py`
- [X] T021 [US2] Implement reminder event publishing to Kafka in `services/notification-service/src/main.py`
- [ ] T022 [US2] Add reminder time picker to Frontend in `frontend/src/components/TaskForm.tsx`

**Checkpoint**: Reminders functional via Dapr Jobs.

---

## Phase 5: User Story 3 - Search, Filter, Sort (Priority: P2)

**Goal**: Organize and locate tasks efficiently.

**Independent Test**: Filter by "High" priority and verify only matching tasks appear.

- [ ] T023 [P] [US3] Implement full-text search query in Todo Service `GET /tasks` in `services/todo-service/src/queries.py`
- [ ] T024 [P] [US3] Implement priority and tag filtering in `services/todo-service/src/queries.py`
- [ ] T025 [P] [US3] Implement sorting logic (due date, priority) in `services/todo-service/src/queries.py`
- [ ] T026 [US3] Add Search bar and Filter/Sort UI to Frontend in `frontend/src/components/TaskList.tsx`

**Checkpoint**: Intermediate organization features complete.

---

## Phase 6: User Story 4 - Multi-Device Synchronization (Priority: P3)

**Goal**: Real-time updates across multiple clients.

**Independent Test**: Change task in one browser tab, verify change in another without refresh.

- [ ] T027 [P] [US4] Implement WebSocket manager in Backend in `backend/src/ws_manager.py`
- [ ] T028 [US4] Implement `task-event` consumer in Backend to broadcast via WS in `backend/src/main.py`
- [ ] T029 [US4] Add WebSocket listener to Frontend for real-time state updates in `frontend/src/lib/api.ts`

**Checkpoint**: Real-time synchronization active.

---

## Phase 7: Polish & Audit

**Purpose**: Logging, history, and system-wide improvements.

- [X] T030 [P] Create Audit Service to consume all Kafka topics in `services/audit-service/src/main.py`
- [X] T031 [P] Implement Audit Log persistence in `services/audit-service/src/storage.py`
- [ ] T032 Final E2E validation of all Phase V features using `quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies
1. **Setup (Phase 1)**: Must be first.
2. **Foundational (Phase 2)**: Depends on Phase 1. Blocks US1 and US2.
3. **User Stories (Phase 3-6)**:
   - US1 and US2 can run in parallel after Phase 2.
   - US3 depends on US1/US2 data model updates but can start in parallel for search logic.
   - US4 depends on the event bus being active (Phase 1/2).

### Parallel Opportunities
- Setup of different Dapr components (T003, T004, T006)
- Model definitions and DB schema updates (T008, T010)
- Service-specific development (Todo vs Notification vs Recurring)
- Frontend UI components for different stories (T017, T022, T026)

## Implementation Strategy

1. **MVP (Phase 1-3)**: Focus on Getting the Microservices up and Recurring Tasks working.
2. **Phase 4**: Add Reminders.
3. **Phase 5-6**: Add polish and advanced sync features.
4. **Phase 7**: Finalize Audit and logging.
