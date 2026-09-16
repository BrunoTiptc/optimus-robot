import asyncio
import json
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.routes import health, memory, decision, robot_routes, hologram_routes
from app.routes.hologram_routes import (
    redis_event_listener,
    infra_status_monitor,
)
from app.services.event_listener import listen_vision_events


# ============================================================
# LIFESPAN — WORKERS DO BRAIN-CORE
# ============================================================

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Inicializa os workers assíncronos do Brain-Core.

    Workers:
    - redis_event_listener:
        Redis -> WebSocket/Holograma

    - listen_vision_events:
        Vision-Core -> Redis -> Brain-Core -> Holograma

    - infra_status_monitor:
        Monitoramento de Redis/Firestore
    """

    task_hologram = asyncio.create_task(
        redis_event_listener()
    )

    task_vision = asyncio.create_task(
        listen_vision_events()
    )

    task_infra = asyncio.create_task(
        infra_status_monitor()
    )

    print(
        "🚀 [SERVER]: Workers em background "
        "disparados com sucesso via lifespan!"
    )

    try:
        yield

    finally:
        print(
            "🛑 [SERVER]: Encerrando workers do Brain-Core..."
        )

        task_hologram.cancel()
        task_vision.cancel()
        task_infra.cancel()

        await asyncio.gather(
            task_hologram,
            task_vision,
            task_infra,
            return_exceptions=True,
        )

        print(
            "🛑 [SERVER]: Cérebro do Optimus "
            "desconectado dos barramentos."
        )


# ============================================================
# FASTAPI
# ============================================================

app = FastAPI(
    title="Optimus Brain API",
    lifespan=lifespan,
)


# ============================================================
# CORS
# ============================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# CHAT REQUEST
# ============================================================

class ChatRequest(BaseModel):
    message: str
    session_id: str = "default_session"


# ============================================================
# ROBOT CHAT — NLP LOCAL
# ============================================================

@app.post("/robot/chat")
async def chat(payload: ChatRequest):
    """
    Processa mensagens utilizando exclusivamente
    o modelo NLP local do Optimus.

    Pipeline:

        mensagem
            ↓
        OptimusNLP
            ↓
        TF-IDF
            ↓
        Similaridade de Cosseno
            ↓
        Intenção
            ↓
        Resposta
            ↓
        Redis
            ↓
        Holograma
    """

    user_message = payload.message.strip()

    if not user_message:
        raise HTTPException(
            status_code=400,
            detail="A mensagem não pode estar vazia.",
        )

    try:
        # ----------------------------------------------------
        # Carrega o NLP local
        # ----------------------------------------------------

        from app.services.nlp_model import optimus_nlp

        detected_intent, local_response, confidence = (
            optimus_nlp.predict(user_message)
        )

        formatted_response = local_response.replace(
            "{operator}",
            "Bruno",
        )

        print(
            f"📊 [NLP-LOCAL]: "
            f"Intenção='{detected_intent}', "
            f"Confiança={confidence:.2f}"
        )

        # ----------------------------------------------------
        # Publica resposta para o Holograma
        # ----------------------------------------------------

        try:
            from app.core.redis_client import redis_client

            redis_client.publish(
                "optimus:hologram:speech",
                json.dumps(
                    {
                        "event_type": "voice_broadcast",
                        "data": {
                            "text": formatted_response
                        },
                    }
                ),
            )

            print(
                "🗣️ [REDIS-NLP]: "
                "Resposta enviada para o canal do Holograma."
            )

        except Exception as redis_err:
            print(
                f"⚠️ [REDIS-NLP]: "
                f"Não foi possível enviar áudio para "
                f"o Pub/Sub: {redis_err}"
            )

        # ----------------------------------------------------
        # Resposta HTTP
        # ----------------------------------------------------

        return {
            "status": "success",
            "author": "Optimus Core Local",
            "message": formatted_response,
            "intent": detected_intent,
            "confidence": confidence,
        }

    except Exception as e:

        print(
            f"❌ [NLP-ERRO]: "
            f"Falha ao processar mensagem: {e}"
        )

        return {
            "status": "error",
            "author": "Optimus Core Local",
            "message": (
                "Ocorreu uma falha no meu "
                "processamento local."
            ),
        }


# ============================================================
# ROTAS DO SISTEMA
# ============================================================

app.include_router(health.router)
app.include_router(memory.router)
app.include_router(decision.router)
app.include_router(robot_routes.router)
app.include_router(hologram_routes.router)