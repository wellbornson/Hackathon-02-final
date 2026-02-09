# System Architecture (Phase V)

## Layers

### 1. Frontend Layer (Next.js)
- **Framework**: Next.js 16+ (App Router).
- **Responsibility**: UI rendering and user interaction.
- **Communication**: Interacts with microservices via Dapr Service Invocation or an API Gateway.

### 2. Service Layer (Microservices)
- **Framework**: FastAPI (Python).
- **Communication**: Asynchronous events via Kafka (Dapr Pub/Sub) and synchronous calls via Dapr Service Invocation.
- **Services**:
  - **Todo Service**: Core task logic and persistence.
  - **Notification Service**: Reminders and alerts.
  - **Recurring Task Service**: Repetition logic.
  - **Audit Service**: Logging and compliance.

### 3. Messaging Layer (Kafka)
- **System**: Redpanda or Strimzi Kafka.
- **Responsibility**: Reliable event delivery between microservices.
- **Topics**: `task-events`, `reminders`, `task-updates`.

### 4. Sidecar Layer (Dapr)
- **Responsibility**: Abstracts infrastructure (state, pubsub, secrets) from application logic.
- **Components**: Neon DB statestore, Kafka pubsub, K8s secrets.

### 5. Persistence Layer (Neon DB)
- **System**: Neon Serverless PostgreSQL.
- **Responsibility**: Distributed state storage for microservices.

## Event Flow (Pub/Sub)

### 1. Task Creation & Notifications
- **Trigger**: User creates a task in `todo-service`.
- **Action**: `todo-service` persists task to Neon and publishes `CREATED` event to `task-events` topic.
- **Side Effect**: `notification-service` consumes the event and logs a notification to the user.

### 2. Recurring Tasks
- **Trigger**: `CREATED` event with `recurring_interval` set.
- **Action**: `recurring-service` consumes the event and schedules a **Dapr Job**.
- **Execution**: When the job triggers, `recurring-service` calls `POST /tasks` on `todo-service` to create the next instance.

### 3. Reminders
- **Trigger**: Task created with `remind_at` timestamp.
- **Action**: `todo-service` schedules a **Dapr Job** for the reminder time.
- **Execution**: When the job triggers, `todo-service` publishes a `REMINDER_DUE` event.
- **Side Effect**: `notification-service` consumes the event and alerts the user.

## Authentication Flow (JWT)

1. **Signup/Signin**:
   - User submits credentials (email/password) via Frontend to Better Auth endpoints.
   - Upon success, Better Auth returns a session/token.
   - **Requirement**: We specifically need JWT tokens for API security.

2. **Authenticated Requests**:
   - Client includes `Authorization: Bearer <token>` header in requests to `http://localhost:8000`.
   - Backend Middleware intercepts request.
   - Middleware verifies JWT signature and expiration.
   - If valid, extracts `user_id` and injects it into the request context.
   - If invalid, returns `401 Unauthorized`.

3. **User Isolation**:
   - All database queries for Tasks MUST be filtered by the authenticated `user_id`.
   - Users cannot access tasks belonging to other users.
