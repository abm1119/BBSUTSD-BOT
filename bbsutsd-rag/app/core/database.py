import os
import random
import sqlite3
from datetime import datetime, timezone
from app.core.config import DB_PATH

ARMS = ["top3_concise", "top5_bullets", "aggressive_no_llm"]


def get_conn() -> sqlite3.Connection:
    os.makedirs(os.path.dirname(DB_PATH) or ".", exist_ok=True)
    conn = sqlite3.connect(DB_PATH, timeout=10.0, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA synchronous=NORMAL;")
    return conn


def init_db():
    with get_conn() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS query_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query TEXT NOT NULL,
            intent TEXT NOT NULL,
            route_used TEXT NOT NULL,
            arm_used TEXT NOT NULL,
            model_used TEXT NOT NULL,
            answer TEXT NOT NULL,
            top_score REAL NOT NULL,
            latency_ms REAL NOT NULL,
            feedback INTEGER DEFAULT 0,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS rl_bandit (
            intent TEXT NOT NULL,
            arm TEXT NOT NULL,
            alpha REAL DEFAULT 2.0,
            beta REAL DEFAULT 2.0,
            PRIMARY KEY (intent, arm)
        );

        CREATE TABLE IF NOT EXISTS hitl_queue (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query TEXT NOT NULL,
            bot_answer TEXT NOT NULL,
            reason TEXT NOT NULL,
            status TEXT DEFAULT 'pending',
            approved_answer TEXT,
            department TEXT DEFAULT 'general',
            created_at TEXT NOT NULL
        );
        """)


def select_rl_arm(intent: str) -> str:
    """Thompson Sampling Bandit: optimizes retrieval depth & LLM vs No-LLM routing."""
    with get_conn() as conn:
        best_arm, best_sample = ARMS[0], -1.0
        for arm in ARMS:
            row = conn.execute(
                "SELECT alpha, beta FROM rl_bandit WHERE intent=? AND arm=?", (intent, arm)
            ).fetchone()
            alpha, beta = (row["alpha"], row["beta"]) if row else (2.0, 2.0)
            sample = random.betavariate(alpha, beta)
            if sample > best_sample:
                best_sample, best_arm = sample, arm
        return best_arm


def update_rl_reward(intent: str, arm: str, reward: int, conn=None):
    def _apply(c):
        c.execute("INSERT OR IGNORE INTO rl_bandit (intent, arm) VALUES (?, ?)", (intent, arm))
        if reward > 0:
            c.execute("UPDATE rl_bandit SET alpha = alpha + 1.0 WHERE intent=? AND arm=?", (intent, arm))
        else:
            c.execute("UPDATE rl_bandit SET beta = beta + 1.0 WHERE intent=? AND arm=?", (intent, arm))

    if conn is not None:
        _apply(conn)
    else:
        with get_conn() as owned:
            _apply(owned)


def log_interaction(query: str, res: dict) -> int:
    now = datetime.now(timezone.utc).isoformat()
    with get_conn() as conn:
        cur = conn.execute(
            """INSERT INTO query_logs
               (query, intent, route_used, arm_used, model_used, answer, top_score, latency_ms, created_at)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                query,
                res.get("intent", "general"),
                res["route"],
                res.get("arm", "none"),
                res["model"],
                res["answer"],
                res["score"],
                res["latency_ms"],
                now,
            ),
        )
        log_id = cur.lastrowid

        if res["route"] == "fallback_gap":
            conn.execute(
                """INSERT INTO hitl_queue (query, bot_answer, reason, department, created_at)
                   VALUES (?, ?, 'knowledge_gap', ?, ?)""",
                (query, res["answer"], res.get("intent", "general"), now),
            )
        return log_id


def record_feedback(log_id: int, rating: int):
    now = datetime.now(timezone.utc).isoformat()
    with get_conn() as conn:
        row = conn.execute("SELECT query, intent, arm_used, answer FROM query_logs WHERE id=?", (log_id,)).fetchone()
        if not row:
            return
        conn.execute("UPDATE query_logs SET feedback=? WHERE id=?", (rating, log_id))
        if row["arm_used"] not in ("none", ""):
            update_rl_reward(row["intent"], row["arm_used"], rating, conn=conn)
        if rating < 0:
            conn.execute(
                """INSERT INTO hitl_queue (query, bot_answer, reason, department, created_at)
                   VALUES (?, ?, 'negative_feedback', ?, ?)""",
                (row["query"], row["answer"], row["intent"], now),
            )
