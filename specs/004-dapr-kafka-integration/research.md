# Research: Dapr and Kafka Integration (Phase V Part B)

## Decision 1: Dapr Pub/Sub Component (Kafka)
**Decision**: Use **Redpanda** as the Kafka-compatible message broker for local development on Minikube.
**Rationale**: Redpanda is a lightweight, single-binary Kafka replacement that is significantly easier to deploy and manage on Minikube than a full Strimzi/Kafka cluster. It provides high performance and full compatibility with the Dapr Kafka Pub/Sub component.
**Alternatives considered**:
- **Strimzi**: Powerful but resource-heavy for local Minikube development.
- **Redis Pub/Sub**: Simpler, but Kafka is explicitly required for Phase V.

## Decision 2: Python Dapr Integration
**Decision**: Use `dapr.clients` for event publishing and `dapr.ext.fastapi` for event subscription.
**Rationale**: The official Dapr Python SDK provides clean abstractions for sidecar interaction. `dapr.ext.fastapi` simplifies the creation of subscription endpoints in our existing FastAPI microservices.
**Alternatives considered**:
- **Direct HTTP/gRPC calls to sidecar**: More verbose and prone to error compared to using the SDK.

## Decision 3: Task Reminders via Dapr Jobs API
**Decision**: Leverage the **Dapr Jobs API** (introduced in Dapr 1.13) for scheduling one-time reminders.
**Rationale**: The Jobs API allows for reliable, persistent scheduling of future events without needing an external cron-job manager or a custom polling service. It aligns with the "Dapr-First" principle.
**Alternatives considered**:
- **Custom Reminder Service with Polling**: High overhead and less reliable than the Dapr-managed lifecycle.
- **CronJobs (K8s)**: Better for recurring tasks, but less efficient for thousands of individual task-specific reminders.

## Decision 4: Event-Driven Transition Pattern
**Decision**: Implement the **Transactional Outbox Pattern** conceptually by publishing events *after* successful DB commits in the Todo Service.
**Rationale**: Ensures that events are only published if the state change is persisted. While a full outbox table might be overkill for this phase, the logic will be centralized in the service layer to maintain consistency.
**Alternatives considered**:
- **Publish before commit**: Risks inconsistent state if DB commit fails.

## Decision 5: Recurring Task Logic
**Decision**: The **Recurring Task Service** will use a combination of a persistent state store (Dapr) and a background worker (or K8s CronJob) to trigger the creation of next task instances based on CRON expressions.
**Rationale**: Decouples the "rules" of recurrence from the core Task entity.
