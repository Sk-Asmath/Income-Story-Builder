STATUS: DOCS APPROVED, IMPLEMENTATION AUTHORIZED. Stop and ask on anything not marked Resolved.

# Income Story Builder

An offline-capable, worker-controlled organizer for irregular income records. It drafts structured entries from voice, receipt images, and CSV files, links each entry to its source, makes uncertainty visible, and creates a worker-reviewed monthly summary. The worker controls corrections, deletion, privacy, and sharing.

**Product boundary:** This is an organizer, not a lender or credit decision system. It does not score credit, match loans, determine eligibility, connect to banks or payments, promise lender acceptance, claim verified income, or detect fraud. AI never confirms entries or exports automatically.

## Documents

| File | Purpose |
|---|---|
| `AGENTS.md` | Short rules for coding agents, including when to ask |
| `ANTIGRAVITY_START_HERE.md` | Required reading order and agent handoff |
| `PROJECT_SPEC.md` | Single source of truth: resolved decisions, Ask User items, contracts, requirements, acceptance IDs, fixtures, pillar map |
| `ARCHITECTURE.md` | Boundaries, components, data flow, offline sync, storage constraints |
| `DEVELOPMENT_PLAN.md` | Work packages, order, ownership, final implementation deliverables |
| `TESTING.md` | Planned checks and synthetic fixtures; no outcomes are claimed |
| `SUBMISSION.md` | Event rubric, deck outline, draft Agent Card, repository checklist |
| `DEMO_SCRIPT.md` | Three-minute demo with one full journey and one failure path |

## Status and Ask User items

Implementation is authorized by the user, but authorization does not resolve Ask User items. The agent must ask about an item not marked **Resolved**, stop only dependent work, and continue unaffected work. See the full Ask User register in `PROJECT_SPEC.md` for all remaining items.

## Intended final implementation deliverables

- Runnable mobile-first PWA and backend with documented run steps that work without API keys.
- Synthetic seed/demo data and mandatory clearly labeled deterministic simulated extraction mode.
- `README.md` with run and test commands once the stack is confirmed.
- `DEMO_SCRIPT.md` following the brief's three-minute sequence.
- Submission materials listed in `SUBMISSION.md`, using official templates once supplied.

This folder currently contains documentation only; it makes no claim that implementation, user validation, or tests have occurred.
