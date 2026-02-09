# Quickstart: Phase V Part A - Advanced Features

## 1. Database Migrations
Run the SQL migrations to update the schema:
```bash
psql -h $DB_HOST -U $DB_USER -d $DB_NAME -f backend/src/migrations/001_phase5_schema.sql
```

## 2. Environment Setup
Install new dependencies in the backend:
```bash
cd backend
pip install python-dateutil
```

## 3. Background Jobs
Start the reminder checker job (simulated locally for now):
```bash
python services/notification-service/src/reminders.py
```

## 4. Frontend Development
Start the Next.js dev server to see the new UI components:
```bash
cd frontend
npm run dev
```

## 5. Verification
1. Create a task with "High" priority.
2. Add a "Work" tag.
3. Set a due date for tomorrow.
4. Search for the task title.
5. Verify the task card shows the priority badge and tag.
