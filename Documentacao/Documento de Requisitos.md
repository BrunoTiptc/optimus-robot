$content = @'
# Documento de Requisitos

Este documento reúne os requisitos essenciais e próximos passos do projeto Optimus Robot. Use esta lista para acompanhar o progresso e garantir que todas as etapas importantes sejam cumpridas.

## Requisitos Funcionais
- [ ] Conectar o `brain-core` ao Redis e validar pub/sub.
- [ ] Criar `event_service.py` para publicar/assinar eventos (holograma, voz, telemetria).
- [ ] Implementar `ai_service.py` (pipeline NLP local + fallback para Gemini/OpenAI).
- [ ] Criar `context_service.py` para histórico, slots e contexto de sessão.
- [ ] Integrar o endpoint `/robot/chat` ao `AIService` e publicar respostas no Redis.
- [ ] Frontend: adicionar botão de microfone (captura áudio → transcrição → popula input do chat).
- [ ] Frontend: ajustar painel para não sobrepor o robô (CSS, z-index e responsividade).
- [ ] Implementar retrain via comando/endpoint (`optimus_nlp.train()` sem reiniciar).
- [ ] Teste end‑to‑end: frontend → `/robot/chat` → `AIService` → Redis → frontend (WebSocket).

## Requisitos Não Funcionais
- [ ] Definir metas de desempenho (latência aceitável, throughput).
- [ ] Estabelecer padrões de segurança (sanitização, proteção de chaves, rate‑limit).
- [ ] Documentar requisitos de usabilidade e acessibilidade.
- [ ] Planejar deploy/monitoring (supervisor, docker-compose, health checks).

## Critérios de Aceitação
- [ ] `/robot/chat` responde 200 e publica evento no Redis.
- [ ] Botão de voz transcreve e popula o campo de mensagem em ≥ 80% dos testes manuais.
- [ ] Painel não sobrepõe o robô em resoluções desktop/tablet/mobile.
- [ ] `optimus_nlp.train()` recarrega dados com sucesso sem reiniciar processo (via menu ou `/admin/retrain`).
- [ ] Testes automatizados cobrem o endpoint de chat e fluxo Redis.

## Interface e Hospedeiro Virtual (O Espelho Mágico)
- [x] Conectar o holograma 3D ao back-end via WebSockets para sincronização de estados em tempo real.
- [x] Adicionar painel de telemetria e controle local das ações do Firestore.
- [ ] Integrar síntese de voz (TTS) com movimento síncrono da boca do robô 3D.
- [ ] Ajustar layout do painel para não cobrir o robô; adicionar feedback visual de transcrição.

### Entrada por voz (proposta simples)
- [ ] Captura áudio no navegador via Web Speech API (quando disponível) ou MediaRecorder + envio ao backend/Google STT.
- [ ] Transcrição → preencher input do chat → enviar automaticamente (ou permitir edição).
- [ ] Mostrar transcrição em tempo real e status (gravando, transcrevendo, erro).
- [ ] Fallback para Google Speech‑to‑Text se API não suportada.

## Preparação de Hardware (O Corpo Físico do Robô)
- [ ] Assim que o Arduino Ventuno Q chegar: criar `firmware/` para código C++.
- [ ] Integrar Jetson Nano: preparar `ai-accelerator/` para inferência de borda.
- [ ] Configurar Raspberry Pi como Master (orquestrador) físico distribuído.

## Módulo Visão Computacional (novo)
- [ ] Criar repositório/módulo separado `vision-core/`.
- Responsabilidades iniciais:
  - Captura de câmera, pré-processamento, detecção/segmentação.
  - Integração com backend via Redis/pubsub para sinais multimodais.
  - Protótipo com OpenCV + modelos leves (MobileNet/YOLOv5/YOLO‑Nano).
- Entregáveis iniciais:
  - PoC com detecção simples e publicação de eventos no Redis.
  - Pipeline de pré-processamento para integração com multimodalidade no `brain-core`.

## Observações / Próximos passos
- [ ] Expandir dataset em `brain-core/app/services/strings/` com exemplos reais antes de treinar em produção.
- [ ] Criar testes automatizados para o endpoint de chat e integração Redis.
- [ ] Priorizar implementação do botão de voz no frontend para acelerar validação de UX.
- [ ] Iniciar `vision-core/` como projeto separado para manter escopo limpo.
- [ ] Definir responsáveis e prazos para os itens críticos.

## Estrutura sugerida do repositório
- `brain-core/` — backend, NLP, Redis, routes, services.
- `vision-core/` — visão computacional (separado).
- `Hologram3d/` — frontend painel / holograma.
- `optimus-robot/` — scripts, docs, infra (start.bat, deploy).

## Equipe / Autoria
- Responsável: Bruno César Alves  
- Colaboradores: (adicionar conforme o time cresce)

**Dica:** Sempre que fizer uma grande mudança, faça `git add` + `git commit` + `git push` para não perder o progresso.
'@

Set-Content -Path ".\Documentacao\Documento de Requisitos.md" -Value $content -Encoding UTF8