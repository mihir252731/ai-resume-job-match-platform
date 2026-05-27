# AI-Powered Talent Intelligence & Resume Screening Platform

An end-to-end talent intelligence platform that compares resumes against job descriptions, ranks candidates, surfaces skill gaps, and now includes reproducible local benchmarking and evaluation workflows so the project is fully demonstrable without external credentials.

## Tech Stack

- Backend: Python, FastAPI, SQLAlchemy, PostgreSQL, pgvector, Pydantic, PyMuPDF, pdfplumber
- AI/ML: OpenAI API, Hugging Face, LangChain, embeddings, structured parsing, few-shot prompting
- Retrieval & Caching: pgvector, Pinecone-ready integration hooks, Redis-ready cache hooks
- Frontend: React, TypeScript, Tailwind CSS, Axios
- Infra: Docker, Docker Compose, Playwright

## What Is Fully Implemented

- Resume upload for PDF and text files
- Job description creation
- Hybrid match scoring
- Missing skill detection
- Improvement suggestions
- Semantic resume search
- Candidate ranking
- Talent intelligence summary page
- AI observability metrics
- Evaluation metrics endpoint
- Reproducible synthetic benchmark report endpoint
- Local runtime verification scripts and frontend smoke tests

## What Is Optional / Integration-Ready

- OpenAI provider execution
- Hugging Face hosted provider execution
- Pinecone live vector index
- Redis live cache

These integrations are wired as optional configuration points, but the project remains fully runnable and verifiable with local fallbacks.

## Architecture

```text
frontend (React + Tailwind)
        |
        v
backend (FastAPI)
  |- upload
  |- parser
  |- skills_extractor
  |- matcher
  |- embeddings
  |- recommendations
  |- history
  |- talent_pipeline
  |- ranking
  |- observability
  |- evaluation
  |- benchmarking
        |
        v
postgres + pgvector + local benchmark/eval reports
```

## Match Score Breakdown

- Technical Skills Match: 40%
- Experience Match: 25%
- Keyword Match: 20%
- Education/Project Match: 15%

## Talent Intelligence Layer

- LangChain-style orchestration metadata returned with analysis results
- Structured parsing metadata with Pydantic guardrails
- Agentic skill-gap and ranking outputs
- AI observability metrics for token usage, latency, and hallucination-rate estimates
- Candidate ranking snapshots
- Synthetic benchmark report with dataset size, latency, and scoring quality

## Project Structure

```text
backend/
  app/
  scripts/
  tests/
frontend/
  src/
  tests/
sample_data/
docker-compose.yml
```

## Environment Variables

Optional `.env` variables:

```env
OPENAI_API_KEY=
OPENAI_EMBEDDING_MODEL=text-embedding-3-small
OPENAI_CHAT_MODEL=gpt-4o-mini
HUGGINGFACE_API_KEY=
HUGGINGFACE_EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
HUGGINGFACE_SKILL_MODEL=distilbert/distilbert-base-uncased
PINECONE_API_KEY=
PINECONE_INDEX_NAME=talent-intelligence-resumes
REDIS_URL=
EMBEDDING_PROVIDER=local
LLM_PROVIDER=local
LANGCHAIN_ENABLED=true
VITE_API_BASE_URL=http://localhost:8001
```

## Run With Docker

```bash
docker compose up --build
```

Services:

- Frontend: [http://localhost:3001](http://localhost:3001)
- Backend: [http://localhost:8001/docs](http://localhost:8001/docs)
- Postgres: `localhost:5433`

## Local Development

### Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## API Overview

Core APIs:

- `POST /api/resume/upload`
- `POST /api/job-description`
- `POST /api/analyze`
- `GET /api/results/{id}`
- `GET /api/history`
- `GET /api/dashboard/summary`
- `POST /api/search/resumes`

Talent intelligence APIs:

- `GET /api/talent-intelligence/summary`
- `GET /api/talent-intelligence/observability`
- `GET /api/talent-intelligence/evaluation`
- `GET /api/talent-intelligence/benchmarks`
- `POST /api/talent-intelligence/rank-candidates`

## Benchmarking

Generate a local synthetic benchmark report:

```bash
cd backend
python scripts/generate_benchmark_report.py
```

The report is also created on demand by `GET /api/talent-intelligence/benchmarks`.

## Verification

### Backend Live Checks

```bash
docker compose exec -T backend sh -lc "LIVE_API_BASE_URL=http://localhost:8000 python -m pytest /app/tests/test_live_api.py -q"
```

If Docker is unavailable, a local venv runtime can also be used.

### Frontend E2E Smoke Tests

```bash
cd frontend
npm install
node .\node_modules\@playwright\test\cli.js install chromium
$env:PLAYWRIGHT_BROWSERS_PATH = (Join-Path (Get-Location) '.playwright-browsers')
npm run test:e2e
```

## Demo Data

The repo includes fake resumes and synthetic job descriptions under [sample_data](D:\University work & documents & everything\University Projects\AI Resume Screening & Job Match Platform\sample_data).

## Notes

- No real private resumes are included.
- The project is intentionally truthful about what is fully local and what is only integration-ready.
- The benchmark report is local and synthetic, so latency/quality numbers are reproducible and defensible within this repo.
