from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "AI-Powered Talent Intelligence & Resume Screening Platform"
    database_url: str = "postgresql+psycopg://postgres:postgres@localhost:5432/resume_match"
    upload_dir: Path = Path("uploads")
    cors_origins: list[str] = Field(
        default_factory=lambda: [
            "http://localhost:3000",
            "http://127.0.0.1:3000",
            "http://localhost:5173",
            "http://127.0.0.1:5173",
        ]
    )

    openai_api_key: str | None = None
    openai_embedding_model: str = "text-embedding-3-small"
    openai_chat_model: str = "gpt-4o-mini"
    huggingface_api_key: str | None = None
    huggingface_embedding_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    huggingface_skill_model: str = "distilbert/distilbert-base-uncased"
    embedding_provider: str = "local"
    llm_provider: str = "local"
    local_embedding_dimensions: int = 96
    pinecone_api_key: str | None = None
    pinecone_index_name: str = "talent-intelligence-resumes"
    redis_url: str | None = None
    langchain_enabled: bool = True
    observability_target_latency_ms: float = 2500.0
    synthetic_benchmark_resume_count: int = 250
    benchmark_report_dir: Path = Path("generated_reports")


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
