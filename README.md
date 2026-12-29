# Support Ticket Triage API

## The problem
Operations teams drown in support tickets. Every ticket needs a category,
a priority and a summary before a human can act on it. That first read
is slow, manual and inconsistent.

## What I am building
A Python API that takes a support ticket and returns structured JSON:
category, priority, summary and a suggested reply, using an LLM.

## Status
Version 2 working: LLM triage with strict JSON output and validation,
with a rule-based fallback when no API key is set or the LLM call fails.
The response includes a `source` field (`llm` or `rules`) so it is
always clear which path answered. Deploy-ready via render.yaml.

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

## Enable the LLM path
Set an API key in your environment (never commit it):
```
export LLM_API_KEY=your-key-here
export LLM_MODEL=gpt-4o-mini
```
Any OpenAI-compatible endpoint works via LLM_BASE_URL. Without a key,
the rule-based fallback answers instead.

## Run the tests
```
python -m pytest
```

## Run the eval
```
python -m evals.run_eval
```
12 labelled synthetic tickets. Current rule-based score: category
12/12, priority 12/12. Small synthetic set, so treat it as a smoke
test, not a production accuracy claim. The next eval step is messier,
realistic tickets where keyword rules fail and the LLM has to earn it.
