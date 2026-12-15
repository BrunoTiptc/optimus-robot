import pytest

from app.ai_responder import generate_response


@pytest.mark.parametrize(
    ("message", "expected"),
    [
        ("Oi", "Olá, Bruno! Como posso ajudar?"),
        ("  BOM DIA! ", "Bom dia, Bruno! Como posso ajudar?"),
        ("como você está?", "Estou funcionando direitinho. Como posso ajudar?"),
        ("qual seu nome", "Sou o Optimus, seu assistente."),
        ("tchau", "Até mais, Bruno!"),
    ],
)
def test_generate_response_for_common_phrases(message, expected):
    assert generate_response(message) == expected


def test_generate_response_preserves_fallback_for_unknown_message():
    message = "conte uma curiosidade"

    assert generate_response(message) == f"Você disse: {message}"
