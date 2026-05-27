import re
from collections import Counter


SKILL_PATTERNS: dict[str, list[str]] = {
    "python": [r"\bpython\b"],
    "fastapi": [r"\bfastapi\b"],
    "react": [r"\breact\b", r"\breactjs\b"],
    "typescript": [r"\btypescript\b", r"\bts\b"],
    "postgresql": [r"\bpostgresql\b", r"\bpostgres\b"],
    "pgvector": [r"\bpgvector\b"],
    "docker": [r"\bdocker\b", r"\bdocker compose\b"],
    "sqlalchemy": [r"\bsqlalchemy\b"],
    "pydantic": [r"\bpydantic\b"],
    "openai api": [r"\bopenai\b", r"\bopenai api\b"],
    "hugging face": [r"\bhugging face\b", r"\bhuggingface\b"],
    "rag": [r"\brag\b", r"\bretrieval augmented generation\b"],
    "prompt engineering": [r"\bprompt engineering\b", r"\bprompt design\b"],
    "embeddings": [r"\bembeddings\b", r"\bvector embeddings\b"],
    "machine learning": [r"\bmachine learning\b", r"\bml\b"],
    "nlp": [r"\bnlp\b", r"\bnatural language processing\b"],
    "langchain": [r"\blangchain\b"],
    "pinecone": [r"\bpinecone\b"],
    "redis": [r"\bredis\b"],
    "transformers": [r"\btransformers\b", r"\btransformer\b"],
    "agentic workflows": [r"\bagentic\b", r"\bagents?\b"],
    "observability": [r"\bobservability\b", r"\btoken usage\b", r"\bhallucination\b"],
    "tailwind css": [r"\btailwind\b", r"\btailwind css\b"],
    "axios": [r"\baxios\b"],
    "rest api": [r"\brest api\b", r"\bapi design\b"],
    "pdf parsing": [r"\bpdf\b", r"\bpdf parsing\b", r"\bpymupdf\b", r"\bpdfplumber\b"],
    "vector search": [r"\bvector search\b", r"\bsimilarity search\b"],
    "recommendation systems": [r"\brecommendation\b", r"\branking\b"],
}


def extract_skills(text: str) -> list[str]:
    lowered = text.lower()
    found = [skill for skill, patterns in SKILL_PATTERNS.items() if any(re.search(pattern, lowered) for pattern in patterns)]
    return sorted(set(found))


def extract_keywords(text: str, limit: int = 20) -> list[str]:
    tokens = re.findall(r"[a-zA-Z][a-zA-Z\-\+\.#]{2,}", text.lower())
    stop_words = {
        "with",
        "from",
        "that",
        "this",
        "have",
        "will",
        "your",
        "their",
        "about",
        "using",
        "build",
        "built",
        "work",
        "role",
        "team",
        "years",
        "experience",
        "skills",
        "engineer",
    }
    filtered = [token for token in tokens if token not in stop_words]
    counts = Counter(filtered)
    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return [keyword for keyword, _ in ranked[:limit]]


def extract_experience_years(text: str) -> float:
    matches = re.findall(r"(\d+)\+?\s+years?", text.lower())
    if not matches:
        return 0.0
    return float(max(int(value) for value in matches))


def extract_education_summary(text: str) -> str:
    lines = text.splitlines()
    relevant = [line for line in lines if any(word in line.lower() for word in ["bachelor", "master", "phd", "university", "college"])]
    return " | ".join(relevant[:3])


def extract_project_summary(text: str) -> str:
    lines = text.splitlines()
    relevant = [line for line in lines if any(word in line.lower() for word in ["project", "platform", "dashboard", "pipeline", "system"])]
    return " | ".join(relevant[:3])
