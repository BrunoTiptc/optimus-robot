import unicodedata


RESPONSES = {
    "oi": "Olá, Bruno! Como posso ajudar?",
    "ola": "Olá, Bruno! Como posso ajudar?",
    "e ai": "E aí, Bruno! O que vamos fazer?",
    "bom dia": "Bom dia, Bruno! Como posso ajudar?",
    "boa tarde": "Boa tarde, Bruno! Como posso ajudar?",
    "boa noite": "Boa noite, Bruno! Como posso ajudar?",
    "tudo bem": "Tudo certo por aqui, Bruno! E com você?",
    "como voce esta": "Estou funcionando direitinho. Como posso ajudar?",
    "como vai": "Vou bem, obrigado! O que posso fazer por você?",
    "qual seu nome": "Sou o Optimus, seu assistente.",
    "quem e voce": "Sou o Optimus, seu assistente.",
    "o que voce faz": "Posso conversar, responder perguntas e ajudar com tarefas.",
    "ajuda": "Claro! Diga o que você precisa e vou tentar ajudar.",
    "obrigado": "Por nada, Bruno!",
    "obrigada": "Por nada, Bruno!",
    "valeu": "Tamo junto, Bruno!",
    "tchau": "Até mais, Bruno!",
    "ate mais": "Até mais, Bruno!",
}


def generate_response(user_message: str) -> str:
    normalized_message = " ".join(user_message.casefold().split())
    normalized_message = "".join(
        character
        for character in unicodedata.normalize("NFD", normalized_message)
        if unicodedata.category(character) != "Mn"
    ).strip(" \t\n.,!?")

    return RESPONSES.get(normalized_message, f"Você disse: {user_message}")
