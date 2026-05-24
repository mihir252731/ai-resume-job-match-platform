import hashlib
import math
from collections import Counter

import httpx
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.models import EmbeddingCache


def get_or_create_embedding(db: Session, text: str, source_type: str) -> list[float]:
    provider = settings.embedding_provider.lower()
    model_name = _model_name_for_provider(provider)
    content_hash = hashlib.sha256(f"{provider}:{model_name}:{text}".encode("utf-8")).hexdigest()
    cached = db.query(EmbeddingCache).filter(EmbeddingCache.content_hash == content_hash).first()
    if cached:
        return list(cached.embedding)

    embedding = create_embedding(text, provider)
    db.add(
        EmbeddingCache(
            content_hash=content_hash,
            source_type=source_type,
            provider=provider,
            model_name=model_name,
            content_preview=text[:200],
            embedding=embedding,
        )
    )
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        cached_after_conflict = db.query(EmbeddingCache).filter(EmbeddingCache.content_hash == content_hash).first()
        if cached_after_conflict:
            return list(cached_after_conflict.embedding)
        raise
    return embedding


def create_embedding(text: str, provider: str) -> list[float]:
    if provider == "openai" and settings.openai_api_key:
        return _normalize_dimensions(_openai_embedding(text))
    if provider == "huggingface" and settings.huggingface_api_key:
        return _normalize_dimensions(_huggingface_embedding(text))
    return _local_embedding(text)


def cosine_similarity(first: list[float], second: list[float]) -> float:
    numerator = sum(a * b for a, b in zip(first, second))
    left = math.sqrt(sum(a * a for a in first))
    right = math.sqrt(sum(b * b for b in second))
    if not left or not right:
        return 0.0
    return numerator / (left * right)


def _local_embedding(text: str) -> list[float]:
    dimensions = settings.local_embedding_dimensions
    buckets = [0.0] * dimensions
    tokens = text.lower().split()
    counts = Counter(tokens)
    for token, count in counts.items():
        digest = hashlib.sha256(token.encode("utf-8")).digest()
        for index in range(dimensions):
            buckets[index] += ((digest[index % len(digest)] / 255.0) - 0.5) * count

    norm = math.sqrt(sum(value * value for value in buckets)) or 1.0
    return [round(value / norm, 6) for value in buckets]


def _openai_embedding(text: str) -> list[float]:
    payload = {"input": text[:8000], "model": settings.openai_embedding_model}
    headers = {"Authorization": f"Bearer {settings.openai_api_key}"}
    response = httpx.post(
        "https://api.openai.com/v1/embeddings",
        json=payload,
        headers=headers,
        timeout=30.0,
    )
    response.raise_for_status()
    return response.json()["data"][0]["embedding"]


def _huggingface_embedding(text: str) -> list[float]:
    headers = {"Authorization": f"Bearer {settings.huggingface_api_key}"}
    response = httpx.post(
        f"https://api-inference.huggingface.co/pipeline/feature-extraction/{settings.huggingface_embedding_model}",
        json={"inputs": text[:4000]},
        headers=headers,
        timeout=30.0,
    )
    response.raise_for_status()
    data = response.json()
    if isinstance(data, list) and data and isinstance(data[0], list):
        flattened = data[0]
    else:
        flattened = data
    return [float(value) for value in flattened]


def _model_name_for_provider(provider: str) -> str:
    if provider == "openai":
        return settings.openai_embedding_model
    if provider == "huggingface":
        return settings.huggingface_embedding_model
    return f"local-hash-{settings.local_embedding_dimensions}"


def _normalize_dimensions(values: list[float]) -> list[float]:
    target = settings.local_embedding_dimensions
    if len(values) == target:
        return values
    if len(values) > target:
        chunk_size = len(values) / target
        reduced: list[float] = []
        for index in range(target):
            start = int(index * chunk_size)
            end = max(start + 1, int((index + 1) * chunk_size))
            chunk = values[start:end]
            reduced.append(sum(chunk) / len(chunk))
        return reduced
    return values + [0.0] * (target - len(values))
