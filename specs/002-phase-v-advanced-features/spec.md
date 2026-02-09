# Feature Specification: Phase V Advanced Todo Chatbot Features

**Feature Branch**: `002-phase-v-advanced-features`  
**Created**: 2026-01-31  
**Status**: Draft  
**Input**: User description: "Generate a complete speckit.specify file for the Todo Chatbot app in Phase V. Cover ALL details..."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Advanced Task Creation & Recurring Logic (Priority: P1)

As a user, I want to create tasks with due dates and recurring intervals so that I don't have to manually recreate routine items.

**Why this priority**: Core functionality of Phase V that enables automation.

**Independent Test**: Create a task with "Daily" recurrence. Mark it completed. Verify a new task for tomorrow is automatically created.

**Acceptance Scenarios**:

1. **Given** a user is logged in, **When** they create a task with a "Weekly" recurrence and a due date, **Then** the task is persisted in the database.
2. **Given** a recurring task exists, **When** the user marks it as "Completed", **Then** the system asynchronously generates the next instance of that task with the updated due date.

---

### User Story 2 - Intelligent Reminders (Priority: P1)

As a user, I want to receive push or email notifications at specific times so that I never miss a deadline.

**Why this priority**: Essential for a "Personal Assistant" experience.

**Independent Test**: Set a reminder for 1 minute from now. Verify a notification is received via the Notification Service.

**Acceptance Scenarios**:

1. **Given** a task has a `remind_at` timestamp, **When** that time is reached, **Then** a `reminder-event` is published to Kafka and processed by the Notification Service.

---

### User Story 3 - Powerful Organization (Search, Filter, Sort) (Priority: P2)

As a user, I want to search, filter by priority/tag, and sort my tasks so that I can focus on what matters most.

**Why this priority**: Critical for managing a large volume of tasks (Intermediate features).

**Independent Test**: Search for a keyword present in only 2 of 10 tasks. Verify only those 2 are displayed.

**Acceptance Scenarios**:

1. **Given** 10 tasks with various priorities and tags, **When** the user filters by "High" priority and "Work" tag, **Then** only matching tasks are returned.
2. **Given** a list of tasks, **When** the user sorts by "Due Date", **Then** the tasks are displayed in chronological order.

---

### User Story 4 - Multi-Device Synchronization (Priority: P3)

As a user, I want my task list to stay updated in real-time across my web and mobile clients.

**Why this priority**: Standard expectation for modern cloud-native apps.

**Independent Test**: Open the app in two tabs. Update a task in one. Verify the other tab reflects the change without a manual refresh.

**Acceptance Scenarios**:

1. **Given** multiple active sessions for a user, **When** a task is updated in one session, **Then** a `task-event` is broadcast via Kafka to update all other clients.

### Edge Cases

- **Missed Reminders**: If a service is down when a `remind_at` time is reached, the system must retry or process pending reminders upon recovery.
- **Overlapping Recurrence**: If a user completes a recurring task multiple times in quick succession (e.g., missed days), the system should handle the creation of multiple future instances correctly.
- **Tag Limits**: Handle cases where a user attempts to add an excessive number of tags (e.g., > 20).
- **Timezone Shifts**: Ensure reminders and due dates are handled consistently when users change timezones.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001 (Priorities)**: System MUST support three priority levels: High, Medium, Low.
- **FR-002 (Tags)**: System MUST allow multi-label tagging for tasks.
- **FR-003 (Search)**: System MUST provide full-text search across task titles and descriptions.
- **FR-004 (Filter)**: System MUST allow filtering by priority, tag, and status (Pending/Completed).
- **FR-005 (Sort)**: System MUST allow sorting by due date (Asc/Desc) and priority.
- **FR-006 (Due Dates)**: System MUST allow setting a specific due date and time for any task.
- **FR-007 (Reminders)**: System MUST allow setting a `remind_at` time independent of the due date.
- **FR-008 (Recurrence)**: System MUST support Daily, Weekly, and Monthly recurring intervals.
- **FR-009 (Auto-Recur)**: System MUST automatically create the next task instance upon completion of a recurring task.
- **FR-010 (Notifications)**: System MUST send push/email notifications via a dedicated Notification Service.
- **FR-011 (Audit Log)**: System MUST record all task mutations (Create, Update, Delete, Complete) in an Audit Service.
- **FR-012 (Chat History)**: System MUST persist chatbot conversation history using Dapr State Management to maintain context across sessions.

### Non-Functional Requirements

- **NFR-001 (Scalability)**: System MUST handle 100 concurrent users with minimal latency.
- **NFR-002 (Async Processing)**: Recurring logic and notifications MUST be processed asynchronously via Kafka.
- **NFR-003 (Abstraction)**: System MUST use Dapr building blocks for state management, pub/sub, and secrets.
- **NFR-004 (Infrastructure)**: System MUST be deployable on Minikube (local) and OKE/AKS (cloud).

### Key Entities *(include if feature involves data)*

- **Task**:
  - `id`: Unique identifier (UUID).
  - `title`: Short summary of the task.
  - `description`: Detailed notes.
  - `priority`: Importance level (High, Medium, Low).
  - `tags`: Collection of labels.
  - `due_date`: Optional target completion time.
  - `remind_at`: Optional time to trigger notification.
  - `recurring_interval`: Pattern for repetition (None, Daily, Weekly, Monthly).
  - `status`: Current state (Pending, Completed).
  - `user_id`: Reference to the owner.

## Domain Rules

1. **Recurring Continuity**: A new instance of a recurring task is only created AFTER the previous one is marked as "Completed".
2. **User Isolation**: Users MUST only be able to view, search, and modify their own tasks.
3. **Immutability of Audit**: Audit logs generated via Kafka events are read-only and permanent.

## Kafka Use Cases & Event Schemas

### Kafka Topics
- `task-event`: General task lifecycle events (CREATED, UPDATED, DELETED, COMPLETED).
- `reminder-event`: Specific triggers for the Notification Service.

### Event Schemas
- **task-event**:
  ```json
  {
    "event_id": "UUID",
    "event_type": "CREATED | UPDATED | DELETED | COMPLETED",
    "timestamp": "ISO-8601",
    "user_id": "UUID",
    "task_id": "UUID",
    "payload": { "title": "...", "status": "...", "etc": "..." }
  }
  ```
- **reminder-event**:
  ```json
  {
    "event_id": "UUID",
    "timestamp": "ISO-8601",
    "user_id": "UUID",
    "task_id": "UUID",
    "message": "Reminder: [Task Title] is due soon!",
    "remind_at": "ISO-8601"
  }
  ```

### Use Case Mapping
1. **Reminder System**: Dapr Cron Binding triggers a check; if `remind_at` is reached, `reminder-event` is published.
2. **Recurring Engine**: Recurring Task Service listens for `task-event` (COMPLETED); calculates next date; calls Todo Service.
3. **Audit Log**: Audit Service consumes all `task-event` messages and writes to persistent audit storage.
4. **Real-time Sync**: Frontend listens to a websocket (or Dapr binding) fed by `task-event` stream.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can create a task with all advanced fields in under 30 seconds.
- **SC-002**: 100% of recurring tasks generate their next instance within 5 seconds of completion.
- **SC-003**: 99.9% of reminders are delivered within 60 seconds of the scheduled `remind_at` time.
- **SC-004**: Search and filter operations on 1000 tasks return results in under 500ms.

## Business Constraints
- **Budget**: Use free credits for Neon (PostgreSQL), Redpanda (Kafka), and Oracle OKE.
- **Workflow**: 100% agentic; no manual coding permitted.
- **Timeline**: Individual hackathon project constraints apply.