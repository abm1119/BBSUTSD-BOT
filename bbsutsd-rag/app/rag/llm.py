from litellm import completion
from app.core.config import PRIMARY_LLM, FALLBACK_LLMS

SYSTEM_PROMPT = """You are the official student assistant for BBSUTSD (The Benazir Bhutto Shaheed University of Technology & Skill Development, Khairpur Mirs).
STRICT RULES:
1. Answer ONLY using the Context provided below.
2. If the exact fact is missing from Context, state clearly that it is not available in current documents and advise checking https://bbsutsd.edu.pk.
3. Never fabricate fees, merit percentages, dates, or phone numbers.
4. Be concise, accurate, and include source URLs from the Context."""


async def generate_answer(query: str, contexts: list[dict], style: str = "concise") -> tuple[str, str]:
    ctx_str = "\n\n".join(f"[Source: {c.get('source', 'BBSUTSD Docs')}]\n{c['text']}" for c in contexts)
    style_rule = "Format as clean bullet points." if style == "bullets" else "Keep it concise in 2-4 clear sentences."
    messages = [
        {"role": "system", "content": f"{SYSTEM_PROMPT}\nStyle: {style_rule}"},
        {"role": "user", "content": f"Context:\n{ctx_str}\n\nStudent Query: {query}"},
    ]
    for model_name in [PRIMARY_LLM] + FALLBACK_LLMS:
        try:
            resp = await completion(model=model_name, messages=messages, temperature=0.1, max_tokens=350, timeout=15)
            return resp.choices[0].message.content.strip(), model_name
        except Exception as exc:
            print(f"[LLM Fallback] {model_name} failed: {exc}")
    raise RuntimeError("All configured LLM providers failed.")
