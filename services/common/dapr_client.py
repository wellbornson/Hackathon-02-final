from dapr.clients import DaprClient
import json
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

PUBSUB_NAME = "task-pubsub"

def publish_event(topic: str, event_data: dict):
    """
    Publish an event to the specified Dapr pubsub topic.
    """
    try:
        with DaprClient() as client:
            client.publish_event(
                pubsub_name=PUBSUB_NAME,
                topic_name=topic,
                data=json.dumps(event_data),
                data_content_type='application/json'
            )
            logger.info(f"Published event to topic {topic}: {event_data.get('event_type')}")
    except Exception as e:
        logger.error(f"Failed to publish event to {topic}: {str(e)}")
        # In a real app, we might want to re-raise or handle retries