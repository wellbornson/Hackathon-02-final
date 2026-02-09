---
id: 009
title: Fix Network Error and Localhost Ambiguity
stage: general
date: 2026-02-09
surface: agent
model: gemini-2.0-flash-thinking-exp
feature: none
branch: main
user: wellbornsonAi
command: resolve frontend consloe errors (continued)
labels: ["network-error", "localhost", "ipv6", "backend", "fastapi"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - frontend/src/lib/api.ts
  - frontend/src/lib/auth-client.ts
tests:
  - none
---

## Prompt

getting these error when adding tasks: Network Error
src/app/tasks/page.tsx (37:25) @ async fetchTasks

## Response snapshot

I have fixed the "Network Error" by changing the frontend API URL from `localhost` to `127.0.0.1` and restarting the backend to listen on all interfaces (`0.0.0.0`). On Windows, `localhost` often resolves to IPv6 `::1`, while many backend services listen only on IPv4 `127.0.0.1`, leading to connection failures.

## Outcome

- ✅ Impact: Resolved connection issues between frontend and backend.
- 🧪 Tests: N/A
- 📁 Files: Updated `frontend/src/lib/api.ts`, `frontend/src/lib/auth-client.ts`. Restarted backend server.
- 🔁 Next prompts: none
- 🧠 Reflection: IPv6/IPv4 mismatch is a common cause of "Network Error" on Windows when using `localhost`. Being explicit with `127.0.0.1` is more reliable.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
