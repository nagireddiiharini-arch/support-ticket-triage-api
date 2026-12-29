"""Rule-based ticket triage.

Version 1 uses simple keyword rules so the whole flow works with no
API key and no cost. The LLM version will replace `classify` later
while keeping the same input and output shape.
"""

CATEGORY_KEYWORDS = {
    "account_access": ["login", "log in", "password", "locked out", "sign in", "otp"],
    "billing": ["invoice", "payment", "charged", "refund", "billing", "price"],
    "bug": ["error", "crash", "broken", "not working", "bug", "fails"],
    "feature_request": ["feature", "please add", "would be nice", "request"],
}

HIGH_PRIORITY_WORDS = ["urgent", "locked out", "whole team", "down", "cannot work", "asap"]
LOW_PRIORITY_WORDS = ["when you can", "no rush", "someday", "minor"]

SUGGESTED_REPLIES = {
    "account_access": "Sorry you are locked out. We are checking your account access now and will update you shortly.",
    "billing": "Thanks for flagging this. We are reviewing the charge and will confirm what we find.",
    "bug": "Thanks for reporting this. We can reproduce the issue and are working on a fix.",
    "feature_request": "Thanks for the suggestion. We have logged it for the product team to review.",
    "general": "Thanks for reaching out. We have your message and will get back to you soon.",
}


def classify(text: str) -> str:
    lowered = text.lower()
    for category, keywords in CATEGORY_KEYWORDS.items():
        if any(word in lowered for word in keywords):
            return category
    return "general"


def priority(text: str) -> str:
    lowered = text.lower()
    if any(word in lowered for word in HIGH_PRIORITY_WORDS):
        return "high"
    if any(word in lowered for word in LOW_PRIORITY_WORDS):
        return "low"
    return "medium"


def summarise(text: str, limit: int = 120) -> str:
    cleaned = " ".join(text.split())
    if len(cleaned) <= limit:
        return cleaned
    return cleaned[: limit - 3].rstrip() + "..."


def rule_based_triage(text: str) -> dict:
    category = classify(text)
    return {
        "category": category,
        "priority": priority(text),
        "summary": summarise(text),
        "suggested_reply": SUGGESTED_REPLIES[category],
        "source": "rules",
    }


def triage_ticket(text: str) -> dict:
    """Try the LLM first; fall back to rules if it is unavailable."""
    from app.llm import llm_triage

    result = llm_triage(text)
    if result is not None:
        result["source"] = "llm"
        return result
    return rule_based_triage(text)
