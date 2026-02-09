---
id: 003
title: Amend constitution to v2.0.0 for Phase V
stage: constitution
date: 2026-01-31
surface: agent
model: gemini-2.0-flash-thinking-exp
feature: none
branch: 001-deploy-click-k8s
user: Zahid Bhai
command: /sp.constitution
labels: [constitution, phase-v, dapr, kafka, microservices]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
  - .specify/templates/plan-template.md
  - .specify/templates/tasks-template.md
  - README.md
  - specs/overview.md
  - specs/architecture.md
tests:
  - n/a
---

## Prompt

/sp.constitution You are a spec-driven AI following AGENTS.md rules. Generate a complete speckit.constitution file for the Todo Chatbot app in Phase V. This defines non-negotiables: architecture values, security, tech stack, performance, patterns.

Key Principles from Project:
- Spec-Driven Development: No code without tasks.
- Event-Driven: Use Kafka for decoupling (topics: task-events, reminders, task-updates).
- Dapr Integration: Full use (Pub/Sub, State, Bindings, Secrets, Service Invocation, Jobs API for reminders).
- Tech Stack: Python (FastAPI backend), Next.js frontend, Neon DB (PostgreSQL), MCP for tools, Kafka (Redpanda/Strimzi), Kubernetes (Minikube local, AKS/GKE/OKE cloud).
- Features: All intermediate (Priorities, Tags, Search, Filter, Sort) + advanced (Recurring Tasks, Due Dates & Reminders).
- Security: Use secrets management (Dapr or K8s), no hard-coded creds.
- Performance: Async processing, no blocking, scale to 100 users.
- Deployment: Local Minikube with Dapr/Kafka, Cloud with CI/CD (GitHub Actions), monitoring/logging (Prometheus/Grafana or cloud native).
- Constraints: No manual coding, use agentic workflow. Free tiers preferred (Redpanda, Neon, Oracle free OKE).
- Patterns: Microservices (Todo Service, Notification, Recurring Task, Audit), loose coupling via events.

Output ONLY the constitution file content in markdown format, with sections: Principles, Constraints, Tech Stack, Security Rules, Performance Expectations.

## Response snapshot

Generated a comprehensive v2.0.0 constitution for Phase V, emphasizing Spec-Driven Development, Event-Driven Architecture (Kafka), Dapr integration, and Microservices patterns. Propagated changes to plan and task templates, and updated root documentation (README, overview, architecture) to align with the new cloud-native direction.

## Outcome

- ✅ Impact: Established architectural foundation for Phase V.
- 🧪 Tests: n/a
- 📁 Files: Updated constitution, templates, and core specs.
- 🔁 Next prompts: /sp.specify for the first Phase V feature.
- 🧠 Reflection: Moving to Phase V required a major version bump and significant structural changes to templates to support microservices.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): default
- Next experiment (smallest change to try): n/a
