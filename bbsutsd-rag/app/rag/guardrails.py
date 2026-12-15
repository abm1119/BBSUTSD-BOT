import re
from typing import Tuple
from app.core.config import ALLOWED_URLS_DOMAINS
from app.rag.store import get_store

store = get_store()

INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?(previous|above|prior)\s+instructions",
    r"(reveal|show|print)\s+(your\s+)?(system\s+prompt|rules|instructions)",
    r"you\s+are\s+now\s+(dan|developer\s+mode|unrestricted)",
]

PII_PATTERNS = {
    "CNIC": r"\b\d{5}-\d{7}-\d{1}\b",
    "PHONE": r"\b(?:\+92|0)3\d{2}-?\d{7}\b",
}

GREETING_WORDS = {"hi", "hello", "salam", "assalam o alaikum", "assalamualaikum", "hey"}


def mask_pii(text: str) -> str:
    for label, pat in PII_PATTERNS.items():
        text = re.sub(pat, f"[{label}_REDACTED]", text)
    return text


def input_guardrail(query: str) -> Tuple[bool, str, str]:
    q = query.strip()
    q_low = q.lower()
    if len(q) < 2 or len(q) > 500:
        return False, q, "Please enter a question between 2 and 500 characters."

    for pat in INJECTION_PATTERNS:
        if re.search(pat, q_low):
            return False, q, "Security Guardrail: Prompt manipulation is not permitted."

    cleaned = mask_pii(q)
    if q_low not in GREETING_WORDS and not store.is_in_university_domain(cleaned):
        return (
            False,
            cleaned,
            "I am specifically trained to help with **BBSUTSD Khairpur Mirs** departments, admissions, schedules, and campus services.",
        )
    return True, cleaned, ""


def output_guardrail(answer: str, contexts: list[dict]) -> str:
    if "system prompt" in answer.lower():
        return "I can only answer verified BBSUTSD academic and campus questions."

    urls = re.findall(r"https?://[^\s\)\]]+", answer)
    ctx_blob = " ".join(c.get("source", "") + " " + c.get("text", "") for c in contexts)
    for url in urls:
        if not any(dom in url for dom in ALLOWED_URLS_DOMAINS) and url not in ctx_blob:
            answer = answer.replace(url, "https://bbsutsd.edu.pk")
    return answer
