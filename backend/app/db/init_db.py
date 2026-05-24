from pathlib import Path

from sqlalchemy import text

from app.db.models import JobDescription, Skill, User
from app.db.session import Base, SessionLocal, engine


SEED_SKILLS = [
    ("python", "programming_language", ["py"]),
    ("fastapi", "backend_framework", []),
    ("react", "frontend_framework", ["reactjs"]),
    ("typescript", "programming_language", ["ts"]),
    ("postgresql", "database", ["postgres"]),
    ("pgvector", "database_extension", []),
    ("docker", "devops", []),
    ("sqlalchemy", "orm", []),
    ("pydantic", "backend_framework", []),
    ("openai api", "ai_platform", ["openai"]),
    ("hugging face", "ai_platform", ["huggingface"]),
    ("rag", "ai_pattern", ["retrieval augmented generation"]),
    ("prompt engineering", "ai_skill", []),
    ("embeddings", "ai_skill", ["vector embeddings"]),
    ("machine learning", "ai_skill", ["ml"]),
    ("nlp", "ai_skill", ["natural language processing"]),
    ("git", "tooling", []),
]

DEMO_JOB_DESCRIPTION = """Senior AI Platform Engineer

We are looking for an engineer with strong Python, FastAPI, React, PostgreSQL, pgvector,
embedding pipelines, RAG system design, prompt engineering, Docker, and REST API experience.

Required:
- Build resume-job matching systems
- Parse PDF and text documents
- Design vector search and caching pipelines
- Work with Hugging Face or OpenAI APIs
- Ship dashboards with TypeScript and Tailwind CSS
- Understand ranking, scoring, and recommendation systems
"""


def initialize_database() -> None:
    Path("uploads").mkdir(exist_ok=True)
    with engine.begin() as connection:
        connection.execute(text("CREATE EXTENSION IF NOT EXISTS vector"))
    Base.metadata.create_all(bind=engine)

    session = SessionLocal()
    try:
        if not session.query(User).first():
            session.add(User(email="demo@skillmatch.dev", full_name="Demo Candidate"))

        if session.query(Skill).count() == 0:
            for name, category, aliases in SEED_SKILLS:
                session.add(Skill(name=name, category=category, aliases=aliases))

        if session.query(JobDescription).count() == 0:
            session.add(
                JobDescription(
                    title="Senior AI Platform Engineer",
                    company="SkillMatch Labs",
                    content=DEMO_JOB_DESCRIPTION,
                    extracted_skills=[
                        "python",
                        "fastapi",
                        "react",
                        "postgresql",
                        "pgvector",
                        "embeddings",
                        "rag",
                        "prompt engineering",
                        "docker",
                        "openai api",
                        "hugging face",
                        "typescript",
                    ],
                )
            )

        session.commit()
    finally:
        session.close()

