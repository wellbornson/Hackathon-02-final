from fastapi import FastAPI, Body
from dapr.ext.fastapi import DaprApp
from .handlers import handle_task_created_recurring, handle_job_trigger
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()
dapr_app = DaprApp(app)

PUBSUB_NAME = "task-pubsub"
TOPIC_NAME = "task-events"

@dapr_app.subscribe(pubsub=PUBSUB_NAME, topic=TOPIC_NAME)
async def task_event_handler(event_data):
    logger.info(f"Recurring Service received event: {event_data.get('event_type')}")
    
    if event_data.get("event_type") == "CREATED":
        # We pass None for dapr_client for now, would use real one in production
        await handle_task_created_recurring(event_data, None)

@app.post("/job-trigger")
async def job_trigger(job_data: dict = Body(...)):
    """
    Callback endpoint for Dapr Jobs API.
    """
    logger.info(f"Job triggered: {job_data}")
    await handle_job_trigger(job_data)
    return {"status": "ok"}

@app.get("/")
def health_check():
    return {"status": "healthy", "service": "recurring-service"}