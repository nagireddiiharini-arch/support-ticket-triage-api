"""Optional LLM triage.

If LLM_API_KEY is set, ask an OpenAI-compatible chat model to triage
the ticket and return strict JSON. Any failure returns None so the
caller can fall back to the rule-based version. The API key is read
from the environment, never written in code.
"""

import json
import os

import httpx

VALID_CATEGORIES = {"account_access", "billing", "bug", "feature_request", "general"}
VALID_PRIORITIES = {"high", "medium", "low"}

PROMPT = """You triage customer support tickets.
Reply with ONLY a JSON object, no other text, with exactly these keys:
"category": one of account_access, billing, bug, feature_request, general
"priority": one of high, medium, low
"summary": one short sentence summarising the ticket
"suggested_reply": a polite draft reply the support agent can send

Ticket:
{text}
"""


def llm_triage(text: str) -> dict | None:
    api_key = os.environ.get("LLM_API_KEY")
    if not api_key:
        return None
    base_url = os.environ.get("LLM_BASE_URL", "https://api.openai.com/v1")
    model = os.environ.get("LLM_MODEL", "gpt-4o-mini")
    try:
        response = httpx.post(
            f"{base_url}/chat/completions",
            headers={"Authorization": f"Bearer {api_key}"},
            json={
                "model": model,
                "messages": [{"role": "user", "content": PROMPT.format(text=text)}],
                "temperature": 0,
            },
            timeout=20,
        )
        response.raise_for_status()
        content = response.json()["choices"][0]["message"]["content"]
        result = json.loads(content)
    except Exception:
        return None
    if result.get("category") not in VALID_CATEGORIES:
        return None
    if result.get("priority") not in VALID_PRIORITIES:
        return None
    if not result.get("summary") or not result.get("suggested_reply"):
        return None
    return {
        "category": result["category"],
        "priority": result["priority"],
        "summary": str(result["summary"])[:200],
        "suggested_reply": str(result["suggested_reply"]),
    }
