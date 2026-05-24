# AI Resume Screening & Job Match Platform

An end-to-end AI-powered resume screening platform that compares resumes against job descriptions and returns a match score, extracted skills, missing keywords, improvement suggestions, embedding-based similarity, and scan history.

## Tech Stack

- Backend: Python, FastAPI, SQLAlchemy, PostgreSQL, pgvector, Pydantic, PyMuPDF, pdfplumber
- AI/ML: OpenAI API or Hugging Face Inference API, embeddings, RAG-style retrieval helpers, prompt engineering
- Frontend: React, TypeScript, Tailwind CSS, Axios
- Infra: Docker, Docker Compose

## Features

- Resume upload for PDF and text resumes
- Job description creation from pasted text
- PDF/text parsing
- Skill extraction and taxonomy matching
- Hybrid scoring
- Missing skills and keyword gap detection
- Improvement suggestions
- Embedding similarity with cache-backed vector reuse
- Dashboard-style result visualization
- Previous scan history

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
        |
        v
postgres + pgvector
```

## Match Score Breakdown

- Technical Skills Match: 40%
- Experience Match: 25%
- Keyword Match: 20%
- Education/Project Match: 15%

## Project Structure

```text
backend/
  app/
  tests/
frontend/
  src/
sample_data/
docker-compose.yml
```

## Environment Variables

Create a `.env` file in the project root if you want hosted AI providers:

```env
OPENAI_API_KEY=
OPENAI_EMBEDDING_MODEL=text-embedding-3-small
OPENAI_CHAT_MODEL=gpt-4o-mini
HUGGINGFACE_API_KEY=
HUGGINGFACE_EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
DATABASE_URL=postgresql+psycopg://postgres:postgres@postgres:5432/resume_match
FRONTEND_API_URL=http://localhost:8000
EMBEDDING_PROVIDER=local
LLM_PROVIDER=local
```

`EMBEDDING_PROVIDER` supports `local`, `openai`, and `huggingface`.

`LLM_PROVIDER` supports `local` and `openai`.

## Run With Docker

```bash
docker compose up --build
```

Services:

- Frontend: [http://localhost:3001](http://localhost:3001)
- Backend: [http://localhost:8001/docs](http://localhost:8001/docs)
- Postgres: `localhost:5433`

These host ports were chosen to avoid common local conflicts on developer machines while keeping the container ports unchanged.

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

## Verification

### Backend Live Checks

Run these against the Dockerized backend:

```bash
python -m pytest backend/tests/test_live_api.py -q
```

### Frontend E2E Smoke Tests

Install Playwright once, then run:

```bash
cd frontend
npm install
npx playwright install chromium
npm run test:e2e
```

By default the E2E suite targets `http://localhost:3001`.

## Verified Runtime Notes

- Verified live with Docker Compose on `2026-05-24`.
- Confirmed upload, job description creation, analysis, results retrieval, history, dashboard summary, semantic resume search, and PDF parsing.
- The project now handles repeated embedding-cache writes safely and normalizes scores before storing JSON payloads.

## Demo Data

The repo includes fake resumes and synthetic job descriptions under [sample_data](D:\University work & documents & everything\University Projects\AI Resume Screening & Job Match Platform\sample_data).

## API Overview

- `POST /api/resume/upload`
- `POST /api/job-description`
- `POST /api/analyze`
- `GET /api/results/{id}`
- `GET /api/history`
- `GET /api/dashboard/summary`
- `POST /api/search/resumes`

## Notes

- No real private resumes are included.
- Embeddings are cached in PostgreSQL to reduce repeated analysis time.
- When hosted AI keys are not configured, the app falls back to a deterministic local embedding engine and rule-based recommendation generator so the project remains fully runnable.
