import json
from datetime import datetime, timezone
from uuid import uuid4

from app.core.redis_client import redis_client


EVENT_CHANNEL = "optimus:events"


class EventService:

    def publish(
        self,
        event: str,
        source: str,
        payload: dict
    ):
        """
        Publica eventos padronizados no barramento do Optimus.
        """

        message = {
            "event": event,
            "source": source,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "event_id": str(uuid4()),
            "payload": payload
        }


        redis_client.publish(
            EVENT_CHANNEL,
            json.dumps(message)
        )


        print(
            f"📡 [EVENT SERVICE] "
            f"{event} enviado por {source}"
        )


event_service = EventService()