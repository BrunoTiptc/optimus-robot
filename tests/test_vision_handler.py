from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from app.services import vision_handler


@pytest.mark.asyncio
async def test_face_detected_publishes_hologram_speech(monkeypatch):
    fake_event_bus = Mock()

    monkeypatch.setattr(
        vision_handler,
        "event_bus",
        fake_event_bus,
    )

    event = SimpleNamespace(
        payload={
            "name": "Bruno",
            "known": True,
        }
    )

    await vision_handler.handle_face_detected(event)

    fake_event_bus.publish_event.assert_called_once_with(
        channel="optimus:hologram:speech",
        event_type="voice_broadcast",
        data={
            "text": (
                "Saudações, Bruno. "
                "Meus sistemas visuais estão online e operacionais."
            ),
        },
    )