from pathlib import Path

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.db.models import AnalysisResult, JobDescription, Resume
from app.db.session import get_db
from app.schemas.resume import (
    AnalysisResponse,
    DashboardSummary,
    HistoryItem,
    JobDescriptionCreate,
    JobDescriptionResponse,
    ResumeSearchRequest,
    ResumeUploadResponse,
)
from app.services.embeddings import get_or_create_embedding
from app.services.history import build_dashboard_summary
from app.services.matcher import analyze_match
from app.services.parser import normalize_text, parse_resume_file
from app.services.recommendations import generate_recommendations
from app.services.search import search_similar_resumes
from app.services.skills_extractor import (
    extract_education_summary,
    extract_experience_years,
    extract_project_summary,
    extract_skills,
)
from app.services.upload import persist_upload


router = APIRouter(prefix="/api", tags=["resume-matching"])


@router.post("/resume/upload", response_model=ResumeUploadResponse)
async def upload_resume(
    file: UploadFile = File(...),
    user_id: int | None = Form(default=None),
    db: Session = Depends(get_db),
):
    if not file.filename:
        raise HTTPException(status_code=400, detail="File name is required.")

    saved_path = await persist_upload(file)
    raw_text = parse_resume_file(saved_path)
    skills = extract_skills(raw_text)
    resume = Resume(
        user_id=user_id,
        file_name=file.filename,
        file_path=str(saved_path),
        raw_text=raw_text,
        extracted_skills=skills,
        experience_years=extract_experience_years(raw_text),
        education_summary=extract_education_summary(raw_text),
        project_summary=extract_project_summary(raw_text),
    )
    db.add(resume)
    db.commit()
    db.refresh(resume)
    return resume


@router.post("/job-description", response_model=JobDescriptionResponse)
def create_job_description(payload: JobDescriptionCreate, db: Session = Depends(get_db)):
    content = normalize_text(payload.content)
    job = JobDescription(
        title=payload.title,
        company=payload.company,
        content=content,
        extracted_skills=extract_skills(content),
    )
    db.add(job)
    db.commit()
    db.refresh(job)
    return job


@router.post("/analyze", response_model=AnalysisResponse)
def analyze_resume(payload: dict, db: Session = Depends(get_db)):
    resume_id = payload.get("resume_id")
    job_description_id = payload.get("job_description_id")
    if resume_id is None or job_description_id is None:
        raise HTTPException(status_code=400, detail="resume_id and job_description_id are required.")

    resume = db.query(Resume).filter(Resume.id == resume_id).first()
    job = db.query(JobDescription).filter(JobDescription.id == job_description_id).first()
    if not resume or not job:
        raise HTTPException(status_code=404, detail="Resume or job description not found.")

    resume_embedding = get_or_create_embedding(db, resume.raw_text, "resume")
    job_embedding = get_or_create_embedding(db, job.content, "job_description")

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
    recommendations = generate_recommendations(
        matched_skills=match.matched_skills,
        missing_skills=match.missing_skills,
        summary=match.summary,
        resume_text=resume.raw_text,
        job_text=job.content,
    )

    result = AnalysisResult(
        resume_id=resume.id,
        job_description_id=job.id,
        overall_score=float(match.overall_score),
        technical_skills_score=float(match.technical_skills_score),
        experience_score=float(match.experience_score),
        keyword_score=float(match.keyword_score),
        education_project_score=float(match.education_project_score),
        embedding_similarity_score=float(match.embedding_similarity_score),
        missing_skills=match.missing_skills,
        matched_skills=match.matched_skills,
        improvement_suggestions=recommendations,
        score_breakdown={
            "technical_skills_score": float(match.technical_skills_score),
            "experience_score": float(match.experience_score),
            "keyword_score": float(match.keyword_score),
            "education_project_score": float(match.education_project_score),
            "embedding_similarity_score": float(match.embedding_similarity_score),
        },
        analysis_summary=match.summary,
    )
    db.add(result)
    db.commit()
    db.refresh(result)
    return _serialize_result(result)


@router.get("/results/{result_id}", response_model=AnalysisResponse)
def get_result(result_id: int, db: Session = Depends(get_db)):
    result = db.query(AnalysisResult).filter(AnalysisResult.id == result_id).first()
    if not result:
        raise HTTPException(status_code=404, detail="Analysis result not found.")
    return _serialize_result(result)


@router.get("/history", response_model=list[HistoryItem])
def get_history(db: Session = Depends(get_db)):
    results = db.query(AnalysisResult).order_by(AnalysisResult.created_at.desc()).all()
    return [
        HistoryItem(
            analysis_id=item.id,
            resume_name=item.resume.file_name,
            job_title=item.job_description.title,
            company=item.job_description.company,
            overall_score=item.overall_score,
            missing_skills=item.missing_skills,
            created_at=item.created_at,
        )
        for item in results
    ]


@router.get("/dashboard/summary", response_model=DashboardSummary)
def get_dashboard_summary(db: Session = Depends(get_db)):
    return build_dashboard_summary(db)


@router.get("/resumes")
def list_resumes(db: Session = Depends(get_db)):
    items = db.query(Resume).order_by(Resume.created_at.desc()).all()
    return [
        {
            "id": item.id,
            "file_name": item.file_name,
            "extracted_skills": item.extracted_skills,
            "created_at": item.created_at,
        }
        for item in items
    ]


@router.get("/job-descriptions")
def list_job_descriptions(db: Session = Depends(get_db)):
    items = db.query(JobDescription).order_by(JobDescription.created_at.desc()).all()
    return [
        {
            "id": item.id,
            "title": item.title,
            "company": item.company,
            "extracted_skills": item.extracted_skills,
            "created_at": item.created_at,
        }
        for item in items
    ]


@router.post("/search/resumes")
def search_resumes(payload: ResumeSearchRequest, db: Session = Depends(get_db)):
    return search_similar_resumes(db, payload.query, payload.limit)


def _serialize_result(result: AnalysisResult) -> AnalysisResponse:
    return AnalysisResponse(
        id=result.id,
        overall_score=result.overall_score,
        missing_skills=result.missing_skills,
        matched_skills=result.matched_skills,
        improvement_suggestions=result.improvement_suggestions,
        analysis_summary=result.analysis_summary,
        score_breakdown=result.score_breakdown,
        resume_id=result.resume_id,
        job_description_id=result.job_description_id,
        created_at=result.created_at,
    )
