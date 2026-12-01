STATUS: DOCS APPROVED, IMPLEMENTATION AUTHORIZED. Stop and ask on anything not marked Resolved.

# Coding Agent Rules

## Reading order

Read, in this exact order: `AGENTS.md`, `README.md`, `PROJECT_SPEC.md`, `ARCHITECTURE.md`, `DEVELOPMENT_PLAN.md`, `TESTING.md`, `SUBMISSION.md`, `DEMO_SCRIPT.md`.

`PROJECT_SPEC.md` owns requirements and acceptance criteria. The rest link to its IDs.

## When to ask

- Ask, with bounded options, for anything not covered by the Resolved Decisions table or the spec. Do not re-ask Resolved items.
- Never invent APIs, fields, providers, provider terms, costs, data, user needs, validation results, load numbers, or financial/impact claims.
- State what is unclear, why it matters, and 2–4 options; stop work on that item only and continue unaffected work.
- If documents conflict, identify the conflict and ask which is correct. Do not choose silently.

## Rules

- Keep the product worker-controlled. Never score credit, match loans, determine eligibility, access banks/payments, promise lender acceptance, claim verified income, or claim fraud detection.
- Never guess missing dates or amounts; never auto-confirm entries or auto-export. Keep source and uncertainty visible. An edit alone does not confirm.
- Use synthetic data only. Synthetic fixtures may use an approved provider; real financial data must never be used. Simulated extraction is mandatory, deterministic, clearly labeled, and works without keys.
- Store worker records on-device only. Do not add server-side persistence unless the user approves it. Never claim deletion where a provider or other copy may retain data.
- Read relevant code/config/tests, preserve user changes, make minimal changes, validate untrusted input, protect secrets and CSV exports, and test failure paths.
- Never claim a test, user validation, accuracy, impact, cost, or performance result without evidence. Never commit secrets.
