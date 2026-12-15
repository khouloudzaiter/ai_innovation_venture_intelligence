# Venture Intelligence Platform - Backend

FastAPI + LangGraph backend for the AI Innovation & Venture Intelligence Platform.
This first slice implements the **Opportunity Intelligence Agent**.

## Stack

- **FastAPI** — API layer
- **LangGraph** — agent workflow orchestration
- **LangChain** — LLM integration (OpenAI / Anthropic / mock)
- **Pydantic** — structured agent outputs and settings

## Layout

```
app/
  main.py                 FastAPI app factory
  config.py               Settings (env-driven)
  api/routes/
    health.py             GET /health
    opportunity.py        POST /api/opportunities/analyze
  agents/
    opportunity.py        Opportunity Intelligence Agent (LangGraph)
    schemas.py            Pydantic output models
    prompts.py            Agent prompts
    scoring.py            Weighted evaluation (0-5 grid)
    mock.py               Deterministic fallback (no API keys)
  services/
    llm.py                LLM provider abstraction
tests/
  test_opportunity.py
```

## Setup

```bash
uv sync --python 3.12
cp .env.example .env          # optional; defaults to mock mode
```

## Run

```bash
uv run uvicorn app.main:app --reload --port 8000
```

Interactive docs at http://127.0.0.1:8000/docs

## Test

```bash
uv run pytest
```

## LLM providers

Set `LLM_PROVIDER` to `mock` (default, no keys), `openai`, or `anthropic`
and provide the matching key in `.env`.

## API

### `POST /api/opportunities/analyze`

```json
{
  "idea": "IA pour optimiser la consommation énergétique des bâtiments industriels",
  "context": "optional extra context"
}
```

Returns an opportunity dossier: problem, target customer, potential solution,
evidence level, hypotheses to validate, and a weighted 0-5 evaluation score.
