from pathlib import Path
from uuid import uuid4

from fastapi import UploadFile

from app.core.config import settings


async def persist_upload(file: UploadFile) -> Path:
    settings.upload_dir.mkdir(parents=True, exist_ok=True)
    suffix = Path(file.filename or "resume.txt").suffix or ".txt"
    destination = settings.upload_dir / f"{uuid4().hex}{suffix}"
    content = await file.read()
    destination.write_bytes(content)
    return destination

