<!--
SYNC IMPACT REPORT
Version change: 2.1.0 -> 3.0.0
Modified principles:
 - II. Event-Driven Architecture (EDA): Removed Part A exception. EDA is now MANDATORY for all new features.
 - III. Dapr-First Integration: Removed Part A exception. Dapr sidecars and building blocks are now MANDATORY.
 - VII. Phased Delivery: Updated to reflect transition from Part A (Logic) to Part B (Infrastructure/EDA).
Added sections:
 - None
Templates requiring updates:
 - .specify/templates/plan-template.md (✅ validated)
 - .specify/templates/spec-template.md (✅ validated)
 - .specify/templates/tasks-template.md (✅ validated)
Follow-up TODOs:
 - Audit existing Phase V Part A code and schedule refactoring tasks to align with 3.0.0 principles.
-->
# Todo Chatbot Phase V Constitution

## Principles

### I. Spec-Driven Development (SDD)
No code shall be written without a corresponding task in `tasks.md`. Every feature must start with a specification (`spec.md`) and an architectural plan (`plan.md`). This ensures traceability and maintains the agentic workflow integrity.

### II. Event-Driven Architecture (EDA)
All microservices MUST communicate primarily through asynchronous events using Kafka. Direct service-to-service calls are forbidden in favor of pub/sub patterns via Dapr. All Task state changes MUST trigger a corresponding event.

### III. Dapr-First Integration
The system leverages Dapr building blocks for state, pub/sub, and secrets. Every microservice MUST run with a Dapr sidecar. Direct database access from services other than the primary owner (Todo Service) is restricted; other services MUST consume events or use service invocation.

### IV. Microservices Pattern
The application is structured as a collection of specialized microservices:
- **Todo Service:** Core CRUD and business logic.
- **Notification Service:** Handles reminders and alerts (Event-driven).
- **Recurring Task Service:** Manages task repetition logic (Event-driven).
- **Audit Service:** Captures all system events for logging (Event-driven).

### V. Security & Secrets
Hard-coding of credentials, tokens, or connection strings is strictly forbidden. All sensitive information MUST be managed via Dapr or Kubernetes secrets. Security must be "shifted left" into the design phase.

### VI. Async & Performance
All processing must be non-blocking and asynchronous where possible. The architecture must support scaling to at least 100 concurrent users with minimal latency degradation. p95 latency for event processing should be under 5 seconds.

### VII. Phased Delivery & Advanced Metadata
System must support complex task metadata (recurrence, due dates, multi-tags) while maintaining backward compatibility. Following the completion of Part A (Core Logic), all work MUST now focus on Part B (Infrastructure, Dapr, and Kafka Integration) to ensure a robust event-driven foundation.

## Tech Stack
- **Backend:** Python (FastAPI)
- **Frontend:** Next.js (TypeScript)
- **Database:** Neon (PostgreSQL)
- **Message Broker:** Kafka (Redpanda or Strimzi)
- **Orchestration:** Kubernetes (Minikube for local, AKS/GKE/OKE for cloud)
- **Sidecar:** Dapr (Distributed Application Runtime)
- **Tools:** MCP (Model Context Protocol) for agentic operations
- **Observability:** Prometheus & Grafana (or Cloud Native equivalents)

## Constraints
- **Zero Manual Coding:** All implementation, configuration, and infrastructure manifests must be generated via agentic workflows.
- **Free Tier Preference:** Favor services with robust free tiers (Neon, Redpanda, Oracle Free OKE) to minimize operational costs.
- **Local-First Development:** The system must be fully functional on a local Minikube cluster with Dapr and Kafka enabled.

## Security Rules
1. **No Secrets in Git:** Never commit `.env` files or raw secrets.
2. **Identity-Based Access:** Use Dapr sidecars to manage service-to-service authentication.
3. **Encrypted State:** Ensure sensitive data is encrypted at rest in the Neon DB.

## Performance Expectations
1. **Async Response:** API endpoints should return immediately with an acknowledgement for long-running tasks.
2. **Scalability:** Microservices must be stateless to allow horizontal scaling.
3. **Resource Efficiency:** Optimize container images and resource requests for cost-effective hosting.

## Governance
- **Amendments:** Changes to this constitution require a MAJOR version bump and must be documented in the Sync Impact Report.
- **Compliance:** All PRs and generated code must align with these principles.
- **Versioning:** Semantic versioning applies. MAJOR: Architecture shifts; MINOR: Principle additions; PATCH: Wording refinements.

**Version**: 3.0.0 | **Ratified**: 2026-02-09 | **Last Amended**: 2026-02-09