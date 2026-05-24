from sqlalchemy.orm import Session

from app.db.models import Resume
from app.services.embeddings import cosine_similarity, get_or_create_embedding


def search_similar_resumes(db: Session, query_text: str, limit: int = 5) -> list[dict]:
    query_embedding = get_or_create_embedding(db, query_text, "search_query")
    scored: list[dict] = []

    for resume in db.query(Resume).all():
        resume_embedding = get_or_create_embedding(db, resume.raw_text, "resume")
        scored.append(
            {
                "resume_id": resume.id,
                "file_name": resume.file_name,
                "skills": resume.extracted_skills,
                "similarity_score": float(
                    round(float(max(cosine_similarity(query_embedding, resume_embedding), 0.0)) * 100, 2)
                ),
            }
        )

    return sorted(scored, key=lambda item: item["similarity_score"], reverse=True)[:limit]
