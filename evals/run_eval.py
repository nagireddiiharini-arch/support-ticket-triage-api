"""Eval: run labelled tickets through triage and score accuracy.

Run from the repo root:  python -m evals.run_eval
With no LLM_API_KEY set this scores the rule-based version.
"""

from app.triage import triage_ticket

LABELLED = [
    ("My login stopped working and my whole team is locked out. Urgent!", "account_access", "high"),
    ("I forgot my password, how do I reset it?", "account_access", "medium"),
    ("I was charged twice on my invoice this month.", "billing", "medium"),
    ("Please refund the payment from last week.", "billing", "medium"),
    ("The app crashes with an error every time I save.", "bug", "medium"),
    ("Export is not working, this is urgent, we cannot work.", "bug", "high"),
    ("Please add dark mode when you can, no rush.", "feature_request", "low"),
    ("It would be nice to have a mobile app someday.", "feature_request", "low"),
    ("Hello, what are your support hours?", "general", "medium"),
    ("OTP codes are not arriving, locked out, asap please.", "account_access", "high"),
    ("Why did the price on my billing page go up?", "billing", "medium"),
    ("Minor typo on the settings page, no rush.", "general", "low"),
]


def main() -> None:
    category_correct = 0
    priority_correct = 0
    for text, expected_category, expected_priority in LABELLED:
        result = triage_ticket(text)
        ok_category = result["category"] == expected_category
        ok_priority = result["priority"] == expected_priority
        category_correct += ok_category
        priority_correct += ok_priority
        mark = "OK " if ok_category and ok_priority else "MISS"
        print(f"{mark} [{result['source']}] {text[:60]}")
        if not (ok_category and ok_priority):
            print(f"     expected {expected_category}/{expected_priority}, got {result['category']}/{result['priority']}")
    total = len(LABELLED)
    print(f"\nCategory accuracy: {category_correct}/{total} = {category_correct / total:.0%}")
    print(f"Priority accuracy: {priority_correct}/{total} = {priority_correct / total:.0%}")


if __name__ == "__main__":
    main()
