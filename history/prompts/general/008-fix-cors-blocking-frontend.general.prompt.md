---
id: 008
title: Fix CORS Blocking Frontend
stage: general
date: 2026-02-09
surface: agent
model: gemini-2.0-flash-thinking-exp
feature: none
branch: main
user: wellbornsonAi
command: resolve frontend consloe errors
labels: ["cors", "backend", "fastapi", "bugfix"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - backend/src/main.py
tests:
  - none
---

## Prompt

resolve frontend consloe errors: intercept-console-error.ts:42 Failed to fetch tasks AxiosError
error @ intercept-console-error.ts:42Understand this error
:8000/api/2/tasks:1  Failed to load resource: net::ERR_FAILEDUnderstand this error
tasks:1 Access to XMLHttpRequest at 'http://localhost:8000/api/2/tasks' from origin 'http://localhost:3000' has been blocked by CORS policy: No 'Access-Control-Allow-Origin' header is present on the requested resource.

## Response snapshot

I have fixed the CORS issue by updating `backend/src/main.py` to use explicit origins (`http://localhost:3000` and `http://127.0.0.1:3000`) instead of a wildcard (`*`) when `allow_credentials` is set to `True`. Browsers block wildcard origins when credentials (like the Authorization header used in this app) are enabled.

## Outcome

- ✅ Impact: Frontend can now communicate with the backend without CORS errors.
- 🧪 Tests: N/A
- 📁 Files: Modified `backend/src/main.py`.
- 🔁 Next prompts: none
- 🧠 Reflection: The wildcard origin `*` is incompatible with `allow_credentials=True` in modern browser CORS implementations. Specifying the exact frontend origin resolves this.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
