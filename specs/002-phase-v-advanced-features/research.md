# Research: Phase V Advanced Todo Chatbot Features

## Decisions & Rationale

### 1. Reminder System Implementation
- **Decision:** Use **Dapr Jobs API** (available in Dapr 1.13+) for scheduling reminders.
- **Rationale:** The Jobs API provides a native way to schedule one-off or recurring triggers. This avoids maintaining a custom "tick" loop or a separate cron-job-based microservice for checking reminders in the database every minute.
- **Alternatives Considered:** 
    - **Polling Database:** High overhead, latency issues.
    - **Dapr Cron Binding:** Good for fixed intervals, but less flexible for dynamic "one-off" user-specified reminder times compared to the Jobs API.

### 2. Message Broker & Event Format
- **Decision:** Use **Kafka (Redpanda)** with **JSON Schema** via Dapr Pub/Sub.
- **Rationale:** Redpanda is Kafka-compatible and lightweight for local development. JSON Schema provides a contract while remaining flexible for the chatbot's evolving data needs.
- **Alternatives Considered:** 
    - **RabbitMQ:** Good, but Kafka is better for the event-streaming use cases (Audit Log, Real-time Sync).

### 3. State Management for Chat History
- **Decision:** Use **Dapr State Store** with **Neon (PostgreSQL)**.
- **Rationale:** Neon is already in use for the project. Dapr abstracts the storage, allowing the chatbot to store `conversation_id` based state effortlessly.
- **Alternatives Considered:** 
    - **Redis:** Faster, but adds another dependency; PostgreSQL is sufficient for 100 concurrent users.

### 4. Real-time Synchronization
- **Decision:** **WebSocket** server in the Backend (FastAPI) backed by **Dapr Pub/Sub**.
- **Rationale:** When a `task-event` occurs, the Backend broadcasts it to all active WebSocket clients. This ensures real-time UI updates without the Frontend needing to poll.

## Integration Patterns

### Event-Driven Flow
1. **Todo Service** receives Create/Update.
2. **Todo Service** publishes `task-event` to Dapr Pub/Sub (Kafka).
3. **Notification Service** subscribes to `task-event` (if `remind_at` set) OR listens for Dapr Job triggers.
4. **Recurring Service** subscribes to `task-event` (COMPLETED).
5. **Audit Service** subscribes to ALL `task-event` and `reminder-event` for permanent logging.
