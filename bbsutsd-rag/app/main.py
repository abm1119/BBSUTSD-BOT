from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.core.database import init_db
from app.web.routes import router


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield


app = FastAPI(title="BBSUTSD Lightweight Self-Evolving RAG", lifespan=lifespan)
app.include_router(router)
