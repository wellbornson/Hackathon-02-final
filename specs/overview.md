# Project Overview

## Purpose
The goal of this project is to evolve a basic Todo application into a sophisticated AI-powered Personal Assistant Chatbot ("Rashid").
This documentation covers **Phase V: Cloud Native Event-Driven Architecture**, which transforms the application into a distributed system of microservices using Dapr and Kafka.

## Current Phase: Phase V (Cloud Native)
- **Objective**: Implement a scalable, event-driven microservices architecture.
- **Focus**: Decoupling services via Kafka, using Dapr sidecars, and deploying to Kubernetes.

## Technology Stack
- **Frontend**: Next.js 16+ (App Router), TypeScript, Tailwind CSS.
- **Backend**: Python FastAPI (Microservices).
- **Event Bus**: Kafka (Redpanda/Strimzi).
- **Service Mesh/Sidecar**: Dapr.
- **Database**: Neon Serverless PostgreSQL.
- **Orchestration**: Kubernetes (Minikube/Cloud).

## Features Checklist
- [ ] **Authentication**: User Signup and Signin.
- [ ] **Task Management**:
  - [ ] Create Task
  - [ ] Read Task List (with filtering)
  - [ ] Read Single Task
  - [ ] Update Task
  - [ ] Delete Task
  - [ ] Toggle Completion
- [ ] **UI/UX**: Responsive design, secure API integration.
