from dataclasses import dataclass

from app.services.embeddings import cosine_similarity
from app.services.skills_extractor import extract_keywords


@dataclass
class MatchResult:
    overall_score: float
    technical_skills_score: float
    experience_score: float
    keyword_score: float
    education_project_score: float
    embedding_similarity_score: float
    matched_skills: list[str]
    missing_skills: list[str]
    summary: str


def analyze_match(
    resume_text: str,
    resume_skills: list[str],
    resume_experience: float,
    resume_education: str,
    resume_projects: str,
    job_text: str,
    job_skills: list[str],
    resume_embedding: list[float],
    job_embedding: list[float],
) -> MatchResult:
    matched_skills = sorted(set(resume_skills).intersection(job_skills))
    missing_skills = sorted(set(job_skills).difference(resume_skills))

    skill_score = _ratio(len(matched_skills), max(len(set(job_skills)), 1)) * 100
    keyword_score = _keyword_alignment(resume_text, job_text)
    experience_score = _experience_alignment(resume_text, resume_experience, job_text)
    education_project_score = _education_project_alignment(resume_education, resume_projects, job_text)
    embedding_similarity = max(cosine_similarity(resume_embedding, job_embedding), 0.0) * 100

    overall_score = round(
        skill_score * 0.40
        + experience_score * 0.25
        + keyword_score * 0.20
        + education_project_score * 0.15,
        2,
    )

    summary = _build_summary(overall_score, matched_skills, missing_skills, embedding_similarity)

    return MatchResult(
        overall_score=overall_score,
        technical_skills_score=round(skill_score, 2),
        experience_score=round(experience_score, 2),
        keyword_score=round(keyword_score, 2),
        education_project_score=round(education_project_score, 2),
        embedding_similarity_score=round(embedding_similarity, 2),
        matched_skills=matched_skills,
        missing_skills=missing_skills,
        summary=summary,
    )


def _keyword_alignment(resume_text: str, job_text: str) -> float:
    resume_keywords = set(extract_keywords(resume_text))
    job_keywords = set(extract_keywords(job_text))
    overlap = len(resume_keywords.intersection(job_keywords))
    return _ratio(overlap, max(len(job_keywords), 1)) * 100


def _experience_alignment(resume_text: str, resume_experience: float, job_text: str) -> float:
    lowered_job = job_text.lower()
    desired = 3.0
    if "5+ years" in lowered_job or "5 years" in lowered_job:
        desired = 5.0
    elif "4+ years" in lowered_job or "4 years" in lowered_job:
        desired = 4.0
    elif "2+ years" in lowered_job or "2 years" in lowered_job:
        desired = 2.0

    if resume_experience <= 0:
        return 35.0 if "experience" in resume_text.lower() else 15.0
    return min((resume_experience / desired) * 100, 100.0)


def _education_project_alignment(education: str, projects: str, job_text: str) -> float:
    score = 0.0
    lowered = job_text.lower()
    if education:
        if "bachelor" in education.lower() or "master" in education.lower():
            score += 45.0
        else:
            score += 25.0
    if projects:
        project_keywords = ["platform", "dashboard", "pipeline", "system", "api"]
        hits = sum(1 for keyword in project_keywords if keyword in projects.lower() and keyword in lowered)
        score += min(55.0, hits * 15.0 + 20.0)
    return min(score, 100.0)


def _build_summary(score: float, matched_skills: list[str], missing_skills: list[str], embedding_similarity: float) -> str:
    strength = "strong" if score >= 75 else "moderate" if score >= 55 else "early-stage"
    matched_preview = ", ".join(matched_skills[:5]) if matched_skills else "limited direct overlap"
    missing_preview = ", ".join(missing_skills[:5]) if missing_skills else "no major gaps"
    return (
        f"This resume shows a {strength} match with key strengths in {matched_preview}. "
        f"Primary gaps include {missing_preview}. Semantic similarity is {embedding_similarity:.1f}%."
    )


def _ratio(value: int, total: int) -> float:
    if total <= 0:
        return 0.0
    return value / total

