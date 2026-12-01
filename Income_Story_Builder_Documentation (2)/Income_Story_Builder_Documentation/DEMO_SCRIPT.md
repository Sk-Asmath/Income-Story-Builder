# Income Story Builder: Three-Minute Demo Script

**Target duration:** 3:00 maximum. This is a proposed script, not a report that the app or video exists. The failure shown is proposed F-2 (offline queue); D-09 asks the user to confirm/reorder the three failure priorities. Use synthetic fixture data from `PROJECT_SPEC.md` only.

## Setup before recording

- Open the app at a phone-sized viewport with the pre-seeded synthetic profile and sources.
- Ensure simulated extraction is enabled and its “simulated” label is visible; no key/provider is required.
- Prepare the synthetic September 2026 CSV, receipt fixtures R1/R2, and Hindi transcript V1.
- Set up a network toggle that can show an offline queue state. Do not imply broader offline performance than shown.
- Have only fictional test data visible. Select Hindi so the summary explanation is demonstrated in Hindi; mention English selector is available without making language-quality claims.

## Timed script

| Time | Screen/action | Spoken narration / expected visible result |
|---|---|---|
| 0:00–0:15 | Show app on a basic-phone viewport and pre-seeded profile. | “Income Story Builder helps a worker organize selected irregular-income records. It is not a lender or credit decision tool.” |
| 0:15–0:32 | Choose Hindi; open assisted mode; show short step-by-step prompts and per-input consent. | “The worker can follow a Hindi walkthrough. They choose what to enter and consent before each input. No account is required.” |
| 0:32–0:56 | Import synthetic CSV (10 rows). Show source reference, “1 row skipped” for debit C03, malformed row notice for C10, C08 self-transfer needing confirmation. | “The CSV creates drafts from credit rows. The debit is skipped and counted. The malformed row is shown. A self-transfer is not assumed to be income.” |
| 0:56–1:15 | Add two synthetic receipt images. Show R1 linked to C04 as possible duplicate; R2 has no readable date and remains pending. | “Each draft points back to its source. The app flags the matching amount/date pair and leaves the unreadable date blank.” |
| 1:15–1:35 | Begin offline failure path: turn network off, add synthetic Hindi voice entry V1. Show queued/pending status. Restore network and retry once; show same local entry ID and no duplicate row. | “The connection drops. The voice entry stays queued on device. When network returns, the same ID is retried and the entry appears once.” |
| 1:35–2:05 | Review records: provide R2 date Sep 18 and confirm; choose keep both for C04/R1 then explicitly confirm both; confirm V1 and ordinary entries. Show C08 still needs confirmation. | “The worker supplies the missing date, chooses to keep both records, and confirms each. The self-transfer remains out of the total until clarified.” |
| 2:05–2:25 | Edit C05 from ₹750 to ₹700, show it returns to needs confirmation and total changes; explicitly reconfirm. Remove C07 ₹500. | “Editing does not silently confirm. The total updates only after the worker confirms again. The worker can also remove an entry.” |
| 2:25–2:43 | Show September 2026 summary: Recorded total ₹11,650; 9 reviewed; 1 needs confirmation; 0 possible-duplicate entries; breakdown CSV ₹8,200 / receipts ₹2,650 / voice ₹800; category breakdown. Show Hindi explanation from those values. | “The total is calculated in code from confirmed, synced records. The pending self-transfer is listed separately. The language model only phrases these already-computed numbers.” |
| 2:43–2:55 | Show Keep private vs Export. Select a small subset, show explicit export consent and exact label; create sanitized CSV/printable summary. | “The worker may keep this private. Nothing is selected by default. Export happens only after selecting records and consenting.” |
| 2:55–3:00 | Close on label/boundary. | “Worker-reviewed income summary. Not certified proof. No credit score, loan decision, or lender-acceptance promise.” |

## Expected summary in this script

The fixture arithmetic is specified in `PROJECT_SPEC.md`; expected end state is ₹11,650 for September 2026, 9 reviewed entries, 1 needing confirmation (C08), 0 possible-duplicate entries after user resolution. Source totals: CSV ₹8,200, receipts ₹2,650, voice ₹800. Categories: tutoring ₹2,500; delivery ₹3,300; repair ₹4,000; cash work ₹1,200; home-based sale ₹650. These are expected synthetic fixture values, not observed app output.

## Failure path shown

The single failure path is temporary network loss during voice entry, followed by retry with the same client-generated ID. Expected visual path: queued on device → pending status → network restored → idempotent sync → one local entry marked synced. If the live prototype does not behave this way, do not fake the screen; show the actual failure and revise the script/claim.

The other two proposed failures (incomplete extraction and wrong/duplicate entry) appear in the main review journey. D-09 asks the user to confirm that these are the three most likely failures and that offline retry is the chosen failure-video path.

## Recording checklist

- [ ] Video is no longer than three minutes.
- [ ] Shows one complete journey using all three required input types and one failure path.
- [ ] Source links, simulated label, missing date, duplicate decision, and worker confirmation are visible.
- [ ] Summary numbers match synthetic fixture expectations if the app produces them; do not substitute a fabricated screen.
- [ ] Hindi explanation uses only computed totals; no language-quality claim.
- [ ] Export occurs only after user selection and explicit consent; also show Keep private as an available outcome.
- [ ] No keys, real financial records, unsupported user validation, lender acceptance, or impact claims appear.
