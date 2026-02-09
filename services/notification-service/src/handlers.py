from .services import send_notification
import logging

logger = logging.getLogger(__name__)

async def handle_task_created(event_data: dict):
    user_id = event_data.get("user_id", "unknown")
    task_id = event_data.get("task_id")
    payload = event_data.get("payload", {})
    title = payload.get("title", "Untitled Task")
    
    message = f"New task created: '{title}' (ID: {task_id})"
    send_notification(user_id, message)

async def handle_task_updated(event_data: dict):
    user_id = event_data.get("user_id", "unknown")
    task_id = event_data.get("task_id")
    payload = event_data.get("payload", {})
    
    # Check if status changed to COMPLETED
    if payload.get("status") == "COMPLETED":
        message = f"Task marked as completed: {task_id}"
    else:
        message = f"Task updated: {task_id}"
    
    send_notification(user_id, message)

async def handle_reminder_due(event_data: dict):
    user_id = event_data.get("user_id", "unknown")
    task_id = event_data.get("task_id")
    
    message = f"REMINDER: Task {task_id} is due soon!"
    send_notification(user_id, message)
