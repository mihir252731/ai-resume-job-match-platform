from sqlalchemy import func
from sqlalchemy.orm import Session

from app.db.models import AnalysisResult, Resume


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
