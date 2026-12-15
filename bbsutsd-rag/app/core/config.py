import os
from dotenv import load_dotenv

load_dotenv()

PRIMARY_LLM = os.getenv("PRIMARY_LLM", "groq/llama-3.1-8b-instant")
FALLBACK_LLMS = [m.strip() for m in os.getenv("FALLBACK_LLMS", "").split(",") if m.strip()]

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "bbsutsd-admin-2026")

DB_PATH = os.getenv("DB_PATH", "./data/rag_system.db")
QDRANT_PATH = os.getenv("QDRANT_PATH", "./data/qdrant_db")

FAQ_EXACT_THRESHOLD = 0.88
DIRECT_DOC_THRESHOLD = 0.82
MIN_RELEVANCE_THRESHOLD = 0.45

BBSUTSD_CONTACT_BLOCK = (
    "**Official BBSUTSD Contact Details:**\n"
    "- **Campus:** Khairpur Mirs, 66020, Sindh, Pakistan\n"
    "- **Hours:** Mon - Fri, 08:30 AM - 03:30 PM\n"
    "- **General Phone:** +92-243-9280168 | **Email:** info@bbsutsd.edu.pk\n"
    "- **Admissions:** admissions@bbsutsd.edu.pk | **Portal:** https://admissions.bbsutsd.edu.pk\n"
    "- **Website:** https://bbsutsd.edu.pk"
)

BBSUTSD_FALLBACK = (
    "I could not find a verified answer in the university sources I have indexed. "
    "I have sent your question to the university team for review. Please try asking in a different way, "
    "or check the official website: https://bbsutsd.edu.pk"
)

ALLOWED_URLS_DOMAINS = ("bbsutsd.edu.pk", "admissions.bbsutsd.edu.pk")
