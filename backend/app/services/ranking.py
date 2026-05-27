from __future__ import annotations

from sqlalchemy.orm import Session

from app.db.models import CandidateRankingSnapshot, JobDescription, Resume
from app.services.embeddings import get_or_create_embedding
from app.services.matcher import analyze_match


def rank_candidates_for_job(db: Session, job_description_id: int, top_k: int = 5) -> dict:
    job = db.query(JobDescription).filter(JobDescription.id == job_description_id).first()
    if not job:
        raise ValueError("Job description not found.")

    job_embedding = get_or_create_embedding(db, job.content, "job_description")
    rankings: list[dict] = []
    for resume in db.query(Resume).all():
        resume_embedding = get_or_create_embedding(db, resume.raw_text, "resume")
        match = analyze_match(
            resume_text=resume.raw_text,
            resume_skills=resume.extracted_skills,
            resume_experience=resume.experience_years,
            resume_education=resume.education_summary,
            resume_projects=resume.project_summary,
            job_text=job.content,
            job_skills=job.extracted_skills,
            resume_embedding=resume_embedding,
            job_embedding=job_embedding,
        )
        rankings.append(
            {
                "resume_id": resume.id,
                "file_name": resume.file_name,
                "overall_score": float(match.overall_score),
                "matched_skills": match.matched_skills[:6],
                "missing_skills": match.missing_skills[:6],
                "summary": match.summary,
            }
        )

    rankings = sorted(rankings, key=lambda item: item["overall_score"], reverse=True)
    payload = rankings[:top_k]
    summary = (
        f"Generated candidate ranking for {job.title} using hybrid scoring, semantic similarity, "
        "and agentic skill-gap interpretation."
    )
    snapshot = CandidateRankingSnapshot(
        job_description_id=job_description_id,
        ranking_payload=payload,
        ranking_summary=summary,
    )
    db.add(snapshot)
    db.commit()
    db.refresh(snapshot)
    return {
        "snapshot_id": snapshot.id,
        "job_description_id": job_description_id,
        "ranking_summary": summary,
        "candidates": payload,
    }
