import logging
import requests
import os

logger = logging.getLogger(__name__)

TODO_SERVICE_URL = os.getenv("TODO_SERVICE_URL", "http://todo-service:80/tasks")

async def trigger_next_instance(task_payload: dict):
    """
    Call todo-service to create a new instance of a recurring task.
    """
    logger.info(f"Triggering next instance for task: {task_payload.get('title')}")
    try:
        response = requests.post(TODO_SERVICE_URL, json=task_payload)
        response.raise_for_status()
        logger.info(f"Successfully created next instance: {response.json().get('id')}")
    except Exception as e:
        logger.error(f"Failed to trigger next instance: {str(e)}")
