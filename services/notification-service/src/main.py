from fastapi import FastAPI
from dapr.ext.fastapi import DaprApp
from .handlers import handle_task_created, handle_task_updated, handle_reminder_due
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
    """
    Handle incoming task events from Dapr Pub/Sub.
    """
    logger.info(f"Received event: {event_data.get('event_type')}")
    
    event_type = event_data.get("event_type")
    
    if event_type == "CREATED":
        await handle_task_created(event_data)
    elif event_type in ["UPDATED", "COMPLETED"]:
        await handle_task_updated(event_data)
    elif event_type == "REMINDER_DUE":
        await handle_reminder_due(event_data)
    else:
        logger.warning(f"Unhandled event type: {event_type}")

@app.get("/")
def health_check():
    return {"status": "healthy", "service": "notification-service"}