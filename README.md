---
title: Phase 02 Todo
emoji: 📝
colorFrom: green
colorTo: indigo
sdk: docker
pinned: false
---

# Todo Chatbot (Phase V)

**Cloud Native Event-Driven Todo System**

This is a microservices-based todo application leveraging Dapr and Kafka for extreme scalability and resilience.

## 🚀 Quick Start (Docker Compose)

The easiest way to run the current development version is using Docker Compose:

```bash
docker compose up --build -d
```
- **Frontend**: http://localhost:3000
- **Backend**: http://localhost:5000

## 🎡 Kubernetes & Dapr (Phase V Part B)

To run the event-driven stack on Minikube:

1. **Start Minikube**: `minikube start`
2. **Init Dapr**: `dapr init -k`
3. **Deploy Infrastructure**:
   ```bash
   helm repo add redpanda https://charts.redpanda.com
   helm upgrade --install redpanda redpanda/redpanda -n redpanda --create-namespace --values infrastructure/helm/redpanda-values.yaml
   kubectl apply -f infrastructure/dapr/
   ```
4. **Deploy Services**:
   ```bash
   kubectl apply -f infrastructure/k8s/
   ```

## Governance: Phase V Constitution
This project operates under the **Todo Chatbot Phase V Constitution**.
- **Spec-Driven Development (SDD)**: No code without tasks.
- **Event-Driven**: Decoupled microservices via Kafka (Redpanda).
- **Dapr Integration**: Full use of Dapr building blocks for state, pub/sub, and secrets.
- **Microservices Architecture**: Specialized services for Todos, Notifications, and Recurring Tasks.
- **Reference**: See `.specify/memory/constitution.md` for full governance rules.

## Tech Stack
- **Backend**: Python (FastAPI)
- **Frontend**: Next.js (TypeScript)
- **Database**: Neon (PostgreSQL)
- **Runtime**: Docker Compose (Dev), Kubernetes (Prod)

