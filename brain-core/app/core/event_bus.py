import asyncio
import json
import os
import redis.asyncio as aioredis
from datetime import datetime, timezone
from app.core.redis_client import redis_client

# Configurações do barramento do Redis
REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
VISION_CHANNEL = os.getenv("VISION_REDIS_CHANNEL", "optimus:vision:events")
HOLOGRAM_CHANNEL = "optimus:hologram:speech"


class EventBus:
    """Barramento de eventos síncronos e assíncronos para integração interna do Optimus."""

    @staticmethod
    def publish_event(channel: str, event_type: str, data: dict):
        """Publica um evento sincronamente usando o cliente padrão."""
        payload = {
            "eventType": event_type,
            "timestamp": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
            "data": data,
        }

        try:
            message = json.dumps(payload)
            redis_client.publish(channel, message)
            print(f"[EVENT_BUS] Published event '{event_type}' on '{channel}'")
        except Exception as exc:
            print(f"[EVENT_BUS] Failed to publish event: {exc}")


event_bus = EventBus()


async def listen_vision_events():
    """Ouvinte assíncrono em background para escutar os eventos de visão do M52."""
    # Utiliza o redis.asyncio para não bloquear o event loop do FastAPI
    r = aioredis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)
    pubsub = r.pubsub()
    
    await pubsub.subscribe(VISION_CHANNEL)
    print(f"🧠 Brain-core: Ouvindo canal '{VISION_CHANNEL}' no host '{REDIS_HOST}'...")

    try:
        async for message in pubsub.listen():
            if message['type'] == 'message':
                try:
                    evento = json.loads(message['data'])

                    # Trata o contrato JSON vindo do vision-core
                    if evento.get("event_type") == "vision.face_detected":
                        dados = evento.get("data", {})
                        nome = dados.get("name", "Desconhecido")
                        conhecido = dados.get("known", False)

                        print(f"📡 Brain-core recebeu evento de visão: {nome} (Conhecido: {conhecido})")

                        # Prepara a ordem de fala baseada no reconhecimento
                        resposta = {
                            "event_type": "voice_broadcast",
                            "data": {
                                "text": f"Saudações, {nome}. Meus sistemas visuais estão online e operacionais."
                            }
                        }

                        # Publica a resposta para o holograma falar
                        await r.publish(HOLOGRAM_CHANNEL, json.dumps(resposta))
                        print("🗣️ Brain-core: Ordem de fala despachada para o Holograma.")

                except json.JSONDecodeError:
                    print("⚠️ Erro: Mensagem recebida do Redis não é um JSON válido.")
                except Exception as inner_exc:
                    print(f"⚠️ Erro ao processar evento de visão: {inner_exc}")

    except asyncio.CancelledError:
        print("🧠 Brain-core: Desligando listener de visão do Redis...")
        await pubsub.unsubscribe(VISION_CHANNEL)
        await r.aclose()