# Data Model: Phase V Advanced Todo Chatbot Features

## Entities

### 1. Task (Relational - PostgreSQL)
Main entity for storing task information.

| Field | Type | Description |
|-------|------|-------------|
| `id` | UUID | Primary Key |
| `user_id` | UUID | Owner Reference |
| `title` | String | Task title |
| `description`| Text | Optional details |
| `priority` | Enum | HIGH, MEDIUM, LOW |
| `status` | Enum | PENDING, COMPLETED |
| `due_date` | DateTime | Deadline |
| `remind_at` | DateTime | Scheduled notification time |
| `recurring_interval` | Enum | NONE, DAILY, WEEKLY, MONTHLY |
| `tags` | Array[String]| Multi-label support |
| `created_at` | DateTime | Timestamp |
| `updated_at` | DateTime | Timestamp |

### 2. Conversation State (Key-Value - Dapr State)
Stored as JSON blobs for chatbot context.

**Key:** `chat_history:{user_id}`

| Field | Type | Description |
|-------|------|-------------|
| `user_id` | UUID | Key |
| `messages` | Array[Object]| History of user/bot interactions |
| `last_context`| Object | Extracted intent/entities for next turn |

### 3. Audit Log (Event Store)
Read-only log of all actions.

| Field | Type | Description |
|-------|------|-------------|
| `id` | UUID | Primary Key |
| `task_id` | UUID | Referenced task |
| `user_id` | UUID | Performing user |
| `action` | String | CREATED, UPDATED, COMPLETED, etc. |
| `changes` | JSONB | Diff of what changed |
| `timestamp` | DateTime | Event time |

## Event Schemas (Kafka)

### `task-event`
Topic: `task-events`
```json
{
  "type": "io.dapr.event.task.v1",
  "source": "/services/todo-service",
  "data": {
    "action": "COMPLETED",
    "task": {
      "id": "UUID",
      "user_id": "UUID",
      "recurring_interval": "WEEKLY",
      "due_date": "2026-01-31T10:00:00Z"
    }
  }
}
```

### `reminder-event`
Topic: `reminder-events`
```json
{
  "type": "io.dapr.event.reminder.v1",
  "source": "/services/notification-service",
  "data": {
    "task_id": "UUID",
    "user_id": "UUID",
    "message": "Time to: [Task Title]",
    "scheduled_time": "2026-01-31T09:00:00Z"
  }
}
```
