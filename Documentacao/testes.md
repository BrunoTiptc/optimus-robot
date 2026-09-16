# Testes do Optimus Robot

## EventService

### Teste executado

```powershell
python -m pytest -c pyteste.ini tests/test_event_service.py -q

Resultado 

1 passed

Cobertura
O teste valida:

publicação no canal optimus:events;
nome do evento;
origem do evento;
payload;
timestamp;
identificador único event_id.

Observação
O teste é unitário e não exige Redis, FastAPI, vision-core ou holograma ativos.
O Redis foi substituído por um mock.