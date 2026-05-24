import httpx

from app.core.config import settings


def generate_recommendations(
    matched_skills: list[str],
    missing_skills: list[str],
    summary: str,
    resume_text: str,
    job_text: str,
) -> list[str]:
    if settings.llm_provider.lower() == "openai" and settings.openai_api_key:
        return _openai_recommendations(matched_skills, missing_skills, summary, resume_text, job_text)
    return _local_recommendations(matched_skills, missing_skills, resume_text, job_text)


def _local_recommendations(
    matched_skills: list[str],
    missing_skills: list[str],
    resume_text: str,
    job_text: str,
) -> list[str]:
    suggestions: list[str] = []
    if missing_skills:
        suggestions.append(f"Add evidence for missing skills: {', '.join(missing_skills[:5])}.")
    suggestions.append("Quantify resume impact with metrics such as response time, throughput, or latency improvements.")
    if "project" not in resume_text.lower():
        suggestions.append("Add a dedicated projects section that mirrors the target job's AI platform work.")
    if "docker" in job_text.lower() and "docker" not in resume_text.lower():
        suggestions.append("Mention Docker or deployment workflows if you have used them in coursework, internships, or projects.")
    if matched_skills:
        suggestions.append(f"Move strong matching skills like {', '.join(matched_skills[:3])} closer to the top summary section.")
    return suggestions[:5]


def _openai_recommendations(
    matched_skills: list[str],
    missing_skills: list[str],
    summary: str,
    resume_text: str,
    job_text: str,
) -> list[str]:
    prompt = f"""
You are improving a resume for a job match analysis tool.
Return exactly 5 concise bullet recommendations as a JSON array of strings.

Matched skills: {matched_skills}
Missing skills: {missing_skills}
Summary: {summary}
Resume excerpt: {resume_text[:2500]}
Job description excerpt: {job_text[:2500]}
"""
    headers = {"Authorization": f"Bearer {settings.openai_api_key}"}
    payload = {
        "model": settings.openai_chat_model,
        "messages": [
            {"role": "system", "content": "Return only a JSON array of short recommendation strings."},
            {"role": "user", "content": prompt},
        ],
        "temperature": 0.2,
    }
    response = httpx.post(
        "https://api.openai.com/v1/chat/completions",
        headers=headers,
        json=payload,
        timeout=30.0,
    )
    response.raise_for_status()
    content = response.json()["choices"][0]["message"]["content"]
    cleaned = content.strip().removeprefix("```json").removesuffix("```").strip()
    try:
        import json

        parsed = json.loads(cleaned)
        if isinstance(parsed, list):
            return [str(item) for item in parsed[:5]]
    except Exception:
        pass
    return _local_recommendations(matched_skills, missing_skills, resume_text, job_text)

