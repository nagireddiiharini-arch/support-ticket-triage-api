from app.triage import triage_ticket


def test_locked_out_team_is_high_priority_account_access():
    result = triage_ticket("My login stopped working and my whole team is locked out. Urgent!")
    assert result["category"] == "account_access"
    assert result["priority"] == "high"


def test_billing_question():
    result = triage_ticket("I was charged twice on my invoice this month.")
    assert result["category"] == "billing"
    assert result["priority"] == "medium"


def test_feature_request_low_priority():
    result = triage_ticket("Please add dark mode when you can, no rush.")
    assert result["category"] == "feature_request"
    assert result["priority"] == "low"


def test_unknown_ticket_is_general():
    result = triage_ticket("Hello, I have a question about your company.")
    assert result["category"] == "general"
    assert result["suggested_reply"]


def test_summary_is_trimmed():
    result = triage_ticket("word " * 60)
    assert len(result["summary"]) <= 120
