# Implementation Plan: Phase V Part A - Advanced Features

**Branch**: `003-phase-5-advanced-features` | **Date**: 2026-02-09 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/003-phase-5-advanced-features/spec.md`

## Summary
Implement advanced task management features: recurring tasks, due dates, reminders, priority management, tags, search, and sort functionality. The technical approach involves extending the `tasks` table with new metadata fields, creating `tags` and `task_reminders` tables, and implementing background jobs for reminder notifications and recurring task generation. This phase uses direct database transactions within the existing microservices to ensure rapid delivery, setting the stage for Part B's Dapr/Kafka integration.

## Technical Context

**Language/Version**: Python 3.12, TypeScript 5.x, Next.js 15+
**Primary Dependencies**: FastAPI, SQLModel (SQLAlchemy), python-dateutil (Recurrence), Lucide React (Icons)
**Storage**: Neon PostgreSQL
**Testing**: pytest (Backend), Playwright (E2E)
**Target Platform**: Kubernetes (Minikube)
**Project Type**: Microservices (Web + Backend services)
**Performance Goals**: API response < 300ms for filtered/sorted lists, < 500ms for full-text search.
**Constraints**: Must maintain backward compatibility with Phase IV schemas. Use existing Neon connection string.
**Scale/Scope**: Support 100+ concurrent users, 10+ tags per task, multi-reminder logic.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] **Spec-Driven Development (SDD)**: Spec finalized at `specs/003-phase-5-advanced-features/spec.md`.
- [x] **Phased Delivery**: Following the Phase V Part A (Logic) mandate.
- [x] **Microservices Pattern**: Enhancements targeting `todo-service`, `notification-service`, and `recurring-service`.
- [x] **Security & Secrets**: All new logic leverages existing JWT authentication and Neon credentials.

## Project Structure

### Documentation (this feature)

```text
specs/003-phase-5-advanced-features/
├── plan.md              # This file
├── research.md          # Implementation details for recurrence & search
├── data-model.md        # Updated ERD for tags/reminders
├── quickstart.md        # Migration and startup guide
└── tasks.md             # Task breakdown (generated via /sp.tasks)
```

### Source Code (repository root)

```text
services/
├── todo-service/        # Extended with search, tags, and priorities
│   ├── src/
│   │   ├── models.py    # Updated Task and new Tag models
│   │   ├── routes/      # Search/Filter API extensions
│   │   └── database.py  # Migration logic
│   └── tests/
├── notification-service/ # Extended with reminder background job
│   ├── src/
│   │   ├── reminders.py # Cron-like reminder checker
│   │   └── notify.py    # Browser notification triggers
│   └── tests/
├── recurring-service/   # Extended with next-occurrence generator
│   ├── src/
│   │   └── recurrence.py # RFC 5545 logic
│   └── tests/
└── audit-service/       # (Phase IV) Captured events

frontend/                # Updated UI components
├── src/
│   ├── components/      # PrioritySelector, TagInput, FilterPanel
│   └── app/tasks/       # Search and Sort logic integration
└── tests/

infrastructure/          # K8s manifests for new jobs
├── k8s/
│   ├── reminder-job.yaml
│   └── cron-configs.yaml
```

**Structure Decision**: Microservices architecture. We will extend existing services (`todo-service`, `notification-service`, `recurring-service`) to handle the new domain logic.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| Phased Architecture | Direct DB access used for Part A logic. | Dapr/Kafka refactor (Part B) would delay core feature delivery to stakeholders. |
