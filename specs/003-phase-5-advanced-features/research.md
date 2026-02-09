# Research: Phase V Part A - Advanced Features

**Feature**: Phase V Part A - Advanced Features
**Date**: 2026-02-09

## Decision 1: Recurrence Pattern Parsing (RFC 5545)

- **Decision**: Use `python-dateutil` library's `rrule` module.
- **Rationale**: `python-dateutil` is the industry standard for handling iCalendar (RFC 5545) recurrence rules in Python. It is robust, well-documented, and handles edge cases like leap years and timezone shifts automatically.
- **Alternatives considered**:
    - **Manual parsing**: Rejected due to complexity and risk of bugs in date arithmetic.
    - **`django-recurrence`**: Rejected as it is specific to Django, and we are using FastAPI/SQLModel.

## Decision 2: Search Implementation

- **Decision**: Use PostgreSQL Full-Text Search (`tsvector` and `tsquery`) with `GIST` or `GIN` indexes.
- **Rationale**: While `ILIKE` is simpler for small datasets, `tsvector` provides significantly better performance as the task list grows. It also supports linguistic matching (stemming), which improves user experience (e.g., searching "meeting" matches "meetings").
- **Alternatives considered**:
    - **`ILIKE`**: Good for MVP but doesn't scale well and lacks linguistic features.
    - **Elasticsearch**: Rejected for Part A due to high infrastructure overhead for a simple todo app.

## Decision 3: Notification Delivery

- **Decision**: Hybrid approach - Frontend polling/WebSockets + Browser `Notification` API.
- **Rationale**: Since we are deferring Dapr/Kafka to Part B, a full "Push" architecture (Web Push Protocol) is complex to set up without a centralized event bus. For Part A, we will implement a background job in the `notification-service` that updates a "pending notifications" flag or state, and the frontend will check for these. Alternatively, we can use a simple WebSocket connection if the environment supports it.
- **Alternatives considered**:
    - **Firebase Cloud Messaging (FCM)**: Rejected due to dependency on external Google services.
    - **Web Push Protocol (VAPID)**: Best for production, but maybe too complex for the immediate Logic phase (Part A).

## Decision 4: Timezone Handling

- **Decision**: Store all timestamps in UTC in PostgreSQL using `TIMESTAMP WITH TIME ZONE`. Handle conversion in the Frontend based on `Intl.DateTimeFormat().resolvedOptions().timeZone`.
- **Rationale**: Storing in UTC is a best practice for distributed systems. PostgreSQL's `TIMESTAMPTZ` ensures that the database handles the offset correctly, and the client-side conversion ensures the user sees the time in their local context.
- **Alternatives considered**:
    - **Store local time + offset**: Complex to query and sort across different users.
