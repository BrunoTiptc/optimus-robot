from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from app.services import vision_handler


@pytest.mark.asyncio
async def test_face_detected_publishes_hologram_speech(monkeypatch):
    fake_event_service = Mock()

    monkeypatch.setattr(
        vision_handler,
        "event_service",
        fake_event_service,
    )

    event = SimpleNamespace(
        payload={
            "name": "Bruno",
            "known": True,
        }
    )

    await vision_handler.handle_face_detected(event)

    fake_event_service.publish.assert_called_once_with(
        event="hologram.speech",
        source="brain-core",
        payload={
            "text": (
                "Saudações, Bruno. "
                "Meus sistemas visuais estão online e operacionais."
            ),
            "name": "Bruno",
            "known": True,
        },
    )