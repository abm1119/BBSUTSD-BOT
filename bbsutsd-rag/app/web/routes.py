import secrets
from fastapi import APIRouter, Depends, Form, HTTPException, Request, status
from fastapi.responses import HTMLResponse
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi.templating import Jinja2Templates
from jinja2 import Environment, FileSystemLoader
from pydantic import BaseModel, Field
from app.core.config import ADMIN_PASSWORD, ADMIN_USERNAME
from app.core.database import get_conn, log_interaction, record_feedback
from app.rag.ingest import run_full_ingestion
from app.rag.pipeline import handle_query
from app.rag.store import get_store

store = get_store()

router = APIRouter()

# Custom Jinja2Templates with disabled cache to avoid unhashable request object in test context
class NoCacheJinja2Templates(Jinja2Templates):
    def __init__(self, directory: str):
        env = Environment(
            loader=FileSystemLoader(directory),
            autoescape=True,
            cache_size=0,  # Disable template caching
        )
        super().__init__(env=env)

templates = NoCacheJinja2Templates(directory="templates")
security = HTTPBasic(auto_error=False)


def verify_admin(creds: HTTPBasicCredentials | None = Depends(security)):
    if creds is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid admin credentials",
            headers={"WWW-Authenticate": 'Basic realm="BBSUTSD Admin"'},
        )
    ok_user = secrets.compare_digest(creds.username, ADMIN_USERNAME)
    ok_pass = secrets.compare_digest(creds.password, ADMIN_PASSWORD)
    if not (ok_user and ok_pass):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid admin credentials",
            headers={"WWW-Authenticate": 'Basic realm="BBSUTSD Admin"'},
        )
    return creds.username


@router.get("/", response_class=HTMLResponse)
def chat_page(request: Request):
    return templates.TemplateResponse(request, "index.html", {"request": request})


@router.get("/widget", response_class=HTMLResponse)
def widget_page(request: Request):
    return templates.TemplateResponse(request, "widget.html", {"request": request})


@router.post("/ui/chat", response_class=HTMLResponse)
async def ui_chat(request: Request, query: str = Form(...)):
    res = await handle_query(query)
    log_id = log_interaction(query, res)
    return templates.TemplateResponse(
        request, "partials/chat_turn.html", {"request": request, "query": query, "res": res, "log_id": log_id}
    )


@router.post("/ui/feedback/{log_id}", response_class=HTMLResponse)
def ui_feedback(request: Request, log_id: int, rating: int = Form(...)):
    record_feedback(log_id, rating)
    return templates.TemplateResponse(request, "partials/feedback_ack.html", {"request": request, "rating": rating})


@router.get("/admin", response_class=HTMLResponse)
def admin_dashboard(request: Request, _: str = Depends(verify_admin)):
    with get_conn() as conn:
        total = conn.execute("SELECT COUNT(*) FROM query_logs").fetchone()[0]
        no_llm = conn.execute("SELECT COUNT(*) FROM query_logs WHERE model_used='none'").fetchone()[0]
        bandits = conn.execute("SELECT intent, arm, alpha, beta FROM rl_bandit ORDER BY intent, arm").fetchall()
        hitl_items = conn.execute(
            "SELECT id, query, bot_answer, reason, department FROM hitl_queue WHERE status='pending' ORDER BY id DESC"
        ).fetchall()
    return templates.TemplateResponse(
        request, "admin.html",
        {
            "request": request,
            "total": total,
            "zero_llm_pct": round((no_llm / total * 100), 1) if total else 0.0,
            "bandits": bandits,
            "hitl_items": hitl_items,
        },
    )


@router.post("/admin/hitl/{item_id}/approve", response_class=HTMLResponse)
def approve_hitl(item_id: int, answer: str = Form(...), department: str = Form("general"), _: str = Depends(verify_admin)):
    with get_conn() as conn:
        row = conn.execute("SELECT query FROM hitl_queue WHERE id=?", (item_id,)).fetchone()
        if not row:
            return HTMLResponse("<div class='text-red-600'>Item not found.</div>")
        store.add_faq(row["query"], answer.strip(), department)
        conn.execute(
            "UPDATE hitl_queue SET status='approved', approved_answer=?, department=? WHERE id=?",
            (answer.strip(), department, item_id),
        )
    return HTMLResponse("<div class='p-3 bg-emerald-50 border border-emerald-300 rounded text-emerald-800 text-sm'>Approved & evolved into Tier-1 FAQ!</div>")


@router.post("/admin/hitl/{item_id}/reject", response_class=HTMLResponse)
def reject_hitl(item_id: int, _: str = Depends(verify_admin)):
    with get_conn() as conn:
        conn.execute("UPDATE hitl_queue SET status='rejected' WHERE id=?", (item_id,))
    return HTMLResponse("<div class='p-2 text-xs text-slate-400'>Dismissed.</div>")


@router.post("/admin/ingest", response_class=HTMLResponse)
def trigger_ingest(_: str = Depends(verify_admin)):
    stats = run_full_ingestion()
    return HTMLResponse(f"<span class='text-emerald-700 font-medium'>Indexed {stats['doc_chunks_indexed']} chunks!</span>")


class ChatJSON(BaseModel):
    query: str = Field(..., min_length=2, max_length=500)


@router.post("/api/chat")
async def api_chat(payload: ChatJSON):
    res = await handle_query(payload.query)
    log_id = log_interaction(payload.query, res)
    return {"log_id": log_id, **res}


@router.get("/health")
def health():
    return {"status": "ok", "service": "bbsutsd-rag"}
