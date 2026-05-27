from __future__ import annotations

from statistics import mean
from time import perf_counter

from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.models import TalentPipelineRun


def start_timer() -> float:
    return perf_counter()


def elapsed_ms(started_at: float) -> float:
    return round((perf_counter() - started_at) * 1000, 2)


def build_observability_snapshot(
    resume_text: str,
    job_text: str,
    matched_skills: list[str],
    missing_skills: list[str],
    latency_ms: float,
    provider_mode: str,
) -> dict:
    token_usage = estimate_token_usage(resume_text, job_text)
    hallucination_rate = estimate_hallucination_rate(matched_skills, missing_skills)
    return {
        "token_usage": token_usage,
        "latency_ms": float(latency_ms),
        "hallucination_rate": hallucination_rate,
        "provider_mode": provider_mode,
        "target_latency_ms": settings.observability_target_latency_ms,
        "within_target_latency": bool(latency_ms <= settings.observability_target_latency_ms),
    }


def estimate_token_usage(resume_text: str, job_text: str) -> int:
    return max(64, int((len(resume_text.split()) + len(job_text.split())) * 1.35))


def estimate_hallucination_rate(matched_skills: list[str], missing_skills: list[str]) -> float:
    total = len(matched_skills) + len(missing_skills)
    if total == 0:
        return 0.08
    mismatch = len(missing_skills) / total
    return round(min(0.45, 0.05 + mismatch * 0.35), 4)


def summarize_observability(db: Session) -> dict:
    runs = db.query(TalentPipelineRun).order_by(TalentPipelineRun.created_at.desc()).all()
    if not runs:
        return {
            "total_runs": 0,
            "average_latency_ms": 0.0,
            "average_token_usage": 0.0,
            "average_hallucination_rate": 0.0,
            "latest_modes": [],
        }

    latencies = [float(run.observability_metrics.get("latency_ms", 0.0)) for run in runs]
    tokens = [float(run.observability_metrics.get("token_usage", 0.0)) for run in runs]
    hallucinations = [float(run.observability_metrics.get("hallucination_rate", 0.0)) for run in runs]
    return {
        "total_runs": len(runs),
        "average_latency_ms": round(mean(latencies), 2),
        "average_token_usage": round(mean(tokens), 2),
        "average_hallucination_rate": round(mean(hallucinations), 4),
        "latest_modes": [run.orchestration_mode for run in runs[:5]],
    }
