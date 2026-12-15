"""Slice 4 — Evals, Security Audit, Hardening.

Maps to specs/02-test-and-tracer-plan.md section 5 and AGENTS.md security
rules. Static scans are deterministic and offline; the evals subprocess runs
with isolated temp DB/Qdrant and must never call a real LLM.
"""
import ast
import os
import re
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
FORBIDDEN_RE = re.compile(r"\b(torch|tensorflow|transformers)\b", re.IGNORECASE)


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_no_forbidden_imports():
    """requirements.txt and app/**/*.py (+ evals.py) contain no heavy ML frameworks."""
    targets = [PROJECT_ROOT / "requirements.txt", PROJECT_ROOT / "evals.py"]
    targets += sorted((PROJECT_ROOT / "app").rglob("*.py"))
    offenders = []
    for path in targets:
        if FORBIDDEN_RE.search(_read(path)):
            offenders.append(str(path.relative_to(PROJECT_ROOT)))
    assert offenders == [], f"Forbidden ML frameworks found in: {offenders}"


def test_no_unsafe_safe_filter():
    """No Jinja2 |safe filter anywhere in templates (autoescaping stays effective)."""
    offenders = []
    for path in sorted((PROJECT_ROOT / "templates").rglob("*.html")):
        if re.search(r"\|\s*safe\b", _read(path)):
            offenders.append(str(path.relative_to(PROJECT_ROOT)))
    assert offenders == [], f"Unsafe |safe filter found in: {offenders}"


def test_template_autoescape_enabled():
    """Routes construct Jinja2 with autoescape=True."""
    routes = _read(PROJECT_ROOT / "app" / "web" / "routes.py")
    assert "autoescape=True" in routes


def test_admin_uses_compare_digest():
    """Basic Auth verification uses secrets.compare_digest for user AND password."""
    routes = _read(PROJECT_ROOT / "app" / "web" / "routes.py")
    assert routes.count("secrets.compare_digest") >= 2


def test_parameterized_sql():
    """database.py execute() calls: no f-strings, no string concat/format interpolation."""
    source = _read(PROJECT_ROOT / "app" / "core" / "database.py")
    tree = ast.parse(source)
    execute_calls = 0
    violations = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        if not (isinstance(func, ast.Attribute) and func.attr in {"execute", "executemany", "executescript"}):
            continue
        execute_calls += 1
        if not node.args:
            continue
        first = node.args[0]
        if isinstance(first, ast.JoinedStr):  # f-string
            violations.append(f"line {node.lineno}: f-string SQL")
        elif isinstance(first, ast.BinOp):  # string concat / % formatting
            violations.append(f"line {node.lineno}: concatenated SQL")
    assert execute_calls >= 5, "expected multiple execute() calls to audit"
    assert violations == [], f"Unparameterized SQL found: {violations}"
    assert "?" in source  # placeholders are actually used


def test_wal_mode_enabled(client):
    """Connections run PRAGMA journal_mode=WAL (behavioral + source check)."""
    from app.core.database import get_conn

    with get_conn() as conn:
        mode = conn.execute("PRAGMA journal_mode;").fetchone()[0]
    assert str(mode).lower() == "wal"
    assert "PRAGMA journal_mode=WAL;" in _read(PROJECT_ROOT / "app" / "core" / "database.py")


def test_golden_dataset_has_five_questions():
    """RAGAS golden dataset has exactly 5 question/reference pairs (spec section 5)."""
    tree = ast.parse(_read(PROJECT_ROOT / "evals.py"))
    golden = None
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "GOLDEN_TESTSET" for t in node.targets
        ):
            golden = node.value
    assert isinstance(golden, ast.List), "GOLDEN_TESTSET list not found in evals.py"
    assert len(golden.elts) == 5
    for elt in golden.elts:
        keys = {
            k.value
            for k in elt.keys  # type: ignore[union-attr]
            if isinstance(k, ast.Constant) and isinstance(k.value, str)
        }
        assert {"question", "reference"} <= keys


def test_evals_runs_deterministic(tmp_path):
    """python evals.py --unit exits 0 with isolated temp DB/Qdrant (offline)."""
    env = {
        **os.environ,
        "DB_PATH": str(tmp_path / "evals.db"),
        "QDRANT_PATH": str(tmp_path / "qdrant"),
        "PRIMARY_LLM": "test/llama-3.1-8b-instant",
        "FALLBACK_LLMS": "test/fallback-model",
        "ADMIN_USERNAME": "testadmin",
        "ADMIN_PASSWORD": "testpass123",
        "PYTHONUNBUFFERED": "1",
    }
    proc = subprocess.run(
        [sys.executable, "evals.py", "--unit"],
        cwd=str(PROJECT_ROOT),
        env=env,
        capture_output=True,
        text=True,
        timeout=600,
    )
    assert proc.returncode == 0, f"stdout:\n{proc.stdout}\nstderr:\n{proc.stderr}"
    assert "PASSED" in proc.stdout


def test_ingest_module_has_main_guard():
    """Cron entry point works: python -m app.rag.ingest calls run_full_ingestion()."""
    source = _read(PROJECT_ROOT / "app" / "rag" / "ingest.py")
    tree = ast.parse(source)
    for node in tree.body:
        if not isinstance(node, ast.If):
            continue
        test_src = ast.unparse(node.test)
        if "__main__" in test_src and any(
            isinstance(n, ast.Call)
            and isinstance(n.func, ast.Name)
            and n.func.id == "run_full_ingestion"
            for n in ast.walk(node)
        ):
            return
    raise AssertionError("No __main__ guard calling run_full_ingestion() in app/rag/ingest.py")


def test_env_example_no_secrets_and_complete():
    """.env.example documents every config var and contains no real credentials."""
    text = _read(PROJECT_ROOT / ".env.example")
    for var in ("PRIMARY_LLM=", "FALLBACK_LLMS=", "ADMIN_USERNAME=", "ADMIN_PASSWORD=", "DB_PATH=", "QDRANT_PATH="):
        assert var in text, f"{var} missing from .env.example"
    assert not re.search(r"gsk_[A-Za-z0-9]{8,}", text), "Real Groq key leaked in .env.example"
    assert not re.search(r"sk-[A-Za-z0-9]{20,}", text), "Real API key leaked in .env.example"
    assert "ADMIN_PASSWORD=your_admin_password" in text


def test_readme_documents_required_ops():
    """README.md exists and documents run/test/eval/widget/cron operations accurately."""
    readme = PROJECT_ROOT / "README.md"
    assert readme.exists(), "README.md missing"
    text = _read(readme)
    for needle in [
        "uvicorn app.main:app",
        "--workers 1",
        "pytest",
        "python evals.py --unit",
        "python evals.py --ragas",
        "/widget",
        "<iframe",
        "/admin",
        "python -m app.rag.ingest",
        "PRIMARY_LLM",
    ]:
        assert needle in text, f"{needle!r} missing from README.md"
    assert "bbsutsd.edu.pk" in text


def test_cron_and_backup_scripts():
    """Cron schedule + WAL-safe SQLite backup script exist per deployment spec."""
    crontab = _read(PROJECT_ROOT / "scripts" / "crontab.example")
    assert "0 3 * * *" in crontab  # daily 03:00 ingestion
    assert "python -m app.rag.ingest" in crontab
    assert "0 4 * * *" in crontab  # daily 04:00 backup
    assert "backup_db.sh" in crontab

    backup = _read(PROJECT_ROOT / "scripts" / "backup_db.sh")
    assert "rag_system_" in backup
    assert "date +%F" in backup
    assert "backups" in backup
