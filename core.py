"""Core, explainable resume intelligence functions for CareerLens AI."""
from __future__ import annotations
import re
from pathlib import Path
from typing import Iterable

SKILL_TAXONOMY = {
    "Analytics": ["sql", "excel", "power bi", "tableau", "pandas", "numpy", "eda", "data cleaning", "statistics", "hypothesis testing", "regression", "forecasting", "matplotlib", "plotly"],
    "Programming": ["python", "r", "java", "c++", "javascript", "html", "css"],
    "Machine Learning & AI": ["machine learning", "deep learning", "nlp", "tf-idf", "finbert", "arima", "scikit-learn", "llm", "rag", "generative ai"],
    "Business": ["market research", "competitive analysis", "business development", "stakeholder management", "strategy", "project management", "kpi", "operations", "process improvement"],
    "Tools & Platforms": ["fastapi", "flask", "streamlit", "postgresql", "elasticsearch", "redis", "git", "docker"]
}

ACTION_VERBS = {"built", "developed", "analysed", "analyzed", "designed", "implemented", "evaluated", "benchmarked", "led", "automated", "created", "improved", "reduced", "increased", "launched", "managed", "conducted", "synthesized", "deployed", "integrated"}


def clean_text(text: str) -> str:
    text = text.replace("\x00", " ")
    return re.sub(r"\s+", " ", text).strip()


def extract_text(filename: str, content: bytes) -> str:
    suffix = Path(filename).suffix.lower()
    if suffix == ".txt" or suffix == ".md":
        return clean_text(content.decode("utf-8", errors="ignore"))
    if suffix == ".pdf":
        from pypdf import PdfReader
        import io
        reader = PdfReader(io.BytesIO(content))
        return clean_text(" ".join(page.extract_text() or "" for page in reader.pages))
    if suffix == ".docx":
        from docx import Document
        import io
        doc = Document(io.BytesIO(content))
        return clean_text(" ".join(p.text for p in doc.paragraphs))
    raise ValueError("Supported formats: PDF, DOCX, TXT and MD")


def extract_skills(text: str) -> dict[str, list[str]]:
    lower = f" {text.lower()} "
    found = {}
    for category, skills in SKILL_TAXONOMY.items():
        matches = sorted({s for s in skills if re.search(r"(?<![\w+#])" + re.escape(s) + r"(?![\w+#])", lower)})
        if matches:
            found[category] = matches
    return found


def all_skills(text: str) -> set[str]:
    return {skill for values in extract_skills(text).values() for skill in values}


def match_job(resume: str, jd: str) -> dict:
    """Hybrid lexical score: TF-IDF cosine similarity + explicit skill coverage."""
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english", sublinear_tf=True)
    try:
        matrix = vectorizer.fit_transform([resume, jd])
        similarity = float(cosine_similarity(matrix[0:1], matrix[1:2])[0, 0])
    except ValueError:
        similarity = 0.0
    rskills, jskills = all_skills(resume), all_skills(jd)
    matched, missing = sorted(rskills & jskills), sorted(jskills - rskills)
    coverage = len(matched) / len(jskills) if jskills else 0.0
    score = round(100 * (0.65 * similarity + 0.35 * coverage))
    return {"score": score, "similarity": round(similarity * 100, 1), "skill_coverage": round(coverage * 100, 1), "matched_skills": matched, "missing_skills": missing, "resume_skills": sorted(rskills), "jd_skills": sorted(jskills)}


def split_achievements(text: str) -> list[str]:
    # Resume-like bullet extraction; preserve sentence boundaries and avoid headings.
    lines = re.split(r"\n+|(?<=[.!?])\s+(?=[A-Z0-9])", text)
    candidates = []
    for line in lines:
        item = re.sub(r"^[\s•\-*–—]+", "", line).strip()
        if len(item.split()) >= 6 and len(item) <= 500:
            candidates.append(item)
    return list(dict.fromkeys(candidates))


def audit_achievements(text: str) -> list[dict]:
    results = []
    for item in split_achievements(text):
        lower = item.lower()
        has_action = any(re.search(r"\b" + re.escape(v) + r"\b", lower) for v in ACTION_VERBS)
        numbers = re.findall(r"\b\d+(?:\.\d+)?\s*%?|\b\d+[+]", item)
        evidence = bool(numbers)
        results.append({"achievement": item, "action_verb": has_action, "quantified_evidence": evidence, "status": "Review evidence" if not evidence else ("Strong structure" if has_action else "Add clear ownership verb"), "suggestion": "Add a verifiable metric or concrete output; do not invent one." if not evidence else ("Clarify your individual contribution and how the result was measured." if not has_action else "Retain supporting evidence for the stated metric.")})
    return results


def draft_bullet(achievement: str) -> str:
    """Conservative editing prompt; never adds metrics or facts."""
    sentence = achievement.strip().rstrip(".")
    return sentence if sentence[:1].isupper() else sentence[:1].upper() + sentence[1:]


def star_outline(achievement: str) -> dict[str, str]:
    return {
        "Situation": "What business, customer, research or operational context made this work necessary?",
        "Task": "What specific responsibility or outcome were you personally accountable for?",
        "Action": f"Explain the steps you personally took. Source note: {achievement}",
        "Result": "State the verified outcome, metric or deliverable. If no metric exists, describe the concrete output without inventing one."
    }
