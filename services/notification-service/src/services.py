import logging

logger = logging.getLogger(__name__)

def send_notification(user_id: str, message: str):
    """
    Simulate sending a notification (logs to console).
    In a real app, this would use WebSockets, Email, or SMS.
    """
    logger.info(f"NOTIFICATION for User {user_id}: {message}")
