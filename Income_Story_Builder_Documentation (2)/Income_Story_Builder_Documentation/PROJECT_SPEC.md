# Project Specification: Income Story Builder

## Purpose and status

This is the single source of truth for product scope, resolved decisions, data contracts, functional requirements, acceptance criteria, synthetic fixtures, and Ask User items. The user authorized implementation. Open choices do not block unrelated work; they do block dependent work until answered.

## Product and event context

**Hackathon:** CodeRelay 5.0, IIT Bhubaneswar; Web2 track “AI for Bharat”; Sub-track 03 “FinTech & Financial Inclusion”; tier PROTOTYPE.

**Problem:** Workers with variable income may receive money from jobs, customers, platforms, and cash work, while evidence is scattered across receipts, transaction files, messages, and memory. Reconstructing monthly earnings by hand can be burdensome and ambiguous entries undermine trust.

**Product:** A worker-controlled assistant that organizes only the records the worker chooses. It drafts structured entries from voice, receipt images, and CSV transaction files; shows each source and uncertainty; asks the worker to review/correct; and creates a monthly income summary only from confirmed, eligible entries. The worker may keep the summary private or explicitly choose records to export.

**Primary user / last user in the line:** A worker with irregular income using a basic phone, weak network, another language, or assisted mode. Potential delivery partners (worker collectives, NGOs, SHGs, platforms) are not confirmed.

**Product boundary:** This is not a lender or credit-decision service. No credit score, loan matching/advice, eligibility decision, bank/payment connection, lender-acceptance promise, “verified income” claim, or fraud-detection claim. No AI auto-confirms entries or auto-exports, now or later. Allowed organizing advice is limited to explaining the monthly summary, identifying entries needing confirmation, suggesting how to record income better, and explaining what has or has not been shared.

The RBI Digital Lending Directions, 2025 are regulatory context only: the brief notes that regulated entities assess economic-profile information including income. This does not mean this export is accepted by a lender, and the project remains a worker-side organizer, not a lender/LSP. See [RBI Directions](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12848). Do not make legal-compliance claims.

## Resolved Decisions

| ID | Decision | Status |
|---|---|---|
| R-01 | UI, voice input, and summary explanation support Hindi and English. A fluent team member reviews copy and voice results; make no language-quality claims. | Resolved |
| R-02 | Currency is INR (₹), timezone IST, and month is derived from entry date. Store money as integer paise or Decimal, never float. Parse `₹1,200` and Indian grouping such as `1,00,000`. | Resolved |
| R-03 | One pre-seeded demo profile with display name and preferred language; 3–5 sample income sources. No login/signup. | Resolved |
| R-04 | Voice entry, receipt image, and CSV transaction file are all required and shown in the demo. | Resolved |
| R-05 | Mobile-first PWA, usable on a basic phone. | Resolved |
| R-06 | Offline support is required. Queue entries/uploads on device; queue voice audio offline and transcribe on sync. Retry with client-generated IDs and idempotent upsert so sync creates no lost or duplicate entries. Compress images on device and keep payloads small. SMS is out of scope. | Resolved |
| R-07 | Persist worker data on device only; no accounts and no server database. Include “Delete all data”. If a design requires server-side worker-data persistence, stop and ask before doing that work. | Resolved |
| R-08 | Assisted mode is an AI-guided, step-by-step Hindi walkthrough. No admin or human decision-maker. AI never approves/rejects income. A trusted person may sit alongside but the app cannot depend on them. Worker confirms entries, approves export, and may delete data. | Resolved |
| R-09 | Permitted organizing advice is limited to plain-language monthly summary, entries needing confirmation, how to record income better, and what has/has not been shared. Prohibited: credit/loan advice, eligibility, credit score, lender acceptance, verified income, fraud detection. AI never auto-confirms or auto-exports. | Resolved |
| R-10 | Totals, statistics, and duplicate detection are deterministic code. An LLM may extract fields and phrase an explanation from already-computed numbers only. | Resolved |
| R-11 | Across different sources, same exact amount with dates within ±2 calendar days is a “possible duplicate”. Never auto-merge or auto-count. Worker chooses “keep both” or “remove one”. | Resolved |
| R-12 | Pending, uncertain, and duplicate-flagged entries are excluded from Recorded total and displayed separately. | Resolved |
| R-13 | CSV credits become drafts; debits are skipped with visible “N rows skipped”; ambiguous rows (for example, self-transfer) become `needs_confirmation`. | Resolved |
| R-14 | Category is an AI suggestion, editable and marked suggested; it is not confirmed until the worker confirms that entry. | Resolved |
| R-15 | Export is sanitized CSV plus printable summary. Nothing is selected by default. Show explicit consent before export. Exact label: “Worker-reviewed income summary. Not certified proof.” | Resolved |
| R-16 | Visible audit log/status view records worker decisions (edit, confirm, remove, duplicate resolution, export, delete), timestamps, entry IDs, and field names; never raw source content. | Resolved |
| R-17 | Mandatory deterministic simulated extraction works with no keys and is always labeled “simulated” in UI. Synthetic data only may be sent to an approved provider; real financial data is never used. | Resolved |
| R-18 | Pillars addressed: Privacy & Consent, Inclusive Access, Low-bandwidth & Offline, Auditability & Human Oversight. Do not claim Interoperability. Scale & Operations is deck-level planning only; costs/load numbers are not supplied and must not be invented. | Resolved |
| R-19 | TrueForge, Daytona, and MCP are not used. | Resolved |

## Unresolved decisions — Ask User

| ID | Item | Why it matters | Bounded options / current handling | Status |
|---|---|---|---|---|
| D-01 | Hackathon deadline | Affects scope and rehearsal schedule. | Supply date/time/timezone; if unknown, schedule claims stay out. | Ask User |
| D-02 | Team name | Required for `AgentCard_<TeamName>.pdf`. | Supply exact spelling or leave filename/template content pending. | Ask User |
| D-03 | Official pitch deck and Agent Card templates | Required submission may use official layouts. | Supply both files; otherwise keep deck outline and Agent Card as drafts, do not invent template. | Ask User |
| D-04 | Named real transcription/receipt provider, if any | Provider choice affects privacy, runtime, cost, and terms. | No real provider; or name one free-tier/open-source/local provider for review. Mandatory simulated mode remains default and fallback. Do not call a real provider until approved. | Ask User |
| D-05 | Confirm backend/frontend stack and team skills | Exact run/test commands and UI dependencies depend on it. | Confirm Python/FastAPI + PWA and name frontend/runtime; or specify alternative and team skills. | Ask User |
| D-06 | Exact browser storage primitive and speech-prompt mode | Persistent offline queue needs a browser storage mechanism; speech prompts affect accessibility/media scope. | Storage mechanism: browser structured storage vs another persistent on-device mechanism; prompts: text-only vs include spoken/TTS prompts. Persistent on-device storage itself is Resolved. | Ask User |
| D-07 | Does “Delete all data” clear the audit log too? | Affects audit integrity and user deletion promise. | Clear data and log; or clear source/entry data while retaining a minimal action log. No choice assumed. | Ask User |
| D-08 | Any server-side persistence | Current decision is device-only; sync/provider design must not silently retain worker data. | No server persistence (current); or explicitly approve narrowly defined server state and retention. Ask before any need. | Ask User |
| D-09 | Confirm proposed failure-drill top three and video failure path | Prioritization affects submission and demo. | Proposed failures in “Failure drill” below; confirm/reorder/replace. Until then they are proposed and clearly labeled. | Ask User |
| D-10 | Microphone/provider failure fallback beyond queue/retry and simulated mode | A fallback input changes the journey. | Retry; continue with receipt/CSV; use a synthetic prerecorded transcript; or another user choice. Mandatory simulated path remains available. | Ask User |
| D-11 | Exact confidence-label vocabulary and meanings | Labels can imply unsupported extraction accuracy; UI and test expectations depend on definitions. | Use only explicit uncertainty reasons (missing field, possible duplicate, pending sync); or define descriptive confidence levels and their meanings. No numeric probability/threshold is assumed. | Ask User |
| D-12 | Whether “N possible duplicates” counts flagged entries or duplicate groups | The sample metric can differ when one pair is present; UI and test counts depend on it. | Count flagged entries (one pair = 2); or count groups (one pair = 1). | Ask User |

## Actors and main journey

1. Worker selects Hindi or English; sees consent and assisted-mode option.
2. Worker consents per input, then selects voice, receipt image, or CSV. Offline entries/files/audio are queued locally and labeled pending sync.
3. Deterministic simulated extraction, visibly labeled, produces source-linked drafts. Fields may be incomplete; category is only a suggestion.
4. Worker reviews each draft, fixes values, resolves duplicates, and explicitly confirms. An edit by itself does not confirm.
5. The app calculates a monthly summary deterministically. Pending, uncertain, and unresolved duplicate entries are separated from Recorded total.
6. Worker chooses “Keep private” or “Export selected records”. Nothing is selected by default; export requires explicit consent.
7. Worker can inspect the audit log/status view and delete an entry, source, or all data.

## Entry and supporting contracts

### Entry schema

```text
id: client-generated stable identifier
source_id: identifier of the originating uploaded/recorded source
source_type: voice | receipt | csv
source_ref: transcript span | image region | CSV row reference
date: YYYY-MM-DD | null
amount_paise: integer | null
currency: INR
description: extracted or worker-edited text
category: category value | null
category_is_suggested: boolean
confidence_label: worker-readable confidence/uncertainty label (exact vocabulary and meanings: D-11)
status: draft | needs_confirmation | confirmed | removed
missing_fields: list of required unresolved fields
duplicate_group_id: identifier | null
selected_for_export: boolean (false by default)
```

For offline sync, maintain local queue metadata separately from the listed entry contract so the UI can truthfully show queued, syncing, synced, or retryable failure and retry by client-generated ID. Do not add product entry fields or server-side state without a documented need and user approval. The exact browser storage primitive is D-06; persistent on-device storage is Resolved. IDs are client generated; retry/upsert by ID must be idempotent. No backend endpoint/API shape is selected until the stack and provider decisions are settled.

### State machine

| From | Event/condition | To | Rule |
|---|---|---|---|
| New extraction | Fields drafted; no blocking ambiguity | `draft` | Not included in Recorded total. |
| New extraction | Missing date/amount, ambiguous CSV row, or possible duplicate | `needs_confirmation` | Show reason and source; exclude from total. |
| Any state except `removed` | Deterministic duplicate match is found, including a later match to a previously confirmed entry | `needs_confirmation` for every entry in the group | Assign same `duplicate_group_id`; exclude all group entries until worker resolves and explicitly confirms. |
| `draft` | Worker explicitly confirms complete entry | `confirmed` | Confirmation is an explicit action, not extraction. |
| `needs_confirmation` | Worker supplies missing value/resolves ambiguity; still must confirm | `needs_confirmation` | Resolving a field alone does not confirm. |
| `needs_confirmation` | Worker explicitly confirms; no missing required fields and no unresolved duplicate flag | `confirmed` | Eligible for total if also synced and not otherwise pending. |
| `confirmed` | Worker edits any entry field | `needs_confirmation` | Edit invalidates prior confirmation; show changed field and require explicit confirm. |
| `draft`, `needs_confirmation`, or `confirmed` | Worker removes entry | `removed` | Excluded from total/export; audit action retained per D-07 policy. |
| Duplicate group | Worker chooses “keep both” | Both remain flagged until the worker explicitly confirms each | No automatic inclusion. After explicit confirmation, clear group flag and count each. |
| Duplicate group | Worker chooses “remove one” | Chosen entry `removed`; other remains `needs_confirmation` until explicit confirm | Never auto-merge. |

`removed` is terminal; re-adding a record creates a new ID. A missing date has no month and remains `needs_confirmation` until the worker provides a date and explicitly confirms. A duplicate resolution action alone does not confirm entries.

### Totals and summary contract

Only entries with `status=confirmed`, no missing fields, no unresolved duplicate flag, and sync status `synced` contribute to **Recorded total**. Pending/offline, uncertain, needs-confirmation, and duplicate-flagged entries are shown separately and excluded. Computation is deterministic; amounts use integer paise/Decimal; month derives from entry date in IST. No LLM computes or changes totals.

Every monthly summary contains:

- Month (for example, September 2026) and currency INR.
- Recorded total.
- Number of reviewed/confirmed eligible entries.
- Number needing confirmation, including missing/ambiguous values.
- Number of possible duplicates (entry-count vs group-count convention is D-12; do not choose until answered).
- Source breakdown and category breakdown.
- Separate pending/offline and unresolved-item lists/counts.
- Plain-language Hindi or English explanation generated only from the computed summary fields; no unsupported financial/impact claims.

### Duplicate matching

Compare entries across different source IDs whenever an entry is added or its amount/date/source is edited. Equal exact `amount_paise` and dates no more than two calendar days apart create a possible-duplicate group. A null date cannot match automatically; it remains pending for date confirmation. Detection is deterministic. A newly detected match moves every nonremoved group member, including a previously confirmed entry, to `needs_confirmation`. Worker chooses keep both or remove one; neither choice itself confirms the surviving entries.

### Audit-event schema

```text
timestamp_ist: ISO-8601 timestamp with +05:30 offset
action: consent_input | edit | confirm | remove | duplicate_keep_both |
        duplicate_remove_one | export_consent | export_created |
        delete_entry | delete_source | delete_all
entry_ids: list of affected entry IDs (empty when not applicable)
field_names: list of changed/acted-on field names (empty when not applicable)
```

The visible audit view shows these fields in plain language. It stores no raw source, transcript, receipt text/image, amount values, or full field values. D-07 controls whether a Delete all action clears this log too. Do not log raw prompts or provider payloads.

### Consent, deletion, and export

- Obtain consent per input before processing and before export. Declining input consent means no processing; declining export leaves records private.
- Provide delete controls per entry, per source, and Delete all data. Delete all clears on-device entries, source files, queue, and settings. Audit-log handling is D-07.
- Never claim data was deleted from an approved provider/server if it may remain there. Real financial data is never used; only synthetic data may go to an approved provider.
- Nothing is selected for export by default. Worker selects eligible records, sees explicit consent, and confirms export. Export is sanitized CSV plus printable summary, with exact label: **“Worker-reviewed income summary. Not certified proof.”**
- Sanitize CSV fields to prevent spreadsheet formula injection. Never include unselected, removed, pending, uncertain, or unresolved duplicate entries.

## Functional requirements

### Inputs, language, and review

| ID | Requirement |
|---|---|
| FR-01 | Provide Hindi/English selector for UI, voice, and summary. All three input types (voice, receipt image, CSV) must appear in the demo. |
| FR-02 | Transcribe Hindi voice input in selected language using mandatory simulated mode by default; label simulated in UI. Offline audio stays queued locally and is transcribed on sync. |
| FR-03 | Extract receipt and CSV fields into drafts with `source_id` and `source_ref`; never guess missing dates/amounts. |
| FR-04 | Show an AI-suggested category as suggested; worker can edit it; it is confirmed only with explicit entry confirmation. |
| FR-05 | Let worker edit, explicitly confirm, or remove an entry; edits alone never confirm. |
| FR-06 | Flag duplicate candidates by R-11; let worker keep both or remove one; never merge or count automatically. |
| FR-07 | Skip CSV debit rows and show `N rows skipped`; put ambiguous rows such as self-transfers in `needs_confirmation`; reject malformed rows with visible count. |

### Summary, explanation, and sharing

| ID | Requirement |
|---|---|
| FR-08 | Calculate totals, statistics, duplicate detection, and source/category breakdown deterministically in code using eligible records only. |
| FR-09 | Show the summary contract above, with unresolved and pending records separately. |
| FR-10 | Explain the monthly summary in plain language in selected Hindi/English, using only already-computed values; no LLM arithmetic. |
| FR-11 | Offer a clear private-keep vs optional-export branch. “Keep private” is a complete outcome; export requires explicit consent and user selection. |
| FR-12 | Export sanitized CSV plus printable summary with exact label and no records selected by default. |

### Offline, audit, consent, and assisted access

| ID | Requirement |
|---|---|
| FR-13 | Queue entry/source/audio on device while offline; show pending state; retry sync with client-generated IDs/idempotent upsert; no lost/duplicated entries. |
| FR-14 | Compress receipt images on device and keep payloads small. SMS is not offered. |
| FR-15 | Show visible audit log/status for edits, confirmations, removals, duplicate resolution, export, and deletion, with timestamps, IDs, and field names only. |
| FR-16 | Obtain consent per input and before export; support per-entry, per-source, and delete-all controls. |
| FR-17 | Provide AI-guided step-by-step Hindi assisted mode. No admin/human approver; never make app depend on another person. |
| FR-18 | Start with one synthetic pre-seeded profile (display name and preferred language), 3–5 sample income sources, and no login/signup. |

## Pillar map and acceptance criteria

The event requires at least four of six pillars, with Privacy & Consent compulsory. These four are selected. Each must be demonstrated in the user journey and explained as a failure dependency; name-dropping alone has no value.

| Pillar | Where it applies / feature | Why the solution fails without it | Acceptance criteria (source of truth) | Planned test IDs |
|---|---|---|---|---|
| Privacy & Consent | Before each voice/receipt/CSV input; before export; keep-private choice; on-device storage and deletion. | Workers would lose control of sensitive financial records; the tool could disclose data without informed choice. | AC-01, AC-10, AC-11, AC-12 | T-01, T-14, T-15, T-16 |
| Inclusive Access | Basic-phone mobile PWA; Hindi/English selector; Hindi voice; step-by-step Hindi assisted mode; text copy reviewed by fluent teammate. | The last user in the line could not enter, understand, or verify their record. | AC-02, AC-03, AC-13 | T-27, T-28 |
| Low-bandwidth & Offline | Capture/queue on device while offline; compressed images; queued voice; truthful pending/sync status; retry with IDs. | Weak network could lose an entry or create duplicates and make the monthly record unreliable. | AC-04, AC-05, AC-06 | T-09, T-10, T-11 |
| Auditability & Human Oversight | Visible source links, uncertainty, worker review, duplicate choice, audit/status log; AI never approves/exports. | Worker could not understand or correct what formed the total or what was shared. | AC-07, AC-08, AC-09, AC-10 | T-03–T-08, T-12–T-14, T-17, T-19 |

Interoperability is not claimed because bank connections are out of scope. Scale & Operations may appear only as deck-level planning; no costs/load numbers or operational guarantees without user-supplied evidence.

## Acceptance criteria (single source of truth)

| ID | Acceptance criterion |
|---|---|
| AC-01 | Consent is requested per input and before export; declined input is not processed; declined export keeps data private. |
| AC-02 | Hindi and English can be selected for UI, voice transcription, and summary explanation; no language-quality claim is made. |
| AC-03 | Assisted mode provides a step-by-step Hindi walkthrough that works without an admin or human decision-maker. |
| AC-04 | Demo shows voice, receipt image, and CSV inputs, each with source-linked drafts. |
| AC-05 | Offline input/audio/uploads remain queued on device with pending status; after retry/sync, client IDs produce no lost or duplicated local entries. |
| AC-06 | Receipt images are compressed on device; SMS is absent. |
| AC-07 | Every draft shows source reference and confidence/uncertainty; AI category remains marked suggested. |
| AC-08 | Worker can edit, confirm, remove; edit alone does not confirm; missing date/amount is never guessed. |
| AC-09 | Same amount/date rule flags possible duplicate across different sources; worker can keep both/remove one; no automatic merge/count. |
| AC-10 | Recorded total includes only eligible confirmed and synced entries; pending, uncertain, and duplicate-flagged entries appear separately. Summary includes month, total, reviewed count, needs-confirmation count, possible-duplicate count (using the user-selected D-12 convention), source/category breakdown, and plain-language explanation from computed values. |
| AC-11 | Worker may keep summary private or explicitly select records for export; nothing is selected by default; export shows exact label and includes only selected eligible records. |
| AC-12 | Visible audit log records specified decisions and fields but no raw source content; deletion follows the policy the user selects for D-07. |
| AC-13 | Phone viewport supports the full journey and the demo uses synthetic data only. |
| AC-14 | Deterministic simulated extraction works without keys and is visibly labeled “simulated”. |
| AC-15 | CSV credit/debit/malformed counts are visible; Indian number formats parse correctly; category suggestions are editable. |
| AC-16 | Monthly total equals deterministic computation in code; an LLM cannot supply or alter total/statistics. |
| AC-17 | Final export cannot include formula-injection payloads as executable formulas. |
| AC-18 | App makes none of the prohibited credit, loan, bank/payment, lender acceptance, verified income, or fraud detection claims. |
| AC-19 | Demo starts with one synthetic profile showing display name/preferred language and 3–5 sample income sources; no login/signup flow appears. |

No acceptance criterion is marked passed here.

## Failure drill — proposed, confirm with me (D-09)

These are proposed three likeliest failures; user confirmation/reordering remains Ask User. Responses below are design proposals for the prototype, not validation claims.

| Proposed failure | Designed response | Test ID | Suggested demo-video path |
|---|---|---|---|
| F-1: Receipt/voice extraction is unreadable or incomplete (missing date/amount). | Keep source link, leave missing value blank, mark `needs_confirmation`, exclude from Recorded total, ask worker to correct/confirm. | T-02, T-03 | No; show within normal review journey. |
| F-2: Network is offline or extraction provider is unavailable. | Keep payload/audio queued locally; show pending; retry idempotently when online. Mandatory deterministic simulated mode is visibly labeled and requires no provider/key. Never claim synced before acknowledgment. | T-09–T-11 | Yes; proposed failure path: go offline after an input, show queued status, restore network, sync once with no duplicate. |
| F-3: Wrong or duplicate entry could distort totals. | Flag cross-source candidate, exclude pair until worker chooses keep both/remove one and explicitly confirms; edits require reconfirmation; deterministic total recalculates. | T-05–T-08 | Candidate alternate video failure path; confirm which one to use. |

## User validation checklist

Member 4 owns coordination and records responses. No validation has happened. Ask workers:

1. Where do you currently record income from different jobs?
2. Which records are easiest and hardest to retrieve at month end?
3. Would a monthly summary save time for a task you already do? Which task?
4. What information would you refuse to upload or share?
5. Would you use voice, photos, a spreadsheet, or another method?
6. Who, if anyone, would need to trust or accept this summary for it to be useful?

Record participant consent and anonymize notes. Do not turn a small informal sample into a broad user/impact claim. User validation is not a release claim unless actually conducted and documented.

## Data boundary and synthetic fixture contract

All fixture data below is invented for testing and is synthetic, not a real person/account. Only synthetic data may be sent to an approved provider. No real financial data is used.

Synthetic CSV columns: `row_id,date,direction,description,amount,currency,source`. Amount values are display strings parsed into paise. `direction` is `credit` or `debit`.

| Row | Date | Direction | Description | Amount | Expected import result |
|---|---|---|---|---:|---|
| C01 | 2026-09-01 | credit | Tutoring session | ₹1,000 | Draft; tutoring suggested |
| C02 | 2026-09-05 | credit | Delivery shift | ₹1,500 | Draft; delivery suggested |
| C03 | 2026-09-06 | debit | Work supplies | ₹300 | Skip; contributes to “1 row skipped” |
| C04 | 2026-09-10 | credit | Repair job | ₹2,000 | Draft; possible duplicate with receipt R1 dated Sep 11 |
| C05 | 2026-09-15 | credit | Tutoring session | ₹750 | Draft; later worker edits to ₹700 |
| C06 | 2026-09-20 | credit | Cash work | ₹1,200 | Draft |
| C07 | 2026-09-25 | credit | Home-based sale | ₹500 | Draft; later worker removes |
| C08 | 2026-09-28 | credit | Self transfer | ₹900 | `needs_confirmation`; not confirmed income |
| C09 | 2026-09-30 | credit | Delivery shift | ₹1,800 | Draft |
| C10 | 2026-09-32 | credit | Other service | ₹700 | Malformed date; reject row visibly; not a draft/total |

Receipt R1 is synthetic: repair job, date 2026-09-11, amount ₹2,000, source reference `image-region-1`; duplicate candidate with C04 (same amount, one day apart, different sources). Receipt R2 is synthetic: home-based sale, amount ₹650, date unreadable, source reference `image-region-2`; date stays null and needs confirmation until worker supplies it. Hindi voice fixture V1 transcript: `आज 12 सितंबर को ट्यूशन के ₹800 मिले।` For the September 2026 synthetic scenario, expected draft date is 2026-09-12, amount ₹800, category tutoring suggested; source reference is transcript span. This is a fixture expectation, not a claim about Hindi transcription quality.

### Expected totals across review actions

All amounts shown in INR; calculations are deterministic. A reviewed count means confirmed, eligible entries contributing to Recorded total. Before duplicate resolution, the one flagged pair has 2 entries / 1 group; the displayed count depends on D-12. The fixture arithmetic and Recorded totals do not depend on that display convention.

| Stage | Worker actions/state | Recorded total | Reviewed count | Needs confirmation | Possible-duplicate count (D-12 convention) | Source breakdown |
|---|---|---:|---:|---:|---:|---|
| Before review | All 11 valid imported drafts/entries are unconfirmed; C08, C04/R1, and R2 need confirmation; C03 skipped; C10 rejected. | ₹0 | 0 | 4 | 2 entries or 1 group (D-12) | none |
| Initial review | Confirm C01,C02,C05,C06,C07,C09,V1. C08 and R2 remain pending; C04/R1 duplicate pair excluded. | ₹7,550 | 7 | 4 | 2 entries or 1 group (D-12) | CSV ₹6,750; voice ₹800 |
| Resolve missing date | Worker enters 2026-09-18 for R2 and explicitly confirms it. | ₹8,200 | 8 | 3 | 2 entries or 1 group (D-12) | CSV ₹6,750; receipt ₹650; voice ₹800 |
| Resolve duplicate | Worker chooses keep both; explicitly confirms C04 and R1. | ₹12,200 | 10 | 1 | 0 | CSV ₹8,750; receipts ₹2,650; voice ₹800 |
| Edit then reconfirm | Edit C05 from ₹750 to ₹700. While changed entry awaits reconfirmation, interim total is ₹11,500; after explicit reconfirmation total is ₹12,150. | ₹12,150 | 10 | 1 | 0 | CSV ₹8,700; receipts ₹2,650; voice ₹800 |
| Remove one | Worker removes C07 (₹500). Final total is ₹11,650. C08 remains needs_confirmation. | ₹11,650 | 9 | 1 | 0 | CSV ₹8,200; receipts ₹2,650; voice ₹800 |

Final category breakdown: tutoring ₹2,500 (C01 ₹1,000 + edited C05 ₹700 + V1 ₹800); delivery ₹3,300 (C02+C09); repair ₹4,000 (C04+R1); cash work ₹1,200 (C06); home-based sale ₹650 (R2). Sum: ₹11,650. C07 was removed; C08 ₹900 and C10 ₹700 are not counted; debit C03 ₹300 is skipped.

## Event requirements

- Judging weights: Problem & user fit 20; Pillar depth 25; Exception & failure design 20 (also tie-breaker); Architecture & feasibility 15; User experience 15; Clarity 5; up to 10 prototype bonus.
- Address at least 4 of 6 pillars, Privacy & Consent compulsory. For each show user-journey location and why the solution fails without it. Name-dropping scores zero.
- Declare problem/users, models and stack with rationale, data source (synthetic/anonymized/open only), and interface.
- Round 1 is free: no paid tools or keys; use free-tier, open-source, or local models; never commit API keys.
- Not accepted: generic Q&A chatbot, chat-with-PDF, plain RAG, or merely putting an existing form online without redesigning the process.
- Prototype deliverables and constraints are in `SUBMISSION.md`: pitch deck PDF (≤10 slides, ≤10 MB, official template), one-page Agent Card PDF named `AgentCard_<TeamName>.pdf`, demo video ≤3 minutes with one complete journey and one failure path, public GitHub repo with README.

## Ask User interaction rule

For any item not covered by this Resolved Decisions table or spec, follow `AGENTS.md` “When to ask”: state ambiguity, why it matters, 2–4 options, stop only dependent work, continue unaffected work. Never re-ask Resolved decisions. If this document conflicts with another, ask which is correct.
