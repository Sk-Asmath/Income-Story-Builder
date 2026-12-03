# Income Story Builder

A localhost-runnable, mobile-first PWA and FastAPI backend for a worker-controlled organizer of irregular income. Runs in **no-key deterministic simulated mode** by default.

## Stack (D-05)

- **Frontend:** Next.js, TypeScript, Tailwind CSS, PWA support (`frontend/`)
- **Backend:** FastAPI, Python, Supabase (`backend/`)
- **AI & Extraction:** Simulated extraction first; OCR and Whisper later

## Project Layout

- `backend/` — FastAPI app, shared contract schemas, deterministic totals/duplicates/export logic
- `frontend/` — Next.js + TypeScript + Tailwind CSS PWA (to be scaffolded)
- `data/` — Synthetic-only fixtures (`synthetic_entries.csv`, `synthetic_fixtures.json`)
- `tests/` — Deterministic unit and contract tests (`pytest`)
- `.env.example` — Blank documented environment variables (no secrets)

## Run & Test Commands (No Keys Required)

### Backend Tests (WP-1 Baseline)
```powershell
python -m pytest tests/
```

### Backend Server (FastAPI)
```powershell
uvicorn backend.app.main:app --reload --port 8000
```
