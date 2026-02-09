from dapr.clients import DaprClient
import json
from datetime import datetime

async def schedule_reminder(task_id: str, remind_at: datetime):
    with DaprClient() as client:
        # Using Dapr Jobs API (Dapr 1.13+)
        job_name = f"reminder-{task_id}"
        job_data = {
            "task_id": task_id,
            "remind_at": remind_at.isoformat()
        }
        
        # Schedule the job to trigger the notification service
        # Format: 'dueTime' is when the job should run
        client.invoke_method(
            'notification-service',
            'reminders',
            data=json.dumps(job_data),
            http_verb='POST',
            metadata={'dapr-job-due-time': remind_at.isoformat()}
        )
