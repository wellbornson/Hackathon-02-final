from services.common.dapr_client import publish_event
import logging
import uuid
from datetime import datetime

logger = logging.getLogger(__name__)

TOPIC_NAME = "task-events"

async def handle_reminder_job(task_id: str, user_id: str):
    """
    Called when a reminder job triggers.
    Publishes a REMINDER_DUE event.
    """
    logger.info(f"Reminder triggered for task {task_id}")
    
    event = {
        "event_id": str(uuid.uuid4()),
        "event_type": "REMINDER_DUE",
        "timestamp": datetime.utcnow().isoformat(),
        "user_id": user_id,
        "task_id": task_id,
        "payload": {"message": "Task is due!"}
    }
    
    publish_event(TOPIC_NAME, event)
