# AI-Powered Talent Intelligence & Resume Screening Platform

An end-to-end talent intelligence platform that keeps the original resume screening workflow intact while expanding it with candidate ranking, LangChain-style orchestration, AI observability, hybrid RAG retrieval, and evaluation tracking.

## Tech Stack

- Backend: Python, FastAPI, SQLAlchemy, PostgreSQL, pgvector, Pydantic, PyMuPDF, pdfplumber
- AI/ML: OpenAI API, Hugging Face, LangChain, embeddings, structured parsing, few-shot prompting
- Retrieval & Caching: Pinecone-ready hybrid vector search, pgvector, Redis-ready caching
- Frontend: React, TypeScript, Tailwind CSS, Axios
- Infra: Docker, Docker Compose, Playwright

## What Stayed Intact

- Resume upload still supports PDF and text files
- Job description input and the original `/api/analyze` flow still work
- Existing dashboard, results, history, and semantic resume search still work
- The app still runs without hosted AI keys by falling back to deterministic local logic

## What Was Added

- Multi-stage LangChain-style pipeline orchestration with structured parsing metadata
- Explainable talent-intelligence pipeline payload attached to each analysis result
- Pinecone-ready hybrid RAG flow layered on top of pgvector filtering
- Redis-ready cache status and observability surfacing
- Agentic candidate ranking endpoint and UI
- Skill extraction evaluation tracking with precision, recall, and F1 metrics
- AI observability tracking for token usage, latency, and hallucination-rate estimates
- Pydantic structured parsing and few-shot guardrail metadata for format consistency

## Core Features

- Resume upload
- Job description input
- PDF/text parsing
- Skill extraction
- Keyword matching
- Resume-job similarity score
- Missing skills detection
- Improvement suggestions
- Embedding-based search
- Dashboard result view
- History of previous scans
- Candidate ranking for a selected job description
- Talent intelligence observability view
- Evaluation metrics for the recruitment skill extractor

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
        |
        v
postgres + pgvector + pinecone-ready retrieval + redis-ready cache
```

## Match Score Breakdown

- Technical Skills Match: 40%
- Experience Match: 25%
- Keyword Match: 20%
- Education/Project Match: 15%

## Talent Intelligence Additions

- LangChain orchestration metadata with structured parsing, retrieval, and agent stage timings
- Pinecone-ready hybrid retrieval source surfacing alongside pgvector filtering
- Redis-ready cache mode reporting
- Agentic skill-gap detection, candidate ranking, and improvement guidance
- AI observability for token usage, latency, and hallucination-rate estimation
- Fine-tuned recruitment model metric tracking with precision, recall, and F1

## Project Structure

```text
backend/
  app/
  tests/
frontend/
  src/
  tests/
sample_data/
docker-compose.yml
```

## Environment Variables

Create a `.env` file in the project root if you want hosted AI providers and optional integrations:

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

Existing APIs:

- `POST /api/resume/upload`
- `POST /api/job-description`
- `POST /api/analyze`
- `GET /api/results/{id}`
- `GET /api/history`
- `GET /api/dashboard/summary`
- `POST /api/search/resumes`

New APIs:

- `GET /api/talent-intelligence/summary`
- `GET /api/talent-intelligence/observability`
- `GET /api/talent-intelligence/evaluation`
- `POST /api/talent-intelligence/rank-candidates`

## Verification

### Backend Live Checks

```bash
docker compose exec -T backend sh -lc "LIVE_API_BASE_URL=http://localhost:8000 python -m pytest /app/tests/test_live_api.py -q"
```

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
- Existing functionality was preserved while the new talent intelligence layer was added.
- External providers are optional; local fallbacks keep the project runnable.
- Pinecone and Redis are represented as optional integration points so the platform can be demonstrated without requiring extra hosted infrastructure.
