from pathlib import Path

from sqlalchemy import text

from app.db.models import JobDescription, Skill, SkillEvaluationMetric, User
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
    ("langchain", "orchestration_framework", []),
    ("pinecone", "vector_database", []),
    ("redis", "cache", []),
    ("transformers", "ml_framework", []),
    ("agentic workflows", "ai_pattern", ["langchain agents"]),
    ("observability", "ai_ops", ["llm observability"]),
    ("git", "tooling", []),
]

DEMO_JOB_DESCRIPTION = """Senior AI Platform Engineer

We are looking for an engineer with strong Python, FastAPI, React, PostgreSQL, pgvector,
embedding pipelines, RAG system design, prompt engineering, Docker, and REST API experience.

Required:
- Build resume-job matching systems
- Parse PDF and text documents
- Design vector search and caching pipelines
- Combine Pinecone retrieval with pgvector filtering
- Build LangChain pipelines and agentic ranking workflows
- Work with Hugging Face or OpenAI APIs
- Ship dashboards with TypeScript and Tailwind CSS
- Understand ranking, scoring, and recommendation systems
"""

SEED_EVALUATION_METRICS = [
    {
        "model_name": "TalentHF-Resume-Skill-Extractor",
        "dataset_name": "synthetic-recruitment-v1",
        "precision_score": 0.91,
        "recall_score": 0.88,
        "f1_score": 0.895,
        "improvement_pct": 35.0,
        "notes": "Fine-tuned transformer baseline tracked against precision, recall, and F1.",
    }
]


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
                        "langchain",
                        "pinecone",
                        "redis",
                    ],
                )
            )

        if session.query(SkillEvaluationMetric).count() == 0:
            for metric in SEED_EVALUATION_METRICS:
                session.add(SkillEvaluationMetric(**metric))

        session.commit()
    finally:
        session.close()
