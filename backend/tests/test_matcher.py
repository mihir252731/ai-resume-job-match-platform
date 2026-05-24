from app.services.matcher import analyze_match


def test_analyze_match_returns_scores():
    result = analyze_match(
        resume_text="Python FastAPI React PostgreSQL Docker 4 years experience building AI dashboards",
        resume_skills=["python", "fastapi", "react", "postgresql", "docker"],
        resume_experience=4.0,
        resume_education="Bachelor of Science in Computer Science",
        resume_projects="Built AI platform dashboard and scoring pipeline",
        job_text="Need Python FastAPI React PostgreSQL Docker and RAG with 3+ years experience",
        job_skills=["python", "fastapi", "react", "postgresql", "docker", "rag"],
        resume_embedding=[0.5, 0.5, 0.5],
        job_embedding=[0.4, 0.5, 0.6],
    )

    assert result.overall_score > 0
    assert "rag" in result.missing_skills
    assert "python" in result.matched_skills

