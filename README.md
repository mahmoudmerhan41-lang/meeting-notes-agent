# Meeting Notes Agent

Turns a raw meeting transcript into decisions, owned action items with deadlines, risks, and a clean summary ready to share.

Built by **Merhan Mahmoud** — Agentic AI Engineer (Python, LangChain, RAG, n8n, OpenAI API), based in 6th of October, Egypt.

## Features
- Decision / action / risk extraction from speaker-labelled transcripts
- Owner and deadline detection (by Friday, tomorrow, dates)
- Open-question capture so nothing gets lost
- Markdown summary output for Notion, Slack, or email
- Deterministic and offline; an LLM can be layered on top for polish

## Run the demo
```bash
python3 app.py
```

## Run the tests
```bash
python3 -m pytest tests/ -q
# or, without pytest installed:
python3 -c "import tests.test_app"  # import check
```

## Design notes
- **Offline-first:** the demo runs with the Python standard library only, so anyone can clone and run it in seconds. Production swaps (vector DB, LLM, search/CRM APIs) are isolated behind small classes/functions.
- **Explainable:** outputs carry citations, scores, or reasons instead of opaque answers.
- **Human in the loop:** low-confidence or risky cases are flagged for a person rather than silently automated.

## Tech
Python 3.10+ · standard library · pytest-compatible tests
