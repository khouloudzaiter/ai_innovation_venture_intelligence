# AI Innovation & Venture Intelligence Platform

SaaS B2B platform for incubators, grandes écoles and venture studios that turns
their data, scientific knowledge and networks into entrepreneurial opportunities.

> Long-term goal: help incubators answer the strategic question
> *"Which new companies should we create — on which problems, with which
> technologies, and based on which evidence?"*

## Current scope

This repository currently contains the first slice of the system: the
**backend** with the **Opportunity Intelligence Agent**.

| Component | Status |
|---|---|
| FastAPI backend | Done |
| Opportunity Intelligence Agent (LangGraph) | Done |
| Market / Research / Venture Validation agents | Next |
| Next.js frontend (Venture Discovery, Deep Dive, Dashboard) | Next |
| PostgreSQL + pgvector knowledge engine | Next |

## Directory structure

```
.
├── backend/                 # FastAPI + LangGraph agents (Python)
│   ├── app/
│   │   ├── main.py          # FastAPI app factory
│   │   ├── config.py        # Settings (env-driven, pydantic-settings)
│   │   ├── api/
│   │   │   └── routes/      # HTTP endpoints
│   │   │       ├── health.py            # GET /health
│   │   │       └── opportunity.py       # POST /api/opportunities/analyze
│   │   ├── agents/
│   │   │   ├── opportunity.py   # Opportunity Intelligence Agent (LangGraph)
│   │   │   ├── schemas.py       # Pydantic output models
│   │   │   ├── prompts.py       # Agent prompts
│   │   │   ├── scoring.py       # Weighted evaluation (0-5 grid)
│   │   │   └── mock.py          # Deterministic fallback (no API keys)
│   │   └── services/
│   │       └── llm.py           # LLM provider abstraction (openai/anthropic/mock)
│   ├── tests/               # pytest tests
│   ├── pyproject.toml       # Dependencies (managed with uv)
│   ├── uv.lock              # Locked dependency versions
│   └── .env.example         # Environment variable template
└── README.md                # This file
```

## Quick start

Requires [uv](https://docs.astral.sh/uv/).

```bash
cd backend
uv sync --python 3.12
cp .env.example .env      # optional; defaults to mock mode
uv run uvicorn app.main:app --reload --port 8000
```

Open the interactive API docs at http://127.0.0.1:8000/docs

### Example request

```bash
curl -X POST http://127.0.0.1:8000/api/opportunities/analyze \
  -H "Content-Type: application/json" \
  -d '{"idea": "IA pour optimiser la consommation énergétique des bâtiments industriels"}'
```

Returns an opportunity dossier: problem, target customer, potential solution,
evidence level, hypotheses to validate, and a weighted 0-5 evaluation score.

### Tests

```bash
cd backend
uv run pytest
```

### LLM providers

Set `LLM_PROVIDER` in `backend/.env`:

- `mock` (default) — no API key, deterministic output
- `openai` — requires `OPENAI_API_KEY`
- `anthropic` — requires `ANTHROPIC_API_KEY`

## Tech stack (target)

| Component | Technology |
|---|---|
| Frontend | Next.js |
| Backend | Python + FastAPI |
| Database | PostgreSQL (+ pgvector) |
| LLM | Azure OpenAI (currently OpenAI/Anthropic/mock) |
| Orchestration | LangGraph |
| Storage | Azure Blob Storage |
| Auth | Microsoft Entra ID |
| Monitoring | Langfuse |
