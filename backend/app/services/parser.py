from pathlib import Path

import fitz
import pdfplumber


def parse_resume_file(file_path: Path) -> str:
    suffix = file_path.suffix.lower()
    if suffix == ".pdf":
        text = _parse_pdf(file_path)
    else:
        text = file_path.read_text(encoding="utf-8", errors="ignore")
    return normalize_text(text)


def _parse_pdf(file_path: Path) -> str:
    text_parts: list[str] = []

    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text_parts.append(page.extract_text() or "")
    except Exception:
        text_parts.clear()

    if "".join(text_parts).strip():
        return "\n".join(text_parts)

    doc = fitz.open(file_path)
    try:
        return "\n".join(page.get_text() for page in doc)
    finally:
        doc.close()


def normalize_text(text: str) -> str:
    return "\n".join(line.strip() for line in text.splitlines() if line.strip())

