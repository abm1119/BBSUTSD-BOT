"""Slice 3 — RL Bandit, Feedback, HITL Self-Evolution, Admin, Safe Ingestion.

Maps to AC-14..AC-20. All offline: httpx.Client is faked, no real LLM needed
(Tier-3 not exercised here).
"""
import json
import os
import sqlite3
from pathlib import Path

import pytest

ADMIN = ("testadmin", "testpass123")
PROJECT_ROOT = Path(__file__).parent.parent

_PAGE_TEXT = (
    "BBSUTSD Khairpur Mirs departments admissions eligibility merit_list fee "
    "structure campus library transport hostel examinations timetable registrar "
    "office civil electrical mechanical electronics computer_science physics "
    "english robotics artificial_intelligence "
) * 30
PAGE_HTML = f"<html><body><main><p>{_PAGE_TEXT}</p></main></body></html>"


class _FakeResponse:
    status_code = 200

    def __init__(self, text=PAGE_HTML):
        self.text = text


class _FakeHttpxClient:
    """Fake httpx.Client (context-manager protocol) returning canned HTML."""

    def __init__(self, *args, **kwargs):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def get(self, url):
        return _FakeResponse()


def _conn():
    from app.core.database import get_conn

    return get_conn()


def _insert_log(intent="admissions", arm="top3_concise", model="none", query="seeded query"):
    from datetime import datetime, timezone

    now = datetime.now(timezone.utc).isoformat()
    with _conn() as conn:
        cur = conn.execute(
            """INSERT INTO query_logs
               (query, intent, route_used, arm_used, model_used, answer, top_score, latency_ms, created_at)
               VALUES (?, ?, 'tier1_faq_no_llm', ?, ?, 'seeded answer', 0.9, 1.0, ?)""",
            (query, intent, arm, model, now),
        )
        return cur.lastrowid


def _seed_bandit(intent, arm, alpha=2.0, beta=2.0):
    with _conn() as conn:
        conn.execute(
            "INSERT OR REPLACE INTO rl_bandit (intent, arm, alpha, beta) VALUES (?, ?, ?, ?)",
            (intent, arm, alpha, beta),
        )


def _get_bandit(intent, arm):
    with _conn() as conn:
        row = conn.execute(
            "SELECT alpha, beta FROM rl_bandit WHERE intent=? AND arm=?", (intent, arm)
        ).fetchone()
    return (row["alpha"], row["beta"]) if row else None


def _insert_hitl(query, bot_answer="fallback bot answer", reason="knowledge_gap", department="general"):
    from datetime import datetime, timezone

    now = datetime.now(timezone.utc).isoformat()
    with _conn() as conn:
        cur = conn.execute(
            """INSERT INTO hitl_queue (query, bot_answer, reason, department, created_at)
               VALUES (?, ?, ?, ?, ?)""",
            (query, bot_answer, reason, department, now),
        )
        return cur.lastrowid


def _get_hitl(hitl_id):
    with _conn() as conn:
        return conn.execute("SELECT * FROM hitl_queue WHERE id=?", (hitl_id,)).fetchone()


def _collection_count(store, name):
    return store.qdrant.count(collection_name=name).count


def test_rl_arm_selection_thompson(client):
    """AC-14: select_rl_arm samples Beta(alpha,beta), picks highest sample."""
    from app.core.database import ARMS, select_rl_arm

    _seed_bandit("admissions", "top3_concise", alpha=1000.0, beta=1.0)
    for arm in ARMS:
        if arm != "top3_concise":
            _seed_bandit("admissions", arm, alpha=1.0, beta=1000.0)

    for _ in range(20):
        assert select_rl_arm("admissions") == "top3_concise"

    # Unseen intent still returns a valid arm (default priors).
    assert select_rl_arm("brand_new_intent") in ARMS


def test_feedback_positive_updates_alpha(client):
    """AC-15: rating=1 -> feedback=1, alpha += 1.0, no HITL row."""
    _seed_bandit("admissions", "top3_concise", 2.0, 2.0)
    log_id = _insert_log(intent="admissions", arm="top3_concise", query="positive fb query")

    resp = client.post(f"/ui/feedback/{log_id}", data={"rating": "1"})
    assert resp.status_code == 200

    with _conn() as conn:
        row = conn.execute("SELECT feedback FROM query_logs WHERE id=?", (log_id,)).fetchone()
    assert row["feedback"] == 1
    assert _get_bandit("admissions", "top3_concise") == (3.0, 2.0)

    with _conn() as conn:
        hitl = conn.execute(
            "SELECT COUNT(*) FROM hitl_queue WHERE query='positive fb query'"
        ).fetchone()[0]
    assert hitl == 0


def test_feedback_negative_updates_beta_and_hitl(client):
    """AC-16: rating=-1 -> feedback=-1, beta += 1.0, HITL negative_feedback row."""
    _seed_bandit("admissions", "top3_concise", 2.0, 2.0)
    log_id = _insert_log(intent="admissions", arm="top3_concise", query="negative fb query")

    resp = client.post(f"/ui/feedback/{log_id}", data={"rating": "-1"})
    assert resp.status_code == 200

    with _conn() as conn:
        row = conn.execute("SELECT feedback FROM query_logs WHERE id=?", (log_id,)).fetchone()
    assert row["feedback"] == -1
    assert _get_bandit("admissions", "top3_concise") == (2.0, 3.0)

    with _conn() as conn:
        hitl = conn.execute(
            "SELECT * FROM hitl_queue WHERE query='negative fb query' ORDER BY id DESC"
        ).fetchone()
    assert hitl is not None
    assert hitl["reason"] == "negative_feedback"
    assert hitl["status"] == "pending"


def test_feedback_returns_htmx_partial(client):
    """AC-15/16: feedback response is the HTMX ack partial."""
    log_id = _insert_log(query="partial fb query")

    resp = client.post(f"/ui/feedback/{log_id}", data={"rating": "1"})
    assert resp.status_code == 200
    assert resp.headers["content-type"].startswith("text/html")
    assert "RL rewarded" in resp.text

    resp = client.post(f"/ui/feedback/{log_id}", data={"rating": "-1"})
    assert resp.status_code == 200
    assert "Flagged for HITL review" in resp.text


def test_feedback_unknown_log_is_noop(client):
    """Feedback for a missing log_id must not 500."""
    resp = client.post("/ui/feedback/999999", data={"rating": "1"})
    assert resp.status_code == 200


def test_admin_auth_required(client):
    """All /admin* routes require Basic Auth (401 + WWW-Authenticate)."""
    resp = client.get("/admin")
    assert resp.status_code == 401
    assert "basic" in resp.headers.get("www-authenticate", "").lower()
    assert 'realm="BBSUTSD Admin"' in resp.headers.get("www-authenticate", "")

    resp = client.get("/admin", auth=("testadmin", "wrong-password"))
    assert resp.status_code == 401

    resp = client.get("/admin", auth=ADMIN)
    assert resp.status_code == 200


def test_admin_shows_metrics_bandits_hitl(client):
    """GET /admin (auth) renders totals, bandits and pending HITL items."""
    _insert_log(intent="admissions", arm="top3_concise", model="none")
    _seed_bandit("admissions", "top3_concise", 5.0, 2.0)
    _insert_hitl("unique admin dashboard hitl query xyz")

    resp = client.get("/admin", auth=ADMIN)
    assert resp.status_code == 200
    assert "Total Queries" in resp.text
    assert "Zero-LLM" in resp.text
    assert "top3_concise" in resp.text
    assert "unique admin dashboard hitl query xyz" in resp.text


def test_hitl_approve_upserts_faq(client):
    """AC-17: approve -> status=approved + entry in bbsutsd_faq, queryable Tier-1."""
    from app.rag.store import get_store

    query = "What is BBSUTSD hostel allotment merit criteria for students?"
    hitl_id = _insert_hitl(query)

    # Unauthenticated approve must be rejected and leave item pending.
    resp = client.post(
        f"/admin/hitl/{hitl_id}/approve",
        data={"answer": "should not stick", "department": "campus_services"},
    )
    assert resp.status_code == 401
    assert _get_hitl(hitl_id)["status"] == "pending"

    resp = client.post(
        f"/admin/hitl/{hitl_id}/approve",
        auth=ADMIN,
        data={"answer": "Verified hostel allotment answer XYZ.", "department": "campus_services"},
    )
    assert resp.status_code == 200
    assert "Approved" in resp.text

    row = _get_hitl(hitl_id)
    assert row["status"] == "approved"
    assert row["approved_answer"] == "Verified hostel allotment answer XYZ."
    assert row["department"] == "campus_services"

    hits = get_store().query_faq(query, limit=1)
    assert hits and hits[0].score >= 0.88
    assert hits[0].payload["answer"] == "Verified hostel allotment answer XYZ."


def test_hitl_reject_marks_rejected(client):
    """AC-18: reject -> status=rejected."""
    hitl_id = _insert_hitl("reject me please BBSUTSD query")

    resp = client.post(f"/admin/hitl/{hitl_id}/reject")
    assert resp.status_code == 401
    assert _get_hitl(hitl_id)["status"] == "pending"

    resp = client.post(f"/admin/hitl/{hitl_id}/reject", auth=ADMIN)
    assert resp.status_code == 200
    assert "Dismissed" in resp.text
    assert _get_hitl(hitl_id)["status"] == "rejected"


def test_self_evolution_proof(client):
    """AC-17 E2E: fallback_gap -> HITL approve -> same query is Tier-1 FAQ."""
    query = "What are the admission requirements for BBSUTSD?"

    resp = client.post("/api/chat", json={"query": query})
    assert resp.status_code == 200
    first = resp.json()
    assert first["route"] == "fallback_gap", first
    assert first["model"] == "none"

    with _conn() as conn:
        hitl = conn.execute(
            "SELECT id FROM hitl_queue WHERE query=? AND status='pending' ORDER BY id DESC LIMIT 1",
            (query,),
        ).fetchone()
    assert hitl is not None
    hitl_id = hitl["id"]

    approved = "BBSUTSD admission requires intermediate (FA/FSc) with at least 45% marks; apply online."
    resp = client.post(
        f"/admin/hitl/{hitl_id}/approve",
        auth=ADMIN,
        data={"answer": approved, "department": "admissions"},
    )
    assert resp.status_code == 200

    resp = client.post("/api/chat", json={"query": query})
    assert resp.status_code == 200
    second = resp.json()
    assert second["route"] == "tier1_faq_no_llm", second
    assert second["model"] == "none"
    assert second["answer"] == approved


def test_ingestion_seeds_faq_once(client, monkeypatch):
    """AC-19: ingestion seeds bbsutsd_faq from default_qa.json exactly once."""
    from app.rag.ingest import run_full_ingestion
    from app.rag.store import get_store

    monkeypatch.setattr("app.rag.ingest.httpx.Client", _FakeHttpxClient)
    store = get_store()
    assert _collection_count(store, "bbsutsd_faq") == 0

    with open(PROJECT_ROOT / "data" / "default_qa.json", encoding="utf-8") as f:
        seed_qa = json.load(f)

    stats = run_full_ingestion()
    assert stats["faqs_seeded"] == len(seed_qa)
    assert _collection_count(store, "bbsutsd_faq") == len(seed_qa)

    first = seed_qa[0]
    hits = store.query_faq(first["question"], limit=1)
    assert hits and hits[0].payload["answer"] == first["answer"]

    # Second run: no duplicate seeding; HITL-added FAQ also preserved (+1).
    store.add_faq("HITL added after seed question?", "HITL added after seed answer.", "general")
    stats2 = run_full_ingestion()
    assert stats2["faqs_seeded"] == 0
    assert _collection_count(store, "bbsutsd_faq") == len(seed_qa) + 1


def test_ingestion_targets_current_official_pages(client):
    """AC-21: ingestion uses current official routes instead of retired paths."""
    from app.rag.ingest import SEED_URLS

    assert "https://bbsutsd.edu.pk/admissions-announcements/" in SEED_URLS
    for program in ("cet", "elet", "met", "eset", "cs", "ai", "robotics-ai", "english", "physics"):
        assert f"https://bbsutsd.edu.pk/undergraduate-program/{program}/" in SEED_URLS
    assert "https://bbsutsd.edu.pk/admission" not in SEED_URLS
    assert "https://bbsutsd.edu.pk/contact-us" not in SEED_URLS
    assert "https://bbsutsd.edu.pk/civil-engineering-technology" not in SEED_URLS


def test_ingestion_preserves_faq_replaces_docs(client, monkeypatch):
    """AC-19/20: re-ingestion replaces bbsutsd_docs, never touches bbsutsd_faq."""
    from app.rag.ingest import run_full_ingestion
    from app.rag.store import get_store

    monkeypatch.setattr("app.rag.ingest.httpx.Client", _FakeHttpxClient)
    store = get_store()

    store.add_faq("HITL verified unique question?", "HITL verified unique answer.", "general")
    assert _collection_count(store, "bbsutsd_faq") == 1

    stats = run_full_ingestion()
    assert stats["doc_chunks_indexed"] > 0
    docs_first = _collection_count(store, "bbsutsd_docs")
    assert docs_first == stats["doc_chunks_indexed"]
    assert _collection_count(store, "bbsutsd_faq") == 1
    hits = store.query_faq("HITL verified unique question?", limit=1)
    assert hits and hits[0].payload["answer"] == "HITL verified unique answer."

    # Second ingestion via the admin endpoint: docs replaced (not doubled).
    resp = client.post("/admin/ingest", auth=ADMIN)
    assert resp.status_code == 200
    assert "Indexed" in resp.text
    assert _collection_count(store, "bbsutsd_docs") == docs_first
    assert _collection_count(store, "bbsutsd_faq") == 1
    hits = store.query_faq("HITL verified unique question?", limit=1)
    assert hits and hits[0].payload["answer"] == "HITL verified unique answer."
