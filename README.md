# Gemma 4 Mobile LiteRT-LM Integration with Google ADK

An enterprise-ready, containerized integration of **Gemma 4** powered by **Google AI Edge LiteRT-LM** and orchestrated via **Google Agent Development Kit (ADK)** with a FastAPI Web UI.

---

## 🌟 Key Features

- **LiteRT-LM Engine Integration**: Serves quantized Gemma 4 model locally via OpenAI-compatible REST API endpoints (`/v1/models`, `/v1/chat/completions`).
- **Google ADK Orchestration**: Complete agent setup using `LiteLlm` connector and native ADK custom tools (`fetch_system_metrics`, `compute_addition`, `compute_multiplication`).
- **Web UI & REST API**: Interactive web application served via ADK FastAPI server on port `8000`.
- **Dockerized One-Click Deployment**: Runs both LiteRT model server and ADK Web server seamlessly inside Docker containers.
- **Model Storage Persistence**: Volume mounts local model registry to prevent re-downloading model binaries across container rebuilds.

---

## 🏗 Architecture

```text
  ┌─────────────────────────────────────────────────────────────┐
  │                      User / Web Browser                     │
  └──────────────────────────────┬──────────────────────────────┘
                                 │ http://<host>:8000
                                 ▼
  ┌─────────────────────────────────────────────────────────────┐
  │                   Google ADK Web UI (Port 8000)             │
  │                  (gemma4_production_agent)                  │
  └──────────────────────────────┬──────────────────────────────┘
                                 │ LiteLLM Connector
                                 ▼
  ┌─────────────────────────────────────────────────────────────┐
  │             LiteRT-LM OpenAI Server (Port 9379)              │
  │                     (Model: gemma-4-E2B-it)                 │
  └─────────────────────────────────────────────────────────────┘
```

---

## 🚀 Quickstart with Docker

### Prerequisites
- Docker & Docker Compose installed on host system.
- Model binary imported into `~/.litert-lm/models/gemma-4-E2B-it/`.

### Run Container
```bash
sudo docker compose up --build -d
```

### Access Services
- **ADK Web UI**: `http://<your-host-ip>:8000`
- **LiteRT OpenAI API**: `http://<your-host-ip>:9379/v1/models`

---

## 💻 Running Locally (Without Docker)

### 1. Setup Python Virtual Environment
```bash
python3 -m venv litert-env
source litert-env/bin/activate
pip install -r requirements.txt
```

### 2. Import & Verify Model
```bash
litert-lm import \
  --from-huggingface-repo litert-community/gemma-4-E2B-it-litert-lm \
  gemma-4-E2B-it.litertlm gemma-4-E2B-it
```

### 3. Start Model Server
```bash
litert-lm serve --port 9379
```

### 4. Run ADK CLI or Web UI
**CLI Mode:**
```bash
adk run gemma_agent
```

**Web UI Mode:**
```bash
adk web --host 0.0.0.0 --port 8000 ./
```

---

## 🛠 Project Structure

```text
.
├── Dockerfile              # Docker container build script
├── docker-compose.yml      # Multi-service container orchestration
├── entrypoint.sh           # Automated startup for LiteRT + ADK Web
├── requirements.txt        # Python package dependencies
├── README.md               # Project documentation
├── .gitignore              # Files excluded from version control
└── gemma_agent/
    ├── __init__.py
    ├── agent.py            # ADK Root Agent configuration & tool definitions
    ├── config.py           # Model configuration & LiteLlm connector setup
    └── tools.py            # Custom Python tools for system metrics & math
```

---

## 🔒 Security

No API keys or sensitive credentials are embedded in this repository. Local model serving runs securely over localhost and environment-configurable endpoints.
