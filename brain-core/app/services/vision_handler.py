from app.core.event_bus import event_bus


async def handle_face_detected(event):
    name = event.payload.get("name", "Desconhecido")
    known = event.payload.get("known", False)

    if known:
        text = (
            f"Saudações, {name}. "
            "Meus sistemas visuais estão online e operacionais."
        )
    else:
        text = "Atenção. Identidade não reconhecida."

    event_bus.publish_event(
        channel="optimus:hologram:speech",
        event_type="voice_broadcast",
        data={"text": text},
    )