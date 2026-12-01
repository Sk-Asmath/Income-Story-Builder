# CodeRelay 5.0 Submission Plan

Submission requirements in this file come from the user-supplied event brief. This is a planning document, not a claim that a deck, Agent Card, video, or public repository exists. Official deck and Agent Card templates, team name, and deadline remain **Ask User** in `PROJECT_SPEC.md`.

## Event and judging context

- Event: CodeRelay 5.0, IIT Bhubaneswar.
- Web2 track: AI for Bharat; Sub-track 03: FinTech & Financial Inclusion; tier: PROTOTYPE.
- Judging: Problem & user fit 20; Pillar depth 25; Exception & failure design 20 (also tie-breaker); Architecture & feasibility 15; User experience 15; Clarity 5; up to 10 prototype bonus.
- Must address at least four of six pillars; Privacy & Consent is compulsory. For each pillar say where it applies in the journey and why the solution fails without it. Name-dropping scores zero.
- Submission must declare problem/users, models and tech stack and why, data source (synthetic/anonymized/open only), and interface.
- Round 1 is free to enter; no paid tools or keys. Use free-tier, open-source, or local models. Never commit keys.
- Not accepted: generic Q&A chatbot, chat-with-PDF, plain RAG, or an app that merely moves an existing form online without redesigning the process.
- “Last user in the line”: worker using a basic phone, weak network, another language, or assisted mode.

## Required deliverables

1. Pitch deck PDF: maximum 10 slides and 10 MB; use official template when supplied (D-03). Required themes: problem and last user; user journey including assisted mode; pillar map; failure drill of the three likeliest failures; architecture and feasibility.
2. One-page Agent Card PDF named `AgentCard_<TeamName>.pdf`; it must agree with the deck. Exact team name and official Agent Card template are Ask User.
3. Demo video, maximum 3 minutes, showing one complete user journey and one failure path. Script: `DEMO_SCRIPT.md`.
4. Public GitHub repository with README.

## Pitch deck outline (draft for official template)

Transfer and adapt this outline to the official template when supplied. Do not claim a template requirement that has not been seen. Keep within 10 slides.

| Slide | Content | Rubric / required evidence |
|---|---|---|
| 1. Product and user | Income Story Builder; irregular-income worker; “last user” lens. State organizer boundary. | Clarity; problem/user fit |
| 2. Problem and task | Explain scattered records and month-end reconstruction as the problem stated in project brief; label need as hypothesis pending validation. | Problem & user fit |
| 3. Journey | Select language, consent, input voice/receipt/CSV, source-linked drafts, review, summary, keep private/export. | User experience; interface |
| 4. Assisted mode and access | Step-by-step Hindi walkthrough; basic-phone PWA and text/voice choices actually in scope. Do not claim TTS unless D-06 resolved in favor. | Inclusive Access; last user |
| 5. Pillar map | Privacy & Consent, Inclusive Access, Low-bandwidth & Offline, Auditability & Human Oversight. For each: journey point, feature, why absent feature makes solution fail. | Pillar depth (25) |
| 6. Failure drill | Three likeliest failures and responses; use only after D-09 confirms/reorders proposed F-1 to F-3. Clearly distinguish simulated behavior. | Exception & failure design (20 and tie-breaker) |
| 7. Architecture | Mobile-first PWA, local queue/store, transient processing boundary, deterministic totals/duplicates, local audit/export. Mark runtime/stack accurately after D-05. | Architecture & feasibility |
| 8. Models, stack, data | Simulated extraction is default and works with no keys; any approved local/open/free-tier provider named only after D-04. Data: synthetic demo only. State why selected stack/model fits only when confirmed. | Required declarations; feasibility |
| 9. Evidence and limits | Show expected synthetic summary and checks actually run; no user validation yet unless later documented. Explicitly state no lender acceptance/credit claim. | Clarity; exception design |
| 10. Prototype and next step | One completed journey, one failure path, repo/demo link if available. No invented cost/load/impact. | Prototype bonus; clarity |

## One-page Agent Card content (draft only)

Transfer these fields to the official template after the user supplies it (D-03). Team name and member names remain Ask User.

- **Project:** Income Story Builder.
- **Team:** `[Ask User: exact team name]`.
- **Track / sub-track / tier:** AI for Bharat / FinTech & Financial Inclusion / PROTOTYPE.
- **Problem and last user:** Worker with irregular income on a basic phone, weak network, or different language; manual reconstruction of scattered records is the brief's problem framing.
- **Solution:** Worker-controlled, offline-capable PWA to organize selected records and produce a reviewed monthly summary.
- **Interface:** Mobile-first PWA; Hindi/English; voice, receipt image, CSV; AI-guided Hindi assisted mode. Spoken prompts remain Ask User unless decided.
- **Model/AI role:** Mandatory deterministic simulated mode with visible “simulated” label. AI may extract draft fields and phrase computed summary; it never confirms, decides eligibility, or computes totals. Name any real provider only after user approval.
- **Data:** Synthetic data only in demo; no real financial records; no keys. No bank/payment connection.
- **Four pillars:** Privacy & Consent; Inclusive Access; Low-bandwidth & Offline; Auditability & Human Oversight; see deck map for journey and failure dependency.
- **Human control:** Worker confirms/removes entries, resolves duplicate candidates, selects export, and can delete data. No admin/human approver.
- **Boundary:** Not a lender or credit tool; no credit scoring, loan matching/advice, eligibility, lender acceptance, verified-income, or fraud-detection claims.
- **Status/evidence:** Prototype status and checks only as actually evidenced at submission time; no user validation is recorded at present.

## Public repository checklist

- [ ] Public GitHub repository created and access verified by team.
- [ ] README explains product boundary, exact setup, run, and test commands; commands work without API keys after stack confirmation (D-05).
- [ ] Mandatory simulated mode is the default and visibly labeled; app starts with no keys.
- [ ] `.gitignore` excludes `.env`, local data, audio/images, exports, caches, and generated secrets as appropriate to the chosen stack.
- [ ] `.env.example` contains variable names and safe blank/example placeholders only; no credentials or realistic secrets.
- [ ] Seed/demo data and tests contain synthetic records only; no real worker/team/customer financial data.
- [ ] No API keys, access tokens, private source data, or provider payloads committed.
- [ ] Stack, model role, data source, and interface are declared accurately.
- [ ] Product does not claim interoperability, lender acceptance, verified income, fraud detection, production readiness, user validation, or impact without evidence.
- [ ] `SUBMISSION.md`/video/deck/Agent Card agree on pillars, failure response, stack, and data.
- [ ] No TrueForge, Daytona, or MCP use is represented.

## Rubric traceability

| Judging dimension | Submission evidence |
|---|---|
| Problem & user fit (20) | Slides 1–3; connect record reconstruction problem to named first user/last-user access needs; validate with worker feedback only if actually conducted. |
| Pillar depth (25) | Slide 5: four chosen pillars with journey point, feature, and failure-without-it explanation; acceptance/test IDs in `PROJECT_SPEC.md`. |
| Exception & failure design (20; tie-breaker) | Slide 6 and demo failure path: missing extraction details, offline/provider failure, wrong/duplicate entry; use confirmed final set after D-09. |
| Architecture & feasibility (15) | Slides 7–8: local data boundary, offline retry, deterministic totals, synthetic data, confirmed stack/provider only. |
| User experience (15) | Slides 3–4 and video: phone-first journey, assisted mode, explicit worker review/private/export choice. |
| Clarity (5) | Boundary and limitation statements; no undefined regulatory/financial claims. |
| Prototype bonus (up to 10) | Runnable demo, public repo, one complete journey plus failure path, only if achieved and shown. |

## Worker validation checklist

Member 4 coordinates these six brief questions. No validation has happened; do not claim otherwise or infer impact.

1. Where do you currently record income from different jobs?
2. Which records are easiest and hardest to retrieve at month end?
3. Would a monthly summary save time for a task you already do? Which task?
4. What information would you refuse to upload or share?
5. Would you use voice, photos, a spreadsheet, or another method?
6. Who, if anyone, would need to trust or accept this summary for it to be useful?

Use consented, anonymized notes. A response that a lender might care about does not mean a lender accepts this export.

## Regulatory context

The supplied project brief cites the Reserve Bank of India (Digital Lending) Directions, 2025, issued 8 May 2025, as context for why income information can be relevant to regulated credit assessment. The Directions apply to specified regulated entities and their digital-lending activities. That context does not establish that this app is a regulated lender/LSP or that anyone must accept its export. The product remains a worker-side organizer and makes no compliance or lender-acceptance claim. [Official RBI Directions](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12848).

## Ask User items affecting submission

Deadline (D-01), team name (D-02), official templates (D-03), stack/model provider declarations (D-04/D-05), and final failure-drill ranking/video path (D-09) remain Ask User. Do not fill names, dates, template layouts, model/vendor terms, or claims by guess.
