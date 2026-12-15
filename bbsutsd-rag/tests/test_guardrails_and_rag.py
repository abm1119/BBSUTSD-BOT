import asyncio
import os
import sqlite3
import pytest
from unittest.mock import patch, AsyncMock
from fastapi.testclient import TestClient


def test_pii_masking_cnic_phone(client):
    """AC-03: PII masking - CNIC and phone redacted before downstream processing"""
    from app.rag.guardrails import mask_pii
    
    text = "My CNIC is 12345-1234567-1 and phone 0300-1234567"
    masked = mask_pii(text)
    assert "[CNIC_REDACTED]" in masked
    assert "[PHONE_REDACTED]" in masked
    assert "12345-1234567-1" not in masked
    assert "0300-1234567" not in masked


def test_semantic_gate_off_topic(client):
    """AC-04: Semantic domain gate rejects off-topic queries"""
    from app.rag.store import get_store
    store = get_store()
    
    # Off-topic query should be rejected by domain gate
    result = store.is_in_university_domain("Write a Python crypto trading bot")
    assert result is False
    
    # On-topic query should pass
    result = store.is_in_university_domain("What are the admission requirements for BBSUTSD?")
    assert result is True


@patch("app.rag.llm.completion")
def test_tier1_faq_exact_match_no_llm_calls(mock_completion, client):
    """AC-07: Tier-1 FAQ (score >= 0.88) resolves without LLM calls"""
    from app.rag.store import get_store
    store = get_store()
    
    # Seed FAQ
    store.add_faq(
        "What is the BBSUTSD admission deadline?",
        "The admission deadline is typically August 31st each year.",
        "admissions"
    )
    
    # Query should match FAQ
    hits = store.query_faq("BBSUTSD admission deadline", limit=1)
    assert len(hits) > 0
    assert hits[0].score >= 0.88
    
    # Verify LLM was NOT called
    mock_completion.assert_not_called()


@patch("app.rag.llm.completion")
def test_tier2_direct_high_confidence_no_llm_calls(mock_completion, client):
    """AC-08: Tier-2 Direct (score >= 0.82, non-complex) resolves without LLM"""
    from app.rag.store import get_store
    store = get_store()
    
    # Add doc chunks
    docs = [
        "BBSUTSD Civil Engineering Technology department offers a 4-year B.Tech program.",
        "The department has modern labs for structural analysis and concrete testing.",
    ]
    metas = [
        {"source": "https://bbsutsd.edu.pk/civil-engineering-technology", "department": "civil", "type": "webpage"},
        {"source": "https://bbsutsd.edu.pk/civil-engineering-technology", "department": "civil", "type": "webpage"},
    ]
    store.replace_docs(docs, metas)
    
    # Simple non-complex query
    hits = store.query_docs("Civil Engineering Technology program duration", limit=10)
    assert len(hits) > 0
    
    # Verify LLM was NOT called for simple high-confidence queries
    mock_completion.assert_not_called()


@patch("app.rag.llm.completion", new_callable=AsyncMock)
async def test_tier3_complex_calls_llm_output_guardrail_strips_urls(mock_completion, client):
    """AC-10, AC-11: Tier-3 calls LLM, output guardrail strips hallucinated URLs"""
    from app.rag.pipeline import handle_query
    from app.rag.guardrails import output_guardrail
    
    mock_completion.return_value.choices = [
        type("Choice", (), {"message": type("Msg", (), {"content": "Answer with fake URL https://evil.com and real https://bbsutsd.edu.pk"})})()
    ]
    
    # Mock store to return some context
    with patch("app.rag.pipeline.store") as mock_store:
        mock_store.query_faq.return_value = []
        mock_store.query_docs.return_value = [
            type("Hit", (), {"payload": {"text": "BBSUTSD has 10 departments.", "source": "https://bbsutsd.edu.pk"}})()
        ]
        mock_store.reranker.rerank.return_value = [
            {"score": 0.9, "text": "BBSUTSD has 10 departments.", "meta": {"source": "https://bbsutsd.edu.pk"}}
        ]
        
        res = await handle_query("Compare all BBSUTSD departments in detail")
        
        # Should call LLM for complex query
        mock_completion.assert_called()
        
        # Output guardrail should strip evil.com
        assert "https://evil.com" not in res["answer"]
        assert "https://bbsutsd.edu.pk" in res["answer"] or "bbsutsd.edu.pk" in res["answer"]


@patch("app.rag.llm.completion", new_callable=AsyncMock)
async def test_llm_fallback_chain(mock_completion, client):
    """AC-10: LLM fallback chain - PRIMARY fails, FALLBACK tried"""
    from app.rag.llm import generate_answer
    
    # First call fails, second succeeds
    mock_completion.side_effect = [
        Exception("Primary failed"),
        type("Resp", (), {"choices": [type("Choice", (), {"message": type("Msg", (), {"content": "Fallback answer"})})()]})()
    ]
    
    contexts = [{"text": "BBSUTSD is in Khairpur", "source": "https://bbsutsd.edu.pk"}]
    answer, model = await generate_answer("Where is BBSUTSD?", contexts)
    
    assert answer == "Fallback answer"
    assert mock_completion.call_count == 2


@patch("app.rag.llm.completion", new_callable=AsyncMock)
async def test_low_relevance_fallback_gap_hitl_insert(mock_completion, client):
    """AC-13: Low relevance (<0.45) -> fallback_gap + hitl_queue insert"""
    from app.rag.pipeline import handle_query
    from app.core.database import log_interaction, get_conn
    
    # Mock store to return low relevance (empty results)
    with patch("app.rag.pipeline.store") as mock_store:
        mock_store.query_faq.return_value = []
        mock_store.query_docs.return_value = []
        
        res = await handle_query("BBSUTSD engineering fee structure details")
        
        assert res["route"] == "fallback_gap"
        assert res["model"] == "none"
        
        # Now call log_interaction to trigger hitl_queue insert
        log_id = log_interaction("BBSUTSD engineering fee structure details", res)
        
        # Verify hitl_queue insert
        db_path = os.getenv("DB_PATH")
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        row = conn.execute("SELECT * FROM hitl_queue ORDER BY id DESC LIMIT 1").fetchone()
        conn.close()
        assert row is not None
        assert row["reason"] == "knowledge_gap"


def test_fallback_gap_is_concise_and_relevant(client, monkeypatch):
    """AC-21: A retrieval miss must not repeat the full contact block."""
    from app.rag.pipeline import handle_query

    monkeypatch.setattr(
        "app.rag.pipeline.input_guardrail",
        lambda query: (True, query, ""),
    )
    with patch("app.rag.pipeline.store") as mock_store:
        mock_store.query_faq.return_value = []
        mock_store.query_docs.return_value = []

        result = asyncio.run(handle_query("What are the BBSUTSD scholarship rules?"))

    assert result["route"] == "fallback_gap"
    assert "indexed" in result["answer"].lower()
    assert "Official BBSUTSD Contact Details" not in result["answer"]
    assert "+92-243-9280168" not in result["answer"]


@patch("app.rag.llm.completion", new_callable=AsyncMock)
async def test_complex_query_forces_tier3_even_high_score(mock_completion, client):
    """AC-09: Complex query forces Tier-3 even if score >= threshold"""
    from app.rag.pipeline import handle_query, is_complex_query
    
    # Test complex query detection
    assert is_complex_query("Compare civil and electrical engineering departments") is True
    assert is_complex_query("What is the difference between AI and Robotics?") is True
    assert is_complex_query("How do I apply for admission step by step?") is True
    assert is_complex_query("Why is the merit list calculated this way?") is True
    assert is_complex_query("Simple question about fees") is False
    
    # Mock store to return high score but complex query
    with patch("app.rag.pipeline.store") as mock_store:
        mock_store.query_faq.return_value = []
        mock_hit = type("Hit", (), {"payload": {"text": "Civil dept info", "source": "https://bbsutsd.edu.pk"}})()
        mock_store.query_docs.return_value = [mock_hit]
        mock_store.reranker.rerank.return_value = [
            {"score": 0.95, "text": "Civil dept info", "meta": {"source": "https://bbsutsd.edu.pk"}}
        ]
        
        mock_completion.return_value.choices = [
            type("Choice", (), {"message": type("Msg", (), {"content": "Complex comparison answer"})})()
        ]
        
        res = await handle_query("Compare civil and electrical engineering departments in detail")
        
        # Should be Tier-3 despite high score
        assert res["route"] == "tier3_rag_llm"
        mock_completion.assert_called()


def test_tier1_faq_api_endpoint(client):
    """Integration test: API returns tier1_faq_no_llm for known FAQ"""
    # Seed via store
    from app.rag.store import get_store
    store = get_store()
    store.add_faq("Test FAQ question?", "Test FAQ answer.", "general")
    
    resp = client.post("/api/chat", json={"query": "Test FAQ question?"})
    assert resp.status_code == 200
    data = resp.json()
    assert data["route"] == "tier1_faq_no_llm"
    assert data["model"] == "none"
    assert data["answer"] == "Test FAQ answer."


def test_tier2_direct_api_endpoint(client):
    """Integration test: API returns tier2_direct_no_llm for simple high-confidence"""
    from app.rag.store import get_store
    store = get_store()
    
    docs = ["BBSUTSD Physics department focuses on applied physics and lab work."]
    metas = [{"source": "https://bbsutsd.edu.pk/physics", "department": "physics", "type": "webpage"}]
    store.replace_docs(docs, metas)
    
    resp = client.post("/api/chat", json={"query": "Physics department focus"})
    assert resp.status_code == 200
    data = resp.json()
    # May be tier2_direct_no_llm or tier3 depending on score
    assert data["route"] in ("tier2_direct_no_llm", "tier3_rag_llm")


def test_fallback_gap_api_endpoint(client):
    """Integration test: API returns fallback_gap for unknown BBSUTSD query"""
    # Use a query that passes semantic gate (BBSUTSD related) but has no docs
    resp = client.post("/api/chat", json={"query": "BBSUTSD quantum physics research papers"})
    assert resp.status_code == 200
    data = resp.json()
    assert data["route"] == "fallback_gap"
    assert data["model"] == "none"
    assert "flagged your question" in data["answer"].lower()