import glob
import json
import os
from pathlib import Path

import fitz
import httpx
from bs4 import BeautifulSoup
from app.rag.store import get_store

store = get_store()

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_QA_PATH = PROJECT_ROOT / "data" / "default_qa.json"
PDF_DIR = PROJECT_ROOT / "data" / "pdfs"

SEED_URLS = [
    "https://bbsutsd.edu.pk/",
    "https://bbsutsd.edu.pk/admissions-announcements/",
    "https://bbsutsd.edu.pk/noticeboard/",
    "https://bbsutsd.edu.pk/history/",
    "https://bbsutsd.edu.pk/vice-chancellor-message/",
    "https://bbsutsd.edu.pk/undergraduate-program/cet/",
    "https://bbsutsd.edu.pk/undergraduate-program/elet/",
    "https://bbsutsd.edu.pk/undergraduate-program/met/",
    "https://bbsutsd.edu.pk/undergraduate-program/eset/",
    "https://bbsutsd.edu.pk/undergraduate-program/cs/",
    "https://bbsutsd.edu.pk/undergraduate-program/ai/",
    "https://bbsutsd.edu.pk/undergraduate-program/robotics-ai/",
    "https://bbsutsd.edu.pk/undergraduate-program/english/",
    "https://bbsutsd.edu.pk/undergraduate-program/physics/",
]


def chunk_text(text: str, size: int = 380, overlap: int = 50) -> list[str]:
    words = text.split()
    return [
        " ".join(words[i : i + size])
        for i in range(0, len(words), size - overlap)
        if len(words[i : i + size]) > 20
    ]


def _faq_count() -> int:
    if not store.qdrant.collection_exists("bbsutsd_faq"):
        return 0
    return store.qdrant.count(collection_name="bbsutsd_faq").count


def run_full_ingestion() -> dict:
    faq_count = 0
    if _faq_count() == 0 and DEFAULT_QA_PATH.exists():
        with open(DEFAULT_QA_PATH, "r", encoding="utf-8") as f:
            for item in json.load(f):
                store.add_faq(item["question"], item["answer"], item.get("department", "general"))
                faq_count += 1

    docs, metas = [], []
    headers = {"User-Agent": "BBSUTSD-Official-RAG-Indexer/1.0"}
    with httpx.Client(timeout=20.0, follow_redirects=True, headers=headers) as http:
        for url in SEED_URLS:
            try:
                r = http.get(url)
                if r.status_code != 200:
                    continue
                soup = BeautifulSoup(r.text, "html.parser")
                for tag in soup(["script", "style", "nav", "footer", "noscript"]):
                    tag.decompose()
                text = " ".join(soup.get_text(" ").split())
                dept = url.rstrip("/").split("/")[-1] or "home"
                for ch in chunk_text(text):
                    docs.append(ch)
                    metas.append({"source": url, "department": dept, "type": "webpage"})
            except Exception as e:
                print(f"[Ingest] Skipped {url}: {e}")

    PDF_DIR.mkdir(parents=True, exist_ok=True)
    for pdf_path in glob.glob(str(PDF_DIR / "*.pdf")):
        try:
            pdf = fitz.open(pdf_path)
            text = " ".join(page.get_text() for page in pdf)
            for ch in chunk_text(text):
                docs.append(ch)
                metas.append({"source": os.path.basename(pdf_path), "department": "pdf", "type": "pdf"})
        except Exception as e:
            print(f"[Ingest] PDF error {pdf_path}: {e}")

    store.replace_docs(docs, metas)
    return {"faqs_seeded": faq_count, "doc_chunks_indexed": len(docs)}


if __name__ == "__main__":
    print(run_full_ingestion())
