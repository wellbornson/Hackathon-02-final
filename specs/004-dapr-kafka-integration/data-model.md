# Data Model: Dapr and Kafka Integration

## Entities

### TaskEvent (Message Schema)
Represents a state change in a task, published to the `task-events` topic.

| Field | Type | Description |
|-------|------|-------------|
| event_id | UUID | Unique identifier for the event instance. |
| action | String | One of: `CREATED`, `UPDATED`, `DELETED`, `COMPLETED`. |
| task_id | Integer | ID of the task in the primary database. |
| payload | Object | JSON representation of the task state at the time of event. |
| timestamp | ISO8601 | When the event was published. |
| version | String | Schema version (e.g., "1.0"). |

### RecurringRule
Defines the repetition logic for a task.

| Field | Type | Description |
|-------|------|-------------|
| rule_id | UUID | Unique identifier. |
| parent_task_id | Integer | The "template" task ID. |
| cron_expression | String | Standard CRON expression (e.g., `0 0 * * *` for daily). |
| is_active | Boolean | Whether the rule is currently being processed. |
| last_triggered | ISO8601 | Last time a task was spawned from this rule. |
| next_trigger | ISO8601 | Calculated next execution time. |

### Reminder
A scheduled notification trigger.

| Field | Type | Description |
|-------|------|-------------|
| reminder_id | UUID | Unique identifier. |
| task_id | Integer | Associated task. |
| remind_at | ISO8601 | Targeted time for the reminder. |
| status | String | `PENDING`, `TRIGGERED`, `CANCELLED`. |

## Relationships

- **Task (1) -> (0..1) RecurringRule**: A task may be the source for a recurring series.
- **Task (1) -> (0..N) Reminder**: A task can have multiple reminders (e.g., 1 day before, 1 hour before).
- **TaskEvent (N) -> (1) Task**: Multiple events track the lifecycle of a single task.

## State Transitions

### Recurring Task Flow
1. User sets recurrence on a Task.
2. `Recurring Task Service` stores the rule and calculates `next_trigger`.
3. At `next_trigger`, service publishes a `TaskCreated` event or calls Todo Service API to spawn a new task.
4. `next_trigger` is updated.

### Reminder Flow
1. User sets a reminder time.
2. Todo Service registers a job via Dapr Jobs API.
3. At the specified time, Dapr triggers the `Notification Service`.
4. `Notification Service` logs the reminder and marks it as `TRIGGERED`.
