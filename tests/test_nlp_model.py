from app.services.nlp_model import optimus_nlp


def test_greeting_does_not_return_a_thank_you_response():
    intent, response, confidence = optimus_nlp.predict("Oi")

    assert intent == "01_social"
    assert "Obrigado" not in response
    assert confidence == 1.0


def test_thanks_use_the_dedicated_intent():
    intent, response, confidence = optimus_nlp.predict("valeu")

    assert intent == "05_agradecimento"
    assert "por nada" in response.casefold() or "disposição" in response.casefold()
    assert confidence == 1.0


def test_visual_cortex_problem_is_recognized_with_or_without_accents():
    for message in (
        "O córtex visual não está respondendo",
        "cortex visual nao esta respondendo",
    ):
        intent, response, confidence = optimus_nlp.predict(message)

        assert intent == "06_cortex_visual"
        assert "DroidCam" in response or "câmera" in response
        assert confidence >= 0.22
