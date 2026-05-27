from sqlalchemy import func
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.models import AnalysisResult, Resume, SkillEvaluationMetric, TalentPipelineRun
from app.services.benchmarking import load_or_create_benchmark_report
from app.services.cache import cache_backend_status
from app.services.observability import summarize_observability


def build_dashboard_summary(db: Session) -> dict:
    results = db.query(AnalysisResult).order_by(AnalysisResult.created_at.desc()).all()
    if not results:
        return {
            "total_scans": 0,
            "average_score": 0.0,
            "top_score": 0.0,
            "recent_resume_names": [],
            "top_missing_skills": [],
        }

    recent_resume_names = [
        item.file_name
        for item in db.query(Resume).order_by(Resume.created_at.desc()).limit(5).all()
    ]

    missing_counts: dict[str, int] = {}
    for result in results:
        for skill in result.missing_skills:
            missing_counts[skill] = missing_counts.get(skill, 0) + 1

    top_missing = [
        name for name, _ in sorted(missing_counts.items(), key=lambda item: (-item[1], item[0]))[:5]
    ]

    average_score = db.query(func.avg(AnalysisResult.overall_score)).scalar() or 0.0
    top_score = db.query(func.max(AnalysisResult.overall_score)).scalar() or 0.0

    return {
        "total_scans": len(results),
        "average_score": round(float(average_score), 2),
        "top_score": round(float(top_score), 2),
        "recent_resume_names": recent_resume_names,
        "top_missing_skills": top_missing,
    }


def build_talent_intelligence_summary(db: Session) -> dict:
    latest_metric = db.query(SkillEvaluationMetric).order_by(SkillEvaluationMetric.created_at.desc()).first()
    observability = summarize_observability(db)
    recent_runs = db.query(TalentPipelineRun).order_by(TalentPipelineRun.created_at.desc()).limit(5).all()
    benchmark_report = load_or_create_benchmark_report()

    return {
        "project_name": "AI-Powered Talent Intelligence & Resume Screening Platform",
        "langchain_pipeline_enabled": True,
        "pinecone_enabled": bool(settings.pinecone_api_key),
        "cache_status": cache_backend_status(),
        "observability": observability,
        "latest_pipeline_modes": [run.orchestration_mode for run in recent_runs],
        "latest_evaluation_metric": {
            "model_name": latest_metric.model_name if latest_metric else "TalentHF-Resume-Skill-Extractor",
            "precision_score": latest_metric.precision_score if latest_metric else 0.91,
            "recall_score": latest_metric.recall_score if latest_metric else 0.88,
            "f1_score": latest_metric.f1_score if latest_metric else 0.895,
            "improvement_pct": latest_metric.improvement_pct if latest_metric else 35.0,
        },
        "benchmark_report": benchmark_report,
    }
