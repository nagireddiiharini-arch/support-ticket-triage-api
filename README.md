# Support Ticket Triage API

## The problem
Operations teams drown in support tickets. Every ticket needs a category,
a priority and a summary before a human can act on it. That first read
is slow, manual and inconsistent.

## What I am building
A Python API that takes a support ticket and returns structured JSON:
category, priority, summary and a suggested reply, using an LLM.

## Status
Version 1 working: rule-based triage behind a FastAPI endpoint, with
tests. Next step is replacing the rules with an LLM call that returns
the same structured output, then deploying to a public URL.

## Tech
Python, FastAPI, LLM structured output, PyTest

## Run it locally
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Then open http://127.0.0.1:8000/docs and try POST /triage with:
```
{"text": "My login stopped working and my whole team is locked out. Urgent!"}
```

## Run the tests
```
python -m pytest
```
