# Feature Specification: Dapr and Kafka Integration (Phase V Part B)

**Feature Branch**: `004-dapr-kafka-integration`  
**Created**: 2026-02-09  
**Status**: Draft  
**Input**: User description: "Phase V Part B: Dapr and Kafka Integration Goal: Convert Phase V Part A features to event-driven architecture Requirements: - Integrate Dapr on Minikube - Setup Kafka (Redpanda or Strimzi) - Implement Pub/Sub for task events - Create Notification microservice - Create Recurring Task microservice - Implement Dapr Jobs API for reminders - Replace direct DB calls with event publishing - Maintain backward compatibility with Part A Technology Stack: - Dapr 1.13+ - Kafka (Redpanda Serverless or Strimzi on K8s) - FastAPI microservices - Minikube for local deployment - Helm charts for Dapr components "

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Real-time Task Notifications (Priority: P1)

As a user, I want to receive notifications when tasks are created or updated, so I can stay informed of changes without manually refreshing.

**Why this priority**: High. This demonstrates the core benefit of the event-driven architecture (decoupling the UI/main service from notification logic).

**Independent Test**: Create a task via the API/UI and verify that a "Notification Service" captures the event and processes it (e.g., logs the notification or sends a mock alert).

**Acceptance Scenarios**:

1. **Given** the Task Service and Notification Service are running, **When** a user creates a new task, **Then** the Notification Service should receive a `TaskCreated` event within 2 seconds.
2. **Given** a task exists, **When** its status is updated to "Completed", **Then** the Notification Service should receive a `TaskUpdated` event containing the status change.

---

### User Story 2 - Automated Recurring Tasks (Priority: P2)

As a user, I want to set tasks to repeat automatically (e.g., daily or weekly), so I don't have to recreate them manually.

**Why this priority**: Medium. Provides significant user value by automating repetitive work, leveraging the new microservice architecture.

**Independent Test**: Define a recurring rule for a task and verify that the "Recurring Task Service" triggers the creation of the next task instance at the scheduled time.

**Acceptance Scenarios**:

1. **Given** a task marked as "Daily Recurring", **When** the scheduled time is reached, **Then** a new instance of that task should be automatically created in the system.
2. **Given** a recurring task, **When** the recurring rule is deleted, **Then** no further instances should be created.

---

### User Story 3 - Scheduled Task Reminders (Priority: P2)

As a user, I want to be reminded of upcoming deadlines, so I can complete my tasks on time.

**Why this priority**: Medium. Improves task completion rates and user engagement.

**Independent Test**: Set a reminder for a task in the future and verify that the system triggers a reminder event at the exact specified time using the scheduling API.

**Acceptance Scenarios**:

1. **Given** a task with a reminder set for 10:00 AM, **When** the system time reaches 10:00 AM, **Then** a reminder notification event should be published.

---

### Edge Cases

- **Event Delivery Failure**: How does the system handle a service being down when an event is published? (Assume: Dapr/Kafka handles retries based on configuration).
- **Duplicate Events**: How does the system ensure a notification isn't sent twice if an event is redelivered? (Assume: Services implement idempotency checks).
- **Network Latency**: What is the impact if the Kafka cluster has high latency? (Assume: Main task operations remain responsive while side-effects like notifications are delayed).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST publish events for all Task CRUD operations (Create, Update, Delete).
- **FR-002**: System MUST implement a standalone Notification Microservice that consumes task events.
- **FR-003**: System MUST implement a Recurring Task Microservice to manage and trigger task repetitions.
- **FR-004**: System MUST support scheduling "Reminder" events that trigger at specific future timestamps.
- **FR-005**: All existing functionality MUST remain operational during and after the transition to an event-driven architecture.
- **FR-006**: Notification delivery MUST be via mock logs for architecture verification.
- **FR-007**: Recurring rules MUST support full CRON expressions for complex scheduling.

### Key Entities *(include if feature involves data)*

- **Task Event**: Represents a change in task state (Action, Task ID, Payload, Timestamp).
- **Recurring Rule**: Defines how and when a task should repeat (Frequency, Interval, End Date).
- **Reminder**: A scheduled notification trigger linked to a specific task and time.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of task changes are successfully published as events to the message bus.
- **SC-002**: Side-effect services (Notification, Recurring) process events with a p95 latency of under 5 seconds from the time of the original task change.
- **SC-003**: System maintains 100% API compatibility with the current frontend and Phase V Part A endpoints.
- **SC-004**: Zero data loss during the transition from direct service calls to event-driven processing.
- **SC-005**: All scheduled reminders trigger within 60 seconds of their target time.