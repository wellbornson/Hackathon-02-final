# Tasks: Dapr and Kafka Integration (Phase V Part B)

**Input**: Design documents from `/specs/004-dapr-kafka-integration/`
**Prerequisites**: plan.md (required), spec.md (required)

**Organization**: Tasks are grouped by foundational infrastructure and user stories.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel
- **[Story]**: Which user story this task belongs to

## Phase 1: Setup

**Purpose**: Infrastructure initialization and environment configuration

- [x] T001 Create `infrastructure/helm/redpanda-values.yaml` for Redpanda configuration
- [ ] T002 Deploy Redpanda to Minikube using Helm
- [ ] T003 Initialize Dapr on Minikube (`dapr init -k`)
- [x] T004 Create `infrastructure/dapr/pubsub.yaml` defining the Kafka pubsub component
- [x] T005 Create `infrastructure/dapr/statestore.yaml` defining the Redis statestore component
- [x] T006 [P] Scaffold `services/notification-service` structure (Dockerfile, requirements.txt, src/main.py)
- [x] T007 [P] Scaffold `services/recurring-service` structure (Dockerfile, requirements.txt, src/main.py)
- [x] T008 Update `services/todo-service/requirements.txt` to include `dapr-ext-fastapi` and `cloudevents`

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Shared logic and Event Publishing implementation

- [x] T009 Define `TaskEvent` schemas in `services/common/models.py`
- [x] T010 Update `services/common/dapr_client.py` to include helper methods for publishing events
- [x] T011 Update `services/todo-service/src/main.py` to publish `TaskCreated` event on task creation
- [x] T012 Update `services/todo-service/src/main.py` to publish `TaskUpdated` event on task update
- [x] T013 Update `services/todo-service/src/main.py` to publish `TaskDeleted` event on task deletion
- [ ] T014 Verify `todo-service` publishes events using Dapr dashboard or Redpanda logs (Independent Test)

---

## Phase 3: User Story 1 - Real-time Task Notifications (Priority: P1)

**Goal**: Decouple notification logic using Pub/Sub

**Independent Test**: Create a task and verify `notification-service` logs the event.

- [x] T015 [US1] Implement Dapr Pub/Sub subscription in `services/notification-service/src/main.py`
- [x] T016 [US1] Implement event handler for `TaskCreated` in `services/notification-service/src/handlers.py`
- [x] T017 [US1] Implement event handler for `TaskUpdated` in `services/notification-service/src/handlers.py`
- [x] T018 [US1] Add logging logic to simulate notification delivery per FR-006 in `services/notification-service/src/services.py`
- [x] T019 [US1] Create `infrastructure/k8s/notification-service.yaml` deployment manifest
- [ ] T020 [US1] Deploy `notification-service` to Minikube and verify subscription

---

## Phase 4: User Story 2 - Automated Recurring Tasks (Priority: P2)

**Goal**: Automate task repetition using Dapr Jobs API

**Independent Test**: Create a recurring task and wait for the Dapr Job to trigger the next instance creation.

- [x] T021 [US2] Update `services/recurring-service/requirements.txt` to include Dapr SDK
- [x] T022 [US2] Implement Dapr Jobs API client in `services/recurring-service/src/scheduler.py`
- [x] T023 [US2] Subscribe `recurring-service` to `TaskCreated` event in `services/recurring-service/src/main.py`
- [x] T024 [US2] Implement logic to check if `TaskCreated` event contains recurrence rule in `services/recurring-service/src/handlers.py`
- [x] T025 [US2] Implement Job handler that calls `POST /tasks` on `todo-service` to create the next instance
- [x] T026 [US2] Create `infrastructure/k8s/recurring-service.yaml` deployment manifest
- [ ] T027 [US2] Deploy `recurring-service` to Minikube and verify job scheduling

---

## Phase 5: User Story 3 - Scheduled Task Reminders (Priority: P2)

**Goal**: Timely reminders using Dapr Jobs API

**Independent Test**: Set a reminder and verify `notification-service` receives the `ReminderDue` event.

- [x] T028 [US3] Update `services/todo-service/src/main.py` to schedule a Dapr Job when `remind_at` is present
- [x] T029 [US3] Implement Dapr Job handler in `services/todo-service/src/jobs.py` that publishes `ReminderDue` event
- [x] T030 [US3] Update `services/notification-service/src/main.py` to subscribe to `ReminderDue` event
- [x] T031 [US3] Implement handler for `ReminderDue` in `services/notification-service/src/handlers.py`
- [ ] T032 [US3] Verify reminder flow (Schedule -> Job Trigger -> Event Publish -> Notification)

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Stabilization and Documentation

- [ ] T033 Verify all services are running and healthy in Minikube (`kubectl get pods`)
- [ ] T034 Conduct End-to-End test: Create recurring task -> Verify notification -> Verify next instance created
- [x] T035 Update `README.md` with instructions for running the Dapr/Kafka stack
- [x] T036 Update `specs/architecture.md` to reflect the new Event-Driven Architecture

## Dependencies & Execution Order

### Phase Dependencies

1. **Phase 1 (Setup)**: Blocks everything.
2. **Phase 2 (Foundational)**: Blocks US1, US2, US3.
3. **Phase 3 (Notifications)**: Independent.
4. **Phase 4 (Recurring)**: Independent.
5. **Phase 5 (Reminders)**: Independent, but conceptually related to US2 (uses Jobs).
6. **Phase 6 (Polish)**: Runs last.

### Story Completion Order

- **US1**: P1 (Core value prop of event-driven).
- **US2**: P2 (High value automation).
- **US3**: P2 (Engagement feature).

## Implementation Strategy

### MVP First (User Story 1)

1. Get the infrastructure up (Redpanda/Dapr).
2. Get `todo-service` publishing events.
3. Get `notification-service` consuming events.
4. Verify the async flow.

### Incremental Delivery

1. Add `recurring-service` for US2.
2. Add scheduling logic to `todo-service` for US3.