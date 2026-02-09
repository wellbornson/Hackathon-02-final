from .scheduler import trigger_next_instance
import logging

logger = logging.getLogger(__name__)

async def handle_task_created_recurring(event_data: dict, dapr_client):
    """
    Check if a created task has a recurring rule and schedule it.
    """
    payload = event_data.get("payload", {})
    recurring_interval = payload.get("recurring_interval", "NONE")
    
    if recurring_interval == "NONE":
        return

    task_id = event_data.get("task_id")
    logger.info(f"Scheduling recurring task {task_id} with interval {recurring_interval}")
    
    # In a real app, use Dapr Jobs API to schedule
    # For now, we simulate or use Dapr client if available
    # client.schedule_job(...)
    
    # We also need to handle the job trigger
    pass

async def handle_job_trigger(job_data: dict):
    """
    Called by Dapr when a scheduled job triggers.
    """
    task_payload = job_data.get("task_payload")
    await trigger_next_instance(task_payload)
