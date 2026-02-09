# API Contract: Tasks (Phase V Extensions)

## Endpoints

### GET /api/{user_id}/tasks
List tasks with advanced filtering and sorting.

**Query Parameters:**
- `priority`: (optional) `high|medium|low`
- `tags`: (optional) Comma-separated tag names
- `due_before`: (optional) ISO-8601
- `due_after`: (optional) ISO-8601
- `search`: (optional) Search string
- `sort_by`: (optional) `due_date|priority|created_at`
- `sort_order`: (optional) `asc|desc`

**Response (200 OK):**
```json
[
  {
    "id": "uuid",
    "title": "string",
    "priority": "high",
    "due_date": "2026-02-10T15:00:00Z",
    "tags": ["work", "urgent"],
    "recurrence_rule": "FREQ=DAILY;INTERVAL=1",
    "status": "pending"
  }
]
```

### POST /api/{user_id}/tasks
Create a task with metadata.

**Request Body:**
```json
{
  "title": "string",
  "description": "string",
  "priority": "high|medium|low",
  "due_date": "ISO-8601",
  "tags": ["string"],
  "recurrence_rule": "string"
}
```

### POST /api/{user_id}/tags
Create a new tag.

**Request Body:**
```json
{
  "name": "string",
  "color": "#hex"
}
```

**Response (201 Created):**
```json
{
  "id": "uuid",
  "name": "string",
  "color": "#hex"
}
```

### GET /api/{user_id}/tags
List all user tags.

**Response (200 OK):**
```json
[
  {
    "id": "uuid",
    "name": "string",
    "count": 5
  }
]
```
