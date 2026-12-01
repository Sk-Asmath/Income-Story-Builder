# Antigravity: Start Here

Use this handoff for Income Story Builder. Implementation is authorized, but unresolved items still require the user. Work on unaffected items may continue while a dependent item waits.

## Required reading order

Read, in this exact order: `AGENTS.md`, `README.md`, `PROJECT_SPEC.md`, `ARCHITECTURE.md`, `DEVELOPMENT_PLAN.md`, `TESTING.md`, `SUBMISSION.md`, `DEMO_SCRIPT.md`.

## Copyable startup instruction

> Build Income Story Builder as a worker-controlled, offline-capable organizer for irregular income records. Follow the reading order above. `PROJECT_SPEC.md` is the single source of truth for requirements, acceptance criteria, resolved decisions, contracts, and Ask User decisions.
>
> Implement only the documented boundary: Hindi/English mobile-first PWA; voice, receipt image, and CSV inputs; deterministic simulated extraction that always displays “simulated”; source-linked drafts; worker review and correction; deterministic totals, duplicate detection, and summary; on-device offline queue; audit log; optional worker-selected CSV/printable export. Use synthetic data only. No login, bank/payment access, credit or loan decisions, lender acceptance claims, verified-income claims, or fraud-detection claims.
>
> Never guess or select a default for anything unclear, missing, or conflicting. Do not re-ask items marked Resolved. For an Ask User item, say what is unclear, why it matters, and give 2–4 options; stop dependent work only and continue unaffected work. If documents conflict, ask which is correct. In particular, do not choose a real extraction provider, confirm the proposed stack, select a browser storage mechanism, decide audit-log deletion behavior, add speech prompts, or store data server-side without user direction.
>
> Keep data local. The PWA keeps queued entries and audio on device while offline and retries sync using client-generated IDs/idempotent upsert. If reliable sync or provider integration requires server-side persistent worker data, stop that item and ask. Never claim deletion from a provider or external copy unless it is known to be deleted.
>
> The mandatory simulated mode must work with no keys and be labeled in the UI. Use the exact contracts and synthetic expected results in `PROJECT_SPEC.md` and `TESTING.md`. Totals, statistics, and duplicate detection are deterministic code; an LLM may only extract fields or phrase explanations from already-computed values. AI-suggested categories remain suggestions until worker confirmation.
>
> Produce the final deliverables in `DEVELOPMENT_PLAN.md`, including a runnable app, README run steps, synthetic seed data, and `DEMO_SCRIPT.md`. Add run/test commands only after the frontend/runtime stack is confirmed. Do not claim any test or user validation passed unless actually run and evidenced.

## Resolved decisions

See the Resolved Decisions table in `PROJECT_SPEC.md`. No additional decisions should be inferred from a blank or absent field.

## Ask User items

See the complete Ask User register in `PROJECT_SPEC.md`. Unanswered details remain there and must not be filled in by guess. The project can proceed on the mandatory simulated/local path while unrelated choices remain open.
