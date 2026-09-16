import json
import time

import pytest
import redis

from app.services import event_service


def test_event_service_publish_with_real_redis(monkeypatch):
    client = redis.Redis(
        host="localhost",
        port=6379,
        decode_responses=True,
        socket_timeout=2.0,
        protocol=2,
    )

    try:
        client.ping()
    except redis.RedisError as exc:
        pytest.skip(f"Redis indisponível: {exc}")

    pubsub = client.pubsub()
    pubsub.subscribe(event_service.EVENT_CHANNEL)

    # Consome a confirmação da inscrição antes de publicar.
    pubsub.get_message(
        ignore_subscribe_messages=True,
        timeout=1,
    )

    monkeypatch.setattr(
        event_service,
        "redis_client",
        client,
    )

    event_service.EventService().publish(
        event="vision.face_detected",
        source="vision-core",
        payload={
            "name": "Bruno",
            "known": True,
        },
    )

    received_message = None
    deadline = time.monotonic() + 2

    while time.monotonic() < deadline:
        message = pubsub.get_message(
            ignore_subscribe_messages=True,
            timeout=0.2,
        )

        if message and message["type"] == "message":
            received_message = message
            break

    pubsub.close()
    client.close()

    assert received_message is not None

    payload = json.loads(received_message["data"])

    assert payload["event"] == "vision.face_detected"
    assert payload["source"] == "vision-core"
    assert payload["payload"] == {
        "name": "Bruno",
        "known": True,
    }
    assert payload["event_id"]
    assert payload["timestamp"]