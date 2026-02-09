from dapr.clients import DaprClient
import json

STATE_STORE_NAME = "statestore"

async def save_chat_history(user_id: str, messages: list):
    with DaprClient() as client:
        key = f"chat_history:{user_id}"
        client.save_state(
            store_name=STATE_STORE_NAME,
            key=key,
            value=json.dumps(messages)
        )

async def get_chat_history(user_id: str):
    with DaprClient() as client:
        key = f"chat_history:{user_id}"
        result = client.get_state(store_name=STATE_STORE_NAME, key=key)
        if result.data:
            return json.loads(result.data)
        return []
