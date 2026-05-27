from __future__ import annotations

import hashlib
import json
from typing import Any

from app.core.config import settings


_memory_cache: dict[str, Any] = {}


def get_cache_key(prefix: str, payload: dict | list | str) -> str:
    raw = payload if isinstance(payload, str) else json.dumps(payload, sort_keys=True)
    digest = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    return f"{prefix}:{digest}"


def set_cached_payload(key: str, payload: Any) -> None:
    _memory_cache[key] = payload


def get_cached_payload(key: str) -> Any | None:
    return _memory_cache.get(key)


def cache_backend_status() -> dict[str, str | bool]:
    return {
        "redis_configured": bool(settings.redis_url),
        "cache_mode": "redis" if settings.redis_url else "in-memory",
    }
