🤖 Optimus Robot: Das Engrenagens às Nuvens

<div align="center">

[![optimus-robot](https://img.shields.io/badge/backend-optimus--robot-111827?logo=github)](https://github.com/BrunoTiptc/optimus-robot)
[![vision-core](https://img.shields.io/badge/vision-vision--core-0f766e?logo=github)](https://github.com/BrunoTiptc/vision-core)
[![HologramOptimus](https://img.shields.io/badge/hologram-HologramOptimus-7c3aed?logo=github)](https://github.com/BrunoTiptc/HologramOptimus)
[![Hologram3d](https://img.shields.io/badge/frontend-Hologram3d-e11d48)](../Hologram3d)

</div>

---
## Sistema Experimental de Inteligência Artificial, Engenharia de Software e Interfaces Robóticas Distribuídas

O **Optimus Robot** é um projeto experimental que explora a integração entre **Inteligência Artificial, Engenharia de Software, Sistemas Distribuídos, Visão Computacional e Interfaces Inteligentes**.

O projeto representa uma jornada de evolução tecnológica: das primeiras engrenagens de software até uma arquitetura preparada para futuras integrações com sistemas físicos.

O objetivo não é apenas construir um robô, mas desenvolver um ecossistema inteligente composto por módulos independentes capazes de perceber, processar informações, comunicar estados e evoluir continuamente.

> 💡 *"A presença não depende totalmente da matéria."*

O Optimus explora novas formas de presença e interação através de código, visão computacional, interfaces holográficas e, futuramente, integração com hardware físico.

---

# 📚 Fundamentação Teórica

O desenvolvimento do Optimus é fundamentado em conceitos da Engenharia de Software moderna.

## Engenharia de Software Evolucionária — Roger Pressman

A arquitetura segue uma abordagem evolucionária, onde o sistema cresce através de ciclos incrementais de desenvolvimento.

Cada módulo é projetado considerando:

- evolução contínua;
- manutenção;
- expansão de funcionalidades;
- redução de acoplamento;
- adaptação tecnológica.

O Optimus não é tratado como um produto estático, mas como um sistema em constante evolução.

---

## Sistemas Sociotécnicos — Ian Sommerville

O projeto considera que sistemas inteligentes reais são formados pela interação entre diversos elementos:

- software;
- hardware;
- sensores;
- comunicação;
- ambiente;
- usuários.

Essa visão orienta a construção de uma arquitetura preparada para desafios reais de sistemas distribuídos, como latência, falhas, integração e disponibilidade.

---

# 🌌 Organização do Ecossistema

O Optimus é formado por múltiplos repositórios independentes que trabalham de forma integrada.

Cada componente possui uma responsabilidade específica dentro da arquitetura.


Optimus Robot Ecosystem

├── optimus-robot
│
├── vision-core
│
├── HologramOptimus
│
└── Hologram3d


---

# 🧠 optimus-robot

Repositório central de integração do sistema.

Responsável pelo núcleo computacional do Optimus.

Principais responsabilidades:

- cérebro computacional;
- API central;
- processamento de eventos;
- comunicação Redis Pub/Sub;
- gerenciamento de contexto;
- integração com Firebase/Firestore;
- testes automatizados;
- Docker e infraestrutura;
- documentação arquitetural.

## brain-core

O núcleo principal utiliza:

- Python;
- FastAPI;
- Uvicorn;
- Pydantic;
- Redis;
- Firebase Admin;
- Google Cloud Firestore;
- NumPy;
- Scikit-learn;
- Docker;
- Pytest.

Estrutura principal:


optimus-robot/

├── brain-core/
│
│ ├── app/
│ │ ├── core/
│ │ ├── models/
│ │ ├── routes/
│ │ └── services/
│ │
│ ├── tests/
│ ├── Dockerfile
│ ├── requirements.txt
│ ├── requirements-dev.txt
│ └── start.bat
│
├── Documentacao/
├── Arquitetura/
├── tests/
├── docker-compose.yml
└── README.md


---

# 👁️ vision-core

Repositório independente responsável pela percepção visual do Optimus.

Sua função é transformar informações do ambiente em eventos compreensíveis pelo sistema.

Responsabilidades:

- captura de vídeo;
- processamento de imagens;
- reconhecimento facial;
- integração com câmera ou DroidCam;
- publicação de eventos no Redis;
- registro local de eventos visuais.

Tecnologias:

- Python;
- OpenCV;
- face_recognition;
- Dlib;
- NumPy;
- Pillow;
- Redis;
- WebSockets.

Fluxo:


Câmera

↓

OpenCV

↓

Reconhecimento visual

↓

Evento vision.face_detected

↓

Redis Pub/Sub

↓

brain-core


Exemplo de evento:

```json
{
  "event_type": "vision.face_detected",
  "data": {
    "name": "Bruno",
    "known": true
  }
}
✨ HologramOptimus

Repositório independente responsável pela interface holográfica web.

Representa visualmente os estados internos do sistema.

Responsabilidades:

renderização da presença visual;
animações;
estados do robô;
comunicação em tempo real;
exibição de fala.

Estados representados:

idle;
speaking;
processing;
success;
error.

Tecnologias:

HTML5;
CSS;
JavaScript;
Three.js;
WebGL;
GLSL Shaders;
Web Speech API;
WebSockets.

Fluxo:

brain-core

↓

WebSocket

↓

HologramOptimus

↓

Estado visual e fala
🌐 Hologram3d

Projeto frontend experimental independente para evolução da interface 3D.

Não faz parte da pasta interna do optimus-robot.

Tecnologias:

React;
TypeScript;
Vite;
Three.js;
React Three Fiber;
React Three Drei;
WebGL.

Estrutura:

Hologram3d/

└── meu-projeto/

    ├── src/
    ├── public/
    ├── package.json
    ├── vite.config.ts
    └── tsconfig.json
🔄 Arquitetura Integrada

A comunicação entre os módulos segue uma arquitetura baseada em eventos.

vision-core

↓

Redis Pub/Sub

↓

brain-core

↓

Processamento de eventos
IA local
Memória/contexto
API FastAPI

↓

WebSocket

↓

HologramOptimus
Hologram3d
🔭 Visão Futura

O Optimus possui uma visão de evolução para integração com hardware físico.

Essas etapas fazem parte do planejamento futuro do projeto.

Possíveis evoluções:

sensores físicos;
firmware embarcado;
atuadores;
controle de dispositivos reais;
integração robótica.

Uma possibilidade estudada para futuras gerações é a utilização de plataformas modernas de hardware embarcado para aceleração de Inteligência Artificial, como o Arduino Ventuno Q.

Essa tecnologia representa uma visão futura de expansão do projeto e não faz parte da implementação atual.

A ideia é que, no futuro, o Optimus possa aproximar ainda mais software, inteligência artificial e mundo físico.

🧪 Engenharia de Qualidade

A qualidade acompanha todas as etapas de desenvolvimento.

O projeto utiliza conceitos de:

testes automatizados;
testes de integração;
validação de comunicação entre serviços;
documentação técnica;
evolução segura da arquitetura.

A engenharia de qualidade atua como uma camada de confiança para um sistema distribuído em crescimento.

🚀 Execução
Requisitos
Python 3.11+
Redis ou Docker
Dependências instaladas conforme requirements
Executando o Brain Core
cd brain-core

Criar ambiente:

python -m venv .venv

Ativar:

.\.venv\Scripts\Activate.ps1

Instalar:

pip install -r requirements.txt

Executar:

uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

API:

http://localhost:8000

Swagger:

http://localhost:8000/docs
🌎 Filosofia

O Optimus representa a união entre engenharia e imaginação.

A engenharia fornece a estrutura.

A inteligência artificial fornece novas possibilidades.

A visão de futuro fornece o propósito.

Cada módulo é uma engrenagem.

Cada integração é uma nova conexão.

Cada evolução aproxima o projeto da ideia inicial:

Das Engrenagens às Nuvens.