# Implementation Plan: Dapr and Kafka Integration (Phase V Part B)

**Branch**: `004-dapr-kafka-integration` | **Date**: 2026-02-09 | **Spec**: [specs/004-dapr-kafka-integration/spec.md]
**Input**: Feature specification from `/specs/004-dapr-kafka-integration/spec.md`

## Summary
The goal is to transition the Todo Chatbot to an event-driven architecture using **Dapr** and **Kafka (Redpanda)**. This involves implementing a Pub/Sub pattern for task events, creating specialized microservices for Notifications and Recurring Tasks, and utilizing the Dapr Jobs API for scheduled reminders.

## Technical Context

**Language/Version**: Python 3.12  
**Primary Dependencies**: FastAPI, Dapr Python SDK (`dapr`, `dapr-ext-fastapi`), Redpanda (Kafka)  
**Storage**: Neon (PostgreSQL), Dapr State Store (Redis)  
**Testing**: pytest  
**Target Platform**: Kubernetes (Minikube)  
**Project Type**: Microservices  
**Performance Goals**: p95 event processing latency < 5 seconds.  
**Constraints**: Dapr 1.13+, stateless microservices, zero manual coding.  
**Scale/Scope**: 3 new/refactored microservices, Dapr Pub/Sub, Dapr Jobs API.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] **Spec-Driven**: `spec.md` and `plan.md` created.
- [x] **Event-Driven**: Kafka/Dapr Pub/Sub is the core communication method.
- [x] **Dapr-First**: Dapr sidecars and Jobs API utilized.
- [x] **Microservices**: Notification and Recurring services isolated.
- [x] **Security**: Secrets managed via Dapr/K8s.
- [x] **Performance**: Async processing enforced.

## Project Structure

### Documentation (this feature)

```text
specs/004-dapr-kafka-integration/
├── plan.md              # This file
├── research.md          # Technology decisions
├── data-model.md        # Event schemas and entities
├── quickstart.md        # Setup instructions
├── contracts/           # Dapr components and schemas
└── tasks.md             # Implementation tasks (generated separately)
```

### Source Code (repository root)

```text
services/
├── todo-service/        # Existing (Refactored for publishing)
│   ├── src/
│   └── tests/
├── notification-service/# New (Event consumer)
│   ├── src/
│   └── tests/
└── recurring-service/   # New (Schedule manager)
    ├── src/
    └── tests/

infrastructure/
├── k8s/                 # Deployment manifests
├── dapr/                # Dapr components (pubsub, statestore)
└── helm/                # Redpanda charts
```

**Structure Decision**: Option 4 (Microservices) is selected to adhere to the constitution's architectural principles.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| None | N/A | N/A |