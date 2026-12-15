import time
from flashrank import RerankRequest
from app.core.config import (
    BBSUTSD_CONTACT_BLOCK,
    BBSUTSD_FALLBACK,
    DIRECT_DOC_THRESHOLD,
    FAQ_EXACT_THRESHOLD,
    MIN_RELEVANCE_THRESHOLD,
)
from app.core.database import select_rl_arm
from app.rag.guardrails import GREETING_WORDS, input_guardrail, output_guardrail
from app.rag.llm import generate_answer
from app.rag.store import get_store

store = get_store()


def detect_intent(query: str) -> str:
    q = query.lower()
    if any(w in q for w in ("admission", "apply", "merit", "eligibility", "dae", "prospectus", "challan")):
        return "admissions"
    if any(w in q for w in ("civil", "electrical", "mechanical", "electronics", "computer", "cs", "ai", "robotics", "english", "physics", "bsrs", "department")):
        return "departments"
    if any(w in q for w in ("bus", "transport", "point", "hostel", "library", "timing", "hours", "contact", "phone")):
        return "campus_services"
    return "general"


def is_complex_query(query: str) -> bool:
    signals = ("compare", "difference", "explain", "how do i", "steps", "why", "eligibility and")
    return any(s in query.lower() for s in signals) or len(query.split()) > 12


async def handle_query(raw_query: str) -> dict:
    t0 = time.perf_counter()

    allowed, clean_q, reject_msg = input_guardrail(raw_query)
    if not allowed:
        return {
            "answer": reject_msg,
            "route": "guardrail_blocked",
            "arm": "none",
            "model": "none",
            "score": 0.0,
            "intent": "blocked",
            "contexts": [],
            "latency_ms": round((time.perf_counter() - t0) * 1000, 2),
        }

    if clean_q.lower() in GREETING_WORDS:
        return {
            "answer": "Assalam-o-Alaikum! Welcome to the **BBSUTSD Student Assistant**. Ask me about Engineering Technology, CS/AI/Robotics, English, Physics departments, Admissions, or Campus Services.",
            "route": "tier0_rule_no_llm",
            "arm": "none",
            "model": "none",
            "score": 1.0,
            "intent": "general",
            "contexts": [],
            "latency_ms": round((time.perf_counter() - t0) * 1000, 2),
        }

    if any(w in clean_q.lower() for w in ("office hour", "timing", "phone number", "contact email")) and len(clean_q.split()) <= 7:
        return {
            "answer": BBSUTSD_CONTACT_BLOCK,
            "route": "tier0_contact_no_llm",
            "arm": "none",
            "model": "none",
            "score": 1.0,
            "intent": "campus_services",
            "contexts": [BBSUTSD_CONTACT_BLOCK],
            "latency_ms": round((time.perf_counter() - t0) * 1000, 2),
        }

    intent = detect_intent(clean_q)
    arm = select_rl_arm(intent)

    faq_hits = store.query_faq(clean_q, limit=1)
    if faq_hits and faq_hits[0].score >= FAQ_EXACT_THRESHOLD:
        return {
            "answer": faq_hits[0].payload["answer"],
            "route": "tier1_faq_no_llm",
            "arm": arm,
            "model": "none",
            "score": round(faq_hits[0].score, 3),
            "intent": intent,
            "contexts": [faq_hits[0].payload["answer"]],
            "latency_ms": round((time.perf_counter() - t0) * 1000, 2),
        }

    raw_hits = store.query_docs(clean_q, limit=10)
    if not raw_hits:
        return {
            "answer": BBSUTSD_FALLBACK,
            "route": "fallback_gap",
            "arm": arm,
            "model": "none",
            "score": 0.0,
            "intent": intent,
            "contexts": [],
            "latency_ms": round((time.perf_counter() - t0) * 1000, 2),
        }

    passages = [{"id": i, "text": h.payload.get("text", h.payload.get("question", "")), "meta": h.payload} for i, h in enumerate(raw_hits)]
    reranked = store.reranker.rerank(RerankRequest(query=clean_q, passages=passages))
    top_k = 5 if arm == "top5_bullets" else 3
    top_results = reranked[:top_k]
    best_score = float(top_results[0]["score"])

    if best_score < MIN_RELEVANCE_THRESHOLD:
        return {
            "answer": BBSUTSD_FALLBACK,
            "route": "fallback_gap",
            "arm": arm,
            "model": "none",
            "score": round(best_score, 3),
            "intent": intent,
            "contexts": [],
            "latency_ms": round((time.perf_counter() - t0) * 1000, 2),
        }

    direct_thresh = 0.75 if arm == "aggressive_no_llm" else DIRECT_DOC_THRESHOLD
    if best_score >= direct_thresh and not is_complex_query(clean_q):
        top_doc = top_results[0]
        src = top_doc["meta"].get("source", "https://bbsutsd.edu.pk")
        return {
            "answer": f"{top_doc['text']}\n\n**Source:** {src}",
            "route": "tier2_direct_no_llm",
            "arm": arm,
            "model": "none",
            "score": round(best_score, 3),
            "intent": intent,
            "contexts": [top_doc["text"]],
            "latency_ms": round((time.perf_counter() - t0) * 1000, 2),
        }

    contexts = [{"text": r["text"], "source": r["meta"].get("source", "https://bbsutsd.edu.pk")} for r in top_results]
    style = "bullets" if arm == "top5_bullets" else "concise"
    raw_ans, model_used = await generate_answer(clean_q, contexts, style=style)
    safe_ans = output_guardrail(raw_ans, contexts)

    return {
        "answer": safe_ans,
        "route": "tier3_rag_llm",
        "arm": arm,
        "model": model_used,
        "score": round(best_score, 3),
        "intent": intent,
        "contexts": [c["text"] for c in contexts],
        "latency_ms": round((time.perf_counter() - t0) * 1000, 2),
    }
