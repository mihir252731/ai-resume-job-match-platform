from __future__ import annotations

import os

import httpx


BASE_URL = os.getenv("LIVE_API_BASE_URL", "http://localhost:8001")
SAMPLE_RESUME_NAME = "live_test_resume.txt"
SAMPLE_RESUME_TEXT = b"""Alex Carter
Python FastAPI React PostgreSQL pgvector Docker embeddings RAG prompt engineering
4 years experience building resume analysis dashboards and semantic search systems.
Bachelor of Science in Computer Science
"""


def test_health_endpoint():
    response = httpx.get(f"{BASE_URL}/health", timeout=20.0)
    response.raise_for_status()
    assert response.json() == {"status": "ok"}


def test_job_descriptions_seeded():
    response = httpx.get(f"{BASE_URL}/api/job-descriptions", timeout=20.0)
    response.raise_for_status()
    payload = response.json()
    assert payload
    assert payload[0]["title"]


def test_resume_upload_and_analysis_flow():
    upload_response = httpx.post(
        f"{BASE_URL}/api/resume/upload",
        files={"file": (SAMPLE_RESUME_NAME, SAMPLE_RESUME_TEXT, "text/plain")},
        timeout=30.0,
    )
    upload_response.raise_for_status()
    resume = upload_response.json()
    assert resume["file_name"] == SAMPLE_RESUME_NAME
    assert "python" in resume["extracted_skills"]

    job_response = httpx.get(f"{BASE_URL}/api/job-descriptions", timeout=20.0)
    job_response.raise_for_status()
    job_id = job_response.json()[0]["id"]

    analysis_response = httpx.post(
        f"{BASE_URL}/api/analyze",
        json={"resume_id": resume["id"], "job_description_id": job_id},
        timeout=30.0,
    )
    analysis_response.raise_for_status()
    analysis = analysis_response.json()
    assert analysis["overall_score"] >= 0
    assert "score_breakdown" in analysis

    result_response = httpx.get(f"{BASE_URL}/api/results/{analysis['id']}", timeout=20.0)
    result_response.raise_for_status()
    assert result_response.json()["id"] == analysis["id"]


def test_history_summary_and_search():
    history_response = httpx.get(f"{BASE_URL}/api/history", timeout=20.0)
    history_response.raise_for_status()
    assert isinstance(history_response.json(), list)

    summary_response = httpx.get(f"{BASE_URL}/api/dashboard/summary", timeout=20.0)
    summary_response.raise_for_status()
    summary = summary_response.json()
    assert "total_scans" in summary
    assert "top_missing_skills" in summary

    search_response = httpx.post(
        f"{BASE_URL}/api/search/resumes",
        json={"query": "Python FastAPI PostgreSQL pgvector Docker embeddings", "limit": 3},
        timeout=20.0,
    )
    search_response.raise_for_status()
    assert isinstance(search_response.json(), list)


def test_talent_intelligence_endpoints():
    summary_response = httpx.get(f"{BASE_URL}/api/talent-intelligence/summary", timeout=20.0)
    summary_response.raise_for_status()
    summary = summary_response.json()
    assert summary["project_name"].startswith("AI-Powered Talent Intelligence")

    evaluation_response = httpx.get(f"{BASE_URL}/api/talent-intelligence/evaluation", timeout=20.0)
    evaluation_response.raise_for_status()
    assert isinstance(evaluation_response.json(), list)

    benchmark_response = httpx.get(f"{BASE_URL}/api/talent-intelligence/benchmarks", timeout=20.0)
    benchmark_response.raise_for_status()
    benchmark = benchmark_response.json()
    assert benchmark["resume_count"] > 0

    jobs_response = httpx.get(f"{BASE_URL}/api/job-descriptions", timeout=20.0)
    jobs_response.raise_for_status()
    first_job_id = jobs_response.json()[0]["id"]

    ranking_response = httpx.post(
        f"{BASE_URL}/api/talent-intelligence/rank-candidates",
        json={"job_description_id": first_job_id, "top_k": 3},
        timeout=20.0,
    )
    ranking_response.raise_for_status()
    ranking = ranking_response.json()
    assert "candidates" in ranking
