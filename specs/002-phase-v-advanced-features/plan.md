# Implementation Plan: Phase V Advanced Todo Chatbot Features

**Branch**: `002-phase-v-advanced-features` | **Date**: 2026-01-31 | **Spec**: [specs/002-phase-v-advanced-features/spec.md]
**Input**: Feature specification for advanced todo features and event-driven architecture.

## Summary
Implement a cloud-native, event-driven microservices architecture using FastAPI, Next.js, Dapr, and Kafka. This phase introduces intermediate organization (Search, Filter, Sort) and advanced automation (Recurring Tasks, Reminders) with a focus on loose coupling and scalability.

## Technical Context
**Language/Version**: Python 3.12, TypeScript 5.x  
**Primary Dependencies**: FastAPI, Dapr SDK, Next.js 16+, Neon (PostgreSQL), Redpanda (Kafka)  
**Storage**: Neon Serverless PostgreSQL (via Dapr State Store & direct SQL)  
**Testing**: Pytest, Playwright (for E2E)  
**Target Platform**: Kubernetes (Minikube for Local, AKS/GKE/OKE for Cloud)  
**Project Type**: Microservices  
**Performance Goals**: <500ms search results, 99.9% reminder delivery  
**Constraints**: Zero manual coding, use free credits (Neon, Redpanda, Oracle)

## Constitution Check
*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] **Spec-Driven Development**: `tasks.md` will be created based on this plan.
- [x] **Event-Driven**: Kafka used for reminders, recurring tasks, and audit logs.
- [x] **Dapr-First**: Utilizing Pub/Sub, State, Jobs, and Secrets.
- [x] **Microservices**: Todo, Notification, Recurring, and Audit services defined.
- [x] **Zero Manual Coding**: All manifests and code to be agent-generated.

## System Architecture

### High-Level Architecture (with Dapr & Kafka)
```text
      +----------------+       +-------------------+
      | Next.js Front  | <---> |  FastAPI Backend  |
      +-------+--------+       +---------+---------+
              |                          |
              |       (REST / WS)        |
              v                          v
      +----------------+       +-------------------+
      |   Dapr Sidecar | <---> |   Dapr Sidecar    |
      +-------+--------+       +---------+---------+
              |                          |
      +-------v--------------------------v---------+
      |               Dapr Pub/Sub (Kafka)          |
      +-------+--------------------------+---------+
              |                          |
      +-------v--------+       +---------v---------+
      | Notification   |       | Recurring Service |
      |   Service      |       +---------+---------+
      +-------+--------+                 |
              |                          |
      +-------v--------------------------v---------+
      |               Dapr State Store (Neon)       |
      +--------------------------------------------+
```

### Event Flow: Task Completion -> Recurring Creation
1. **User** completes task via Frontend.
2. **Todo Service** updates DB and publishes `task-event` (COMPLETED).
3. **Recurring Service** consumes `task-event`.
4. **Recurring Service** calculates next date and invokes **Todo Service** (Dapr Service Invocation) to create next task.

## Project Structure

### Documentation
```text
specs/002-phase-v-advanced-features/
├── plan.md              # This file
├── research.md          # Research on Dapr Jobs & Kafka
├── data-model.md        # Task, Conversation, and Event schemas
├── quickstart.md        # Deployment instructions for Minikube
├── contracts/           # OpenAPI specs for all services
└── tasks.md             # Implementation tasks
```

### Source Code
```text
services/
├── todo-service/          # Core CRUD & Search/Filter
├── notification-service/  # Dapr Jobs listener & Push/Email logic
├── recurring-service/     # Recurrence calculator
└── audit-service/         # Event consumer for logging

frontend/                  # Next.js app with Search/Sort UI

infrastructure/
├── k8s/                   # Helm charts & manifest templates
├── dapr/                  # Component definitions (pubsub.yaml, etc.)
└── terraform/             # Cloud resource definitions (optional)
```

## Component Breakdown

1. **Todo Service**: Handles `GET /tasks` with query params for Search, Filter, and Sort. Publishes all mutations to Kafka.
2. **Notification Service**: Schedules reminders via **Dapr Jobs API**. Triggers notifications on Job callbacks.
3. **Recurring Service**: Stateless service that listens for completion events and emits creation commands.
4. **Audit Service**: Consumes all topics and stores formatted logs in a separate table for compliance.

## Dapr Configuration
- **State Store**: `statestore.yaml` using `state.postgresql`.
- **Pub/Sub**: `pubsub.yaml` using `pubsub.kafka`.
- **Jobs**: `jobs.yaml` (Dapr 1.13+ Job Scheduler).
- **Secrets**: `local-secrets.yaml` or Kubernetes Secrets.

## Deployment Approach
- **Local**: Minikube with `dapr init -k`. Redpanda deployed via Helm.
- **Cloud**: AKS/GKE with Dapr extension. Managed Redis/Kafka if preferred, otherwise Helm-based Strimzi.
- **CI/CD**: GitHub Actions for building images and applying `kubectl` (or Helm upgrade).