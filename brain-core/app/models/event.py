from datetime import datetime
from uuid import uuid4


class Event:

    def __init__(
        self,
        event: str,
        source: str,
        payload: dict
    ):
        self.event = event
        self.source = source
        self.timestamp = datetime.utcnow().isoformat()
        self.event_id = str(uuid4())
        self.payload = payload


    def to_dict(self):

        return {
            "event": self.event,
            "source": self.source,
            "timestamp": self.timestamp,
            "event_id": self.event_id,
            "payload": self.payload
        }