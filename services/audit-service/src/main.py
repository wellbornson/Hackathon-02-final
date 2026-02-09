from fastapi import FastAPI, Body
from dapr.ext.fastapi import DaprApp
import logging
import json

app = FastAPI(title="Audit Service")
dapr_app = DaprApp(app)

logging.basicConfig(level=logging.INFO)

@dapr_app.subscribe(pubsub='pubsub', topic='task-events')
async def audit_task_event(event_data=Body(...)):
    logging.info(f"AUDIT TASK: {event_data}")
    # Logic to save to Audit Log table in Neon would go here
    return {"status": "audited"}

@dapr_app.subscribe(pubsub='pubsub', topic='reminder-events')
async def audit_reminder_event(event_data=Body(...)):
    logging.info(f"AUDIT REMINDER: {event_data}")
    # Logic to save to Audit Log table in Neon would go here
    return {"status": "audited"}