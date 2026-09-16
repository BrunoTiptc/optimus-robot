import json
from unittest.mock import Mock

from app.services import event_service


def test_publish_sends_standard_event_to_redis(monkeypatch):
    fake_redis = Mock()

    monkeypatch.setattr(
        event_service,
        "redis_client",
        fake_redis,
    )

    service = event_service.EventService()

    service.publish(
        event="vision.face_detected",
        source="vision-core",
        payload={
            "name": "Bruno",
            "known": True,
        },
    )

    fake_redis.publish.assert_called_once()

    channel, raw_message = fake_redis.publish.call_args.args

    assert channel == "optimus:events"

    message = json.loads(raw_message)

    assert message["event"] == "vision.face_detected"
    assert message["source"] == "vision-core"
    assert message["payload"] == {
        "name": "Bruno",
        "known": True,
    }

    assert message["timestamp"]
    assert message["event_id"]