from app.services.event_service import event_service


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

    event_service.publish(
        event="hologram.speech",
        source="brain-core",
        payload={
            "text": text,
            "name": name,
            "known": known,
        },
    )