from __future__ import annotations

from sqlalchemy.orm import Session

from app.db.models import SkillEvaluationMetric


def list_evaluation_metrics(db: Session) -> list[dict]:
    metrics = db.query(SkillEvaluationMetric).order_by(SkillEvaluationMetric.created_at.desc()).all()
    return [
        {
            "id": metric.id,
            "model_name": metric.model_name,
            "dataset_name": metric.dataset_name,
            "precision_score": metric.precision_score,
            "recall_score": metric.recall_score,
            "f1_score": metric.f1_score,
            "improvement_pct": metric.improvement_pct,
            "notes": metric.notes,
            "created_at": metric.created_at,
        }
        for metric in metrics
    ]
