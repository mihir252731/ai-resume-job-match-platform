from datetime import datetime

from pydantic import BaseModel, Field


class ResumeUploadResponse(BaseModel):
    id: int
    file_name: str
    extracted_skills: list[str]
    experience_years: float
    education_summary: str
    project_summary: str
    created_at: datetime


class JobDescriptionCreate(BaseModel):
    title: str = Field(min_length=2, max_length=255)
    company: str = Field(default="Demo Company", max_length=255)
    content: str = Field(min_length=20)


class JobDescriptionResponse(BaseModel):
    id: int
    title: str
    company: str
    content: str
    extracted_skills: list[str]
    created_at: datetime


class AnalyzeRequest(BaseModel):
    resume_id: int
    job_description_id: int


class AnalysisBreakdown(BaseModel):
    technical_skills_score: float
    experience_score: float
    keyword_score: float
    education_project_score: float
    embedding_similarity_score: float


class AnalysisResponse(BaseModel):
    id: int
    overall_score: float
    missing_skills: list[str]
    matched_skills: list[str]
    improvement_suggestions: list[str]
    analysis_summary: str
    score_breakdown: AnalysisBreakdown
    resume_id: int
    job_description_id: int
    created_at: datetime
    talent_pipeline: dict | None = None


class HistoryItem(BaseModel):
    analysis_id: int
    resume_name: str
    job_title: str
    company: str
    overall_score: float
    missing_skills: list[str]
    created_at: datetime


class DashboardSummary(BaseModel):
    total_scans: int
    average_score: float
    top_score: float
    recent_resume_names: list[str]
    top_missing_skills: list[str]


class ResumeSearchRequest(BaseModel):
    query: str = Field(min_length=10)
    limit: int = Field(default=5, ge=1, le=10)


class CandidateRankingRequest(BaseModel):
    job_description_id: int
    top_k: int = Field(default=5, ge=1, le=20)


class EvaluationMetricResponse(BaseModel):
    id: int
    model_name: str
    dataset_name: str
    precision_score: float
    recall_score: float
    f1_score: float
    improvement_pct: float
    notes: str
    created_at: datetime


class BenchmarkReportResponse(BaseModel):
    dataset_name: str
    resume_count: int
    average_latency_ms: float
    p95_latency_ms: float
    baseline_latency_ms: float
    latency_improvement_pct: float
    average_match_score: float
    average_keyword_score: float
    average_skill_match_score: float
    benchmark_notes: str
