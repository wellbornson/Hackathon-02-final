# Data Model: Phase V Part A - Advanced Features

## Updated Entities

### Task
Existing entity extended with metadata fields.

| Field | Type | Description | Constraints |
|-------|------|-------------|-------------|
| `priority` | `Enum` | Importance level | `high`, `medium`, `low`. Default: `medium`. |
| `due_date` | `DateTime` | Deadline for the task | Optional. Stored in UTC. |
| `recurrence_rule` | `String` | RFC 5545 RRULE string | Optional. Max 200 chars. |
| `parent_task_id` | `UUID` | ID of the template task for recurrence | Optional. Self-referencing FK. |

### Tag
New entity for task organization.

| Field | Type | Description | Constraints |
|-------|------|-------------|-------------|
| `id` | `UUID` | Primary Key | Required. |
| `user_id` | `String` | Owner of the tag | Required. FK to Users. |
| `name` | `String` | Tag label | Required. Max 50 chars. Unique per user. |
| `color` | `String` | Visual hex code | Optional. Max 7 chars. |

### TaskReminder
New entity for time-based alerts.

| Field | Type | Description | Constraints |
|-------|------|-------------|-------------|
| `id` | `UUID` | Primary Key | Required. |
| `task_id` | `UUID` | Associated task | Required. FK to Tasks. |
| `remind_at` | `DateTime` | When to trigger alert | Required. Stored in UTC. |
| `sent` | `Boolean` | Completion flag | Default: `false`. |

## Relationships

- **Task <-> Tag**: Many-to-Many via `task_tags` junction table.
- **Task <-> TaskReminder**: One-to-Many.
- **User <-> Tag**: One-to-Many.
- **Task <-> Task (Parent)**: Many-to-One (Recurrence chain).

## Validation Rules

1. **Tag Names**: Alphanumeric + hyphens/underscores only. Lowercased for comparison.
2. **Recurrence**: Max 365 occurrences per year limit to prevent infinite loops.
3. **Priority**: Must be one of the three defined levels.
4. **Dates**: `remind_at` should typically be before `due_date`, but not strictly enforced if users want post-deadline reminders.
