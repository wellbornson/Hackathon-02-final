---
id: 001
title: Specify Phase V Advanced Todo Chatbot Features
stage: spec
date: 2026-01-31
surface: agent
model: gemini-2.0-flash-thinking-exp
feature: phase-v-advanced-features
branch: 002-phase-v-advanced-features
user: Zahid Bhai
command: /sp.specify
labels: [spec, phase-v, chatbot, advanced-features, kafka, dapr]
links:
  spec: specs/002-phase-v-advanced-features/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/002-phase-v-advanced-features/spec.md
  - specs/002-phase-v-advanced-features/checklists/requirements.md
tests:
  - n/a
---

## Prompt

/sp.specify You are a spec-driven AI following AGENTS.md. Generate a complete speckit.specify file for the Todo Chatbot app in Phase V. Cover ALL details: user journeys, requirements, acceptance criteria, domain rules, business constraints. No misses—include everything from the query. Core Requirements: - Intermediate Features: Priorities (high/medium/low), Tags (multi-label), Search (full-text), Filter (by priority/tag/status), Sort (by due date/priority). - Advanced Features: Recurring Tasks (daily/weekly/monthly, auto-create next on complete), Due Dates & Reminders (set due/remind times, send push/email via notification service). - Event-Driven: Kafka for reminders, recurring, audit logs, real-time sync. - Dapr: Pub/Sub (Kafka abstraction), State (conversation storage), Bindings (cron/jobs for reminders), Secrets, Service Invocation. - Architecture: Frontend (Next.js), Backend (FastAPI + MCP), Services (Notification, Recurring, Audit), DB (Neon), Kafka (topics with schemas: task-event, reminder-event). - Deployments: Local (Minikube with Dapr/Kafka), Cloud (AKS/GKE/OKE with managed Kafka like Redpanda, CI/CD GitHub Actions, monitoring/logging). - User Journeys: Create task with due/recurring, get reminders, search/filter/sort, real-time sync across clients. - Acceptance Criteria: E.g., "When task completed, event published to Kafka, next recurring created async." - Domain Rules: Tasks have ID, title, desc, priority, tags, due_date, remind_at, recurring_interval, status. - Constraints: Individual hackathon, complete phases in order, use free credits. Output ONLY the specify file content in markdown, with sections: User Journeys, Functional Requirements, Non-Functional Requirements, Acceptance Criteria, Domain Model, Business Constraints. Include event schemas (task event, reminder event) and Kafka use cases (reminder system, recurring engine, audit log, real-time sync).

## Response snapshot

Created a detailed specification for Phase V, covering all requested features including intermediate task management, advanced recurrence and reminders, and the event-driven architecture using Kafka and Dapr. The spec includes user journeys, functional and non-functional requirements, event schemas, and success criteria.

## Outcome

- ✅ Impact: Comprehensive specification ready for planning.
- 🧪 Tests: n/a
- 📁 Files: specs/002-phase-v-advanced-features/spec.md, specs/002-phase-v-advanced-features/checklists/requirements.md
- 🔁 Next prompts: /sp.plan to create the architectural plan.
- 🧠 Reflection: The detailed prompt allowed for a very specific and high-quality spec without needing clarifications.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): default
- Next experiment (smallest change to try): n/a
