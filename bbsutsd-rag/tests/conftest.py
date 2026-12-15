import os
import sys
import pytest


@pytest.fixture
def client(tmp_path):
    # Set up unique environment variables for each test
    db_path = tmp_path / "test.db"
    qdrant_path = tmp_path / "qdrant"
    os.environ["DB_PATH"] = str(db_path)
    os.environ["QDRANT_PATH"] = str(qdrant_path)
    os.environ["PRIMARY_LLM"] = "test/llama-3.1-8b-instant"
    os.environ["FALLBACK_LLMS"] = "test/fallback-model"
    os.environ["ADMIN_USERNAME"] = "testadmin"
    os.environ["ADMIN_PASSWORD"] = "testpass123"
    
    # Reload modules to pick up new environment variables
    modules_to_reload = [
        "app.core.config",
        "app.core.database",
        "app.rag.store",
        "app.rag.guardrails",
        "app.rag.pipeline",
        "app.rag.ingest",
        "app.web.routes",
        "app.main",
    ]
    for mod in modules_to_reload:
        if mod in sys.modules:
            del sys.modules[mod]
    
    from app.main import app
    from app.core.database import init_db
    init_db()
    from fastapi.testclient import TestClient
    with TestClient(app) as c:
        yield c
    
    # Cleanup environment variables
    for key in ["DB_PATH", "QDRANT_PATH", "PRIMARY_LLM", "FALLBACK_LLMS", "ADMIN_USERNAME", "ADMIN_PASSWORD"]:
        os.environ.pop(key, None)