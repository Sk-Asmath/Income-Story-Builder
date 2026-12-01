# Architecture: Income Story Builder

`PROJECT_SPEC.md` owns requirements, resolved decisions, contracts, and acceptance IDs. This file describes component boundaries and flows; it does not invent endpoints, provider terms, storage libraries, or deployment details. Stack confirmation (D-05), browser storage mechanism (D-06), provider (D-04), and server persistence approval (D-08) remain Ask User.

## System boundary

```mermaid
flowchart LR
  W[Worker on basic phone] --> PWA[Mobile-first PWA<br/>Hindi/English + assisted mode]
  PWA --> LOCAL[On-device records, queue, audit, source files]
  LOCAL -->|online retry, client IDs| API[Backend processing boundary<br/>no server database]
  API -->|draft fields only| PWA
  PWA --> REVIEW[Worker review/state machine]
  REVIEW --> TOTALS[Deterministic totals + duplicate detection]
  TOTALS --> CHOICE{Keep private or export?}
  CHOICE -->|private| W
  CHOICE -->|explicit selection + consent| EXPORT[Sanitized CSV + printable summary]
  EXPORT --> W
  MOCK[Deterministic simulated extraction<br/>no keys; visibly labeled] -.default/fallback.-> API
  PROVIDER[Named real provider, if approved] -.Ask User; synthetic data only.-> API
```

The worker device is the persistence boundary. Backend processing is transient and has no database under the resolved scope. A real provider is not chosen; no provider is called until user approval. If a design requires server-side persistent worker data or idempotency records, stop at D-08 and ask. Client-generated IDs plus client-side idempotent upsert are the required retry mechanism; do not silently add a server database.

## Trust and data boundaries

| Boundary | Data / rule |
|---|---|
| Worker device | Synthetic demo records, source files/audio, entry state, queue, audit log. Persistent on-device storage is required; exact browser mechanism is D-06. |
| PWA to backend | Send only input needed for transient extraction/sync. No server database. Synthetic content only. No raw data in logs. |
| Extraction provider | Simulated mode is default and must work with no keys. Any real provider is D-04; only synthetic data may be sent after approval. Never invent provider terms/costs. |
| Worker review | Drafts are untrusted suggestions with source references; worker confirmation is authoritative for entry status. |
| Export | Only worker-selected eligible records after explicit consent. CSV formula-injection sanitization required. |
| Audit log | Local, visible, contains actions/timestamp/entry IDs/field names only; no raw source. Delete-all interaction with log is D-07. |

## Logical module contracts

These responsibilities are independent of framework. Shared data/state contract is in `PROJECT_SPEC.md`.

### Mobile PWA: language, consent, and assisted experience

- **Purpose:** Hindi/English selector; phone-usable screens; per-input and export consent; Hindi step-by-step assisted mode; private/export branch.
- **Dependencies:** Entry/review/summary contracts; language copy reviewed by a fluent teammate.
- **Failures:** Mic unavailable, unsupported media, unavailable network, and unreadable extraction must show truthful state; fallback beyond retry/queue/simulated mode is D-10. Whether spoken TTS prompts are included is D-06.
- **Security:** No login; no broad device permissions; no unselected export.
- **Acceptance references:** AC-01–AC-06, AC-11, AC-13.

### Local record store and offline queue

- **Purpose:** Persist entries, selected source material, sync queue, and local audit; queue voice audio and files offline.
- **Dependencies:** Browser persistence choice D-06; client-generated IDs; compression policy.
- **Inputs/outputs:** Local entry/source; queued operation with stable ID; sync acknowledgment updates same local record.
- **Failures:** Network interruption retains queue; retry reuses same IDs; apply result with idempotent upsert; never delete queue item before acknowledged response.
- **Security:** Worker data remains on device; no server database. Delete controls clear local data; audit behavior per D-07.
- **Acceptance references:** AC-05, AC-06, AC-12.

### Input adapters and extraction boundary

- **Purpose:** Voice, receipt, and CSV input; validate source; create candidate entry fields with source reference, confidence label, and missing fields.
- **Dependencies:** Mandatory deterministic simulated mode; provider only after D-04. FastAPI/PWA stack confirmation D-05.
- **Failures:** Malformed CSV row, debit skip, ambiguous transfer, unreadable image/date, mic failure, provider unavailable, and offline queue are explicit outcomes. No invented dates or amounts.
- **Security:** Treat uploads, OCR, CSV cells, and transcription as untrusted content and possible prompt injection. No secrets in logs. Synthetic data only.
- **Acceptance references:** AC-04, AC-07, AC-14, AC-15.

### Review state, deterministic totals, and duplicate logic

- **Purpose:** Apply `PROJECT_SPEC.md` state transitions, keep category suggestions editable, flag duplicate candidates, calculate totals/counts/breakdowns in code.
- **Dependencies:** Entry schema, confirmation, source IDs, month/INR rules.
- **Failures:** Missing date/amount remains pending; edits downgrade confirmation; duplicate action never silently confirms; no LLM arithmetic.
- **Security/integrity:** Only confirmed, complete, synced, nonduplicate entries contribute to Recorded total.
- **Acceptance references:** AC-08–AC-10, AC-16.

### Summary explanation and audit view

- **Purpose:** Render summary contract and plain-language explanation from computed values; show local action log and sync status.
- **Dependencies:** Deterministic summary object; selected language; audit-event schema.
- **Failures:** If explanation generation fails, show computed summary without claiming explanation succeeded. Never change totals while phrasing.
- **Security:** Audit stores action metadata only; no source content or full field values.
- **Acceptance references:** AC-10, AC-12.

### Export and deletion

- **Purpose:** Worker selection, explicit export consent, sanitized CSV and printable summary; per-entry/source/delete-all controls.
- **Dependencies:** Eligibility and format contract; D-07 audit deletion rule.
- **Failures:** Cancelled consent means private outcome; failed export is not reported as complete. Do not claim provider-side deletion.
- **Security:** No selection by default; export only selected eligible entries; formula-injection sanitization.
- **Acceptance references:** AC-01, AC-11, AC-12, AC-17.

## Offline sync and integrity flow

```mermaid
sequenceDiagram
  actor Worker
  participant PWA as PWA
  participant Local as On-device store/queue
  participant API as Transient backend
  Worker->>PWA: Add voice/receipt/CSV while offline
  PWA->>Local: Save source + client-generated ID + queued status
  PWA-->>Worker: Show pending; retain data
  Note over PWA,API: Network returns
  PWA->>API: Retry same ID and payload
  API-->>PWA: Extraction draft/acknowledgment
  PWA->>Local: Idempotent upsert by same client ID; mark synced
  PWA-->>Worker: Show synced; no duplicate local entry
```

The protocol must not discard the local queue before acknowledgment. If reliable retry cannot be achieved without server-side persistent data, ask under D-08; do not quietly change storage scope. Voice captured offline remains queued audio until online transcription; no SMS fallback.

## Security, privacy, and operational boundaries

- Inputs and extracted content are untrusted. Defend against malformed/oversized input and prompt injection in CSV, receipt text, and transcripts; model output is data, never agent instructions.
- Keep worker data local. Do not log source content, transcript, image, amount values, secrets, or provider payloads.
- No authentication, accounts, server database, bank/payment API, financial advice, or external lender connection.
- Do not infer provider availability, free-tier limits, cost, model quality, performance, or legal compliance.
- Weak network is a normal state; show queued/sync status and preserve local data.
- Run-time deployment is localhost for the hackathon prototype; exact commands depend on D-05. Do not claim production readiness.

## Resolved versus Ask User

Resolved component boundaries and product rules are in `PROJECT_SPEC.md`. Provider, front-end/runtime stack, exact on-device persistence primitive, speech prompts, audit deletion, and any need for server persistence remain Ask User. Work on simulated extraction, data/state contracts, test fixtures, and documentation can proceed without those choices; provider-specific and unresolved storage behavior cannot.
