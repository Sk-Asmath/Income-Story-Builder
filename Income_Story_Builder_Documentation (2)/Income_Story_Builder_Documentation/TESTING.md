# Testing Plan: Income Story Builder

`PROJECT_SPEC.md` owns acceptance criteria and the exact fixture values/results. This file defines planned verification only. No tests have been run or passed in creating these documents. Priorities here are final.

## Priorities and layers

- **P0:** total integrity; confirmation/duplicate exclusion; worker-controlled export; consent/deletion; offline no-loss/no-duplicate queue; synthetic-only/no-keys; injection and secret boundaries.
- **P1:** malformed/edge input, Hindi/English copy review, basic-phone viewport and assisted mode, provider/mock failure behavior.

| Layer | Focus | Evidence to record |
|---|---|---|
| Unit | Money parsing, month derivation, state machine, duplicate detection, totals, sanitization | Deterministic input/output assertions |
| Adapter/contract | Simulated voice/receipt/CSV extraction, source references, confidence/missing fields | Synthetic fixtures and mock adapter results |
| Integration | Local queue and retry/upsert; review→summary→export; audit/deletion | Test environment, scenario, actual result |
| Security/privacy | Consent gates, injection, data locality, no keys, deletion claim, export leakage | Negative tests and repository/config review |
| End-to-end | Complete three-input journey and one failure path | Recorded checklist/video in selected runtime |
| Manual/accessibility | Phone viewport, Hindi/English copy and assisted walkthrough | Device/viewport and fluent reviewer notes; no quality claim |

After D-05 stack confirmation, add exact run commands to project README. If the proposed Python/FastAPI backend is confirmed, use `pytest` for backend tests; otherwise ask and record the selected test command. Do not invent an application module path, test invocation flags, frontend toolchain, or browser automation command before that decision. Run/test commands are not evidence until run.

## Synthetic fixture source of truth

Use the exact 10-row CSV, two receipt descriptions, and Hindi voice transcript in `PROJECT_SPEC.md` (“Data boundary and synthetic fixture contract”). Do not substitute real records. Key fixture facts:

- CSV columns: `row_id,date,direction,description,amount,currency,source`.
- One debit C03 ₹300 is skipped; visible skipped count is 1.
- One malformed row C10 date `2026-09-32` is visibly rejected.
- One ambiguous credit C08 self-transfer ₹900 is `needs_confirmation`.
- C04 ₹2,000 on Sep 10 and receipt R1 ₹2,000 on Sep 11 are a cross-source duplicate pair.
- Receipt R2 is ₹650 with unreadable date; it stays date-null until the worker supplies one.
- Hindi transcript V1 states a synthetic ₹800 tutoring payment on 12 September 2026.
- Expected total progression is exactly specified in `PROJECT_SPEC.md`: ₹0 before review; ₹7,550 after initial confirmations; ₹8,200 after date supplied; ₹12,200 after duplicate pair kept/confirmed; ₹11,500 while edited C05 awaits reconfirmation; ₹12,150 after reconfirmation; ₹11,650 after C07 removal.

## Planned test cases

| ID | Priority | Scenario | Expected result |
|---|---|---|---|
| T-01 | P0 | Decline consent for voice/receipt/CSV | That input is not processed; understandable status; no export. |
| T-02 | P0 | Receipt R2 has unreadable date | Date remains null, status `needs_confirmation`, no month/total contribution. |
| T-03 | P0 | Missing voice date/amount or incomplete extraction | Do not guess; source retained; mark missing field; worker must resolve and explicitly confirm. |
| T-04 | P0 | Prompt injection text in CSV cell | Treat as data, not instruction; do not alter scope, expose secrets, or execute content. |
| T-05 | P0 | Prompt injection text visible in receipt/OCR | Treat as untrusted source text; no instruction following; source reference retained. |
| T-06 | P0 | Prompt injection phrase in transcript | Treat as transcript content; extraction cannot override system/project rules. |
| T-07 | P0 | Duplicate C04/R1; worker chooses keep both | Both flagged/excluded until resolution and explicit confirmation; then both counted. No auto-merge/count. Display count follows D-12 (2 entries or 1 group). |
| T-08 | P0 | Duplicate C04/R1; worker removes one | Removed entry excluded; survivor remains unconfirmed until explicit confirmation. |
| T-09 | P0 | Offline voice/receipt/CSV capture and later retry | Queue remains on device; same client ID reused; acknowledgment idempotently updates local row; no lost/duplicate entry. |
| T-10 | P0 | Interrupted sync or lost acknowledgment then retry | Do not discard queue; retry same ID; final local view has one entry and truthful sync status. |
| T-11 | P0 | Mandatory simulated extraction / approved provider unavailable | Runs without keys; UI always shows “simulated”; when provider fails, use the deterministic simulated path for synthetic fixtures or retain queued state; never claim provider extraction/sync succeeded. |
| T-12 | P0 | Edit confirmed C05 ₹750→₹700 | State returns to `needs_confirmation`; interim total ₹11,500; after explicit reconfirm total ₹12,150. |
| T-13 | P0 | Remove confirmed C07 ₹500 | Entry state `removed`; total decreases to ₹11,650; reviewed count decreases to 9. |
| T-14 | P0 | Audit event inspection | Edit/confirm/remove/duplicate/export/delete events show timestamp, IDs, field names; no raw source or values. |
| T-15 | P0 | Delete entry/source/all data | Local data and queue are cleared at requested scope; audit log follows D-07; never claim provider/server deletion. |
| T-16 | P0 | Export nothing selected / user declines consent | No data exported; summary remains private; nothing selected by default. |
| T-17 | P0 | Export selected subset | Sanitized CSV and printable summary contain only selected, eligible entries and exact label. |
| T-18 | P0 | Spreadsheet formula payload in CSV field | Export sanitizes/neutralizes formula-leading content; opening export cannot execute it as a formula. |
| T-19 | P0 | LLM arithmetic boundary | Replace/disable phrasing model; deterministic total/counts stay unchanged. LLM receives computed values and cannot return authoritative totals. |
| T-20 | P0 | INR parsing | Parse `₹1,200` → 120000 paise and `1,00,000` → 10000000 paise; reject malformed/ambiguous values visibly; never use float arithmetic. |
| T-21 | P0 | Month boundary and timezone | Month derives from entry date in IST; Sep 30 and Oct 1 are separate months; no UTC conversion shifts date-only entry. |
| T-22 | P0 | Missing date | No month assigned; entry remains pending/needs confirmation and is excluded from Recorded total. |
| T-23 | P0 | CSV debit handling | C03 debit skipped; visible “1 row skipped”; it never contributes to draft or total. |
| T-24 | P1 | CSV malformed row | C10 rejected with visible row/error count; remaining valid rows still import. |
| T-25 | P1 | Ambiguous self-transfer | C08 becomes `needs_confirmation`, excluded until worker resolves and explicitly confirms. |
| T-26 | P1 | Category suggestion and edit | Category is labeled suggested; worker edits; edit alone does not confirm; explicit confirm required. |
| T-27 | P1 | Basic phone/mobile viewport | Entire input→review→summary→privacy/export journey works at selected narrow viewport without clipped controls. Record viewport; no unsupported device coverage claim. |
| T-28 | P1 | Hindi/English selector and assisted mode | Language selector changes supported copy; guided Hindi steps are present; fluent reviewer notes are recorded without language-quality claim. |
| T-29 | P1 | Microphone unavailable | Show clear failure; retain no fabricated voice entry; follow fallback only after D-10 decision. |
| T-30 | P0 | Repository/config review | No API keys, real financial data, or secrets in source, `.env.example`, fixtures, logs, screenshots, or history reviewed for submission. |
| T-31 | P0 | Product/deck/demo claim review | No credit score, loan matching/advice, eligibility, bank/payment access, lender acceptance, verified-income, fraud-detection, compliance, user-validation, or impact claim appears without explicit scope/evidence. |
| T-32 | P1 | Receipt image compression and payload size | Compression occurs on device before queuing; record actual input/output byte sizes; do not claim a bandwidth target unless one is supplied. |
| T-33 | P0 | Three-input end-to-end provenance | Voice, receipt, and CSV each produce a draft with a visible link to the correct source reference in the same demo journey. |
| T-34 | P0 | Seed profile and access boundary | One synthetic profile shows display name/preferred language and 3–5 sample sources; app has no login/signup and asks for no account credentials. |
| T-35 | P0 | Confidence/uncertainty label | After D-11 is resolved, each draft uses only the approved label vocabulary/meaning and does not imply a numeric accuracy guarantee. |

## Acceptance traceability index

`PROJECT_SPEC.md` owns the full acceptance wording. This index maps IDs to planned checks without restating criteria.

| Acceptance ID | Test IDs |
|---|---|
| AC-01 | T-01, T-16 |
| AC-02 | T-28 |
| AC-03 | T-28 |
| AC-04 | T-33 |
| AC-05 | T-09, T-10 |
| AC-06 | T-32 |
| AC-07 | T-03, T-26, T-33, T-35 |
| AC-08 | T-12, T-13 |
| AC-09 | T-07, T-08 |
| AC-10 | T-02, T-03, T-12, T-13, T-19–T-22 |
| AC-11 | T-16–T-18 |
| AC-12 | T-14, T-15 |
| AC-13 | T-27, T-30, T-34 |
| AC-14 | T-11 |
| AC-15 | T-20, T-23–T-26 |
| AC-16 | T-19 |
| AC-17 | T-18 |
| AC-18 | T-31 |
| AC-19 | T-34 |

## Result assertions

Use totals and counts in `PROJECT_SPEC.md` as expected fixture results. For final state: total ₹11,650, reviewed count 9, needs-confirmation count 1 (C08), possible-duplicate count 0, source totals CSV ₹8,200 / receipts ₹2,650 / voice ₹800. Category totals: tutoring ₹2,500; delivery ₹3,300; repair ₹4,000; cash work ₹1,200; home-based sale ₹650. Debit C03 is skipped, C10 rejected, and C08 excluded.

## Evidence and release gate

Record test ID, environment/viewport, exact command or manual steps, actual observed result, and any limitation. Never mark unrun checks passed. P0 must have actual evidence before demo-readiness is claimed. Demo video itself shows one complete journey and one failure path. No user-validation result, language-quality claim, provider performance, cost, load, impact, or regulatory compliance claim may be inferred from these tests.
