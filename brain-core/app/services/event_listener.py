import asyncio
import json

import redis.asyncio as redis

from app.core.config import Config
from app.models.event import Event
from app.services.vision_handler import handle_face_detected


VISION_CHANNEL = "optimus:vision:events"


async def listen_vision_events():
    client = redis.Redis(
        host=Config.REDIS_HOST,
        port=Config.REDIS_PORT,
        password=Config.REDIS_PASSWORD,
        decode_responses=True,
        protocol=2,
    )

    pubsub = client.pubsub()
    await pubsub.subscribe(VISION_CHANNEL)

    print(
        f"[EVENT LISTENER] Ouvindo o canal: "
        f"{VISION_CHANNEL}"
    )

    try:
        async for message in pubsub.listen():
            if message["type"] != "message":
                continue

            try:
                raw_event = json.loads(message["data"])

                event_name = (
                    raw_event.get("event")
                    or raw_event.get("event_type")
                )

                payload = (
                    raw_event.get("payload")
                    or raw_event.get("data", {})
                )

                event = Event(
                    event=event_name,
                    source=raw_event.get(
                        "source",
                        "vision-core",
                    ),
                    payload=payload,
                )

                if event.event == "vision.face_detected":
                    await handle_face_detected(event)

            except json.JSONDecodeError:
                print(
                    "[EVENT LISTENER] Evento recebido "
                    "não é um JSON válido."
                )

            except Exception as error:
                print(
                    f"[EVENT LISTENER] Erro ao processar "
                    f"evento: {error}"
                )

    except asyncio.CancelledError:
        print("[EVENT LISTENER] Listener encerrado.")

    finally:
        await pubsub.unsubscribe(VISION_CHANNEL)
        await pubsub.close()
        await client.close()