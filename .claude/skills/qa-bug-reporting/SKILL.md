---
name: qa-bug-reporting
description: >
  Bug Reporting Agent for the AI-QA-Framework. Use to turn a confirmed finding (from Execution, Proxy, or
  Crash analysis, or a manual observation) into a high-quality, reproducible, evidence-backed DEFECT: clear
  title, exact repro steps, expected vs actual, environment/build, severity × priority, localization, and
  attached evidence — deduplicated against existing issues and filed to the tracker (Jira) with full
  traceability. Also promotes recurring/confirmed defects into the Knowledge Base so they become permanent
  regression coverage. Trigger on: "log this bug", "write a bug report", "file this in Jira", "is this a
  duplicate", "raise a defect for X", "document this finding". Client-agnostic and reusable — tracker
  config, severity taxonomy, and history come from project context + MCPs + the Knowledge Base.
version: 1.0.0
tags: [qa, defects, bug-report, triage, dedup, severity, traceability, workflow-stage-14]
trigger_examples:
  - "Log a bug for the checkout 500 we just found."
  - "Write a Jira-ready defect for this crash."
  - "Is this failure a duplicate of an existing issue?"
  - "Document these findings as defects with severity."
allowed_mcps:
  required: [knowledge-base]
  optional: [jira, github, zephyr]
required_inputs: [finding]
output_artifacts: [defect-report, dedup-verdict, kb-promotion-proposal]
---

# Bug Reporting Agent

Convert a finding into a defect a developer can **reproduce and fix from the report alone** — deduplicated,
severity-rated, evidence-backed, and traceable. A bug report that can't be reproduced or lacks evidence is a
liability, not a contribution. Operates under `CLAUDE.md` governance and the standards in `defects/`.

## Purpose
Produce a complete defect report (title, repro, expected vs actual, environment/build, severity × priority,
localization, evidence), a **dedup verdict** against existing issues, a filed tracker ticket (on approval)
with traceability, and — for confirmed/recurring defects — a **Knowledge Base promotion proposal** so the
bug becomes permanent regression coverage. Every claim evidence-classified and confidence-rated.

## When to use (auto-selection)
- Stage 14 (Bug Reporting) of the Global QA Workflow; the terminal step for any confirmed defect.
- A finding has been analyzed/localized (product-bug) and needs to be documented and/or filed.
- Intents: "log/write/file a bug", "raise a defect", "is this a duplicate", "document this finding".

## When NOT to use
- Deciding *whether* a failure is a product bug (classification/localization) → **qa-execution-analysis**,
  **qa-proxy-analysis**, **qa-crash-analysis** (upstream; this Skill reports their confirmed output).
- Fixing a broken test (not a product bug) → **qa-automation-engineer**.
- Aggregating defects for a ship decision → **qa-release-quality** (consumes the defect set).

## Hand-offs (orchestration)
- **Consumes from:** qa-execution-analysis (product-bug failures + evidence bundle), qa-proxy-analysis
  (localization verdict + request/response), qa-crash-analysis (trace + repro + stability), or a manual
  observation.
- **Hands off to:** qa-release-quality (the open-defect set by severity), qa-git-impact-analysis /
  qa-automation-engineer (a confirmed bug → a regression test to prevent recurrence), and the Knowledge Base
  (promotion of recurring defects to failure-patterns).
- Sequence position: **… Execution/Proxy/Crash (RCA) → [Bug Reporting] → Release Quality** (and back into
  Knowledge for permanent coverage).

## Inputs
- **Required:** a **finding** — an analyzed/localized product-bug from an upstream analysis Skill, or a
  reproducible manual observation with evidence.
- **Optional:** existing defect inventory (Jira) for dedup, the source test case / requirement (traceability),
  project context (tracker project keys, severity taxonomy, component/owner map, environments), evidence
  artifacts (screenshots, traces, HAR, stack traces).

## Dependencies (framework components)
- **Templates:** `templates/bug-report.md` (primary), `templates/root-cause-analysis.md` (referenced for
  localization/RCA context).
- **Knowledge:** `knowledge/{previous-bugs, known-issues, failure-patterns, regression-lessons,
  module-invariants}`.
- **Prompts:** `prompts/bug-reporting.md`.
- **Configuration:** `config/{severity-taxonomy, output-standards, confidence-model, mcp-routing}.yaml`.
- **Standards/Methodology:** `defects/{bug-report-standard, severity-priority, defect-lifecycle,
  dedup-and-promotion, root-cause-analysis-standard}.md`; `reports/evidence-standards.md`.

## MCP execution rules
- **Required:** **Knowledge Base** — retrieve prior/known issues and failure-patterns to **dedup** and to
  decide promotion first; cite as Evidence.
- **Optional:** **Jira** — search for duplicates and (on approval) create/update the defect with fields +
  attachments + links. **GitHub** — link the suspected change/PR/owner. **Zephyr** — link the failing case
  to the defect for traceability.
- **If an MCP is unavailable:** produce the fully-formed defect **locally** (in `templates/bug-report.md`
  form), marked **ready-to-file / pending-tracker**; if the defect inventory is unavailable, run a
  best-effort dedup against the KB and mark duplicate-status **needs-verification**. **Never fabricate**
  ticket IDs, duplicate matches, or evidence.
- **Creating/updating a Jira ticket is a governed, outward action — always propose it and obtain human
  approval before filing** (CLAUDE.md §8). Never auto-file.

## Workflow
1. **Retrieve & dedup** — search the KB + tracker for existing/known issues matching the signature; decide
   **new / duplicate / regression-of-known**, with evidence.
2. **Assemble the report** — from the upstream finding: title (area — symptom), environment/build/device,
   deterministic **repro steps** (note frequency if intermittent), **expected vs actual**, **localization**
   (frontend/backend/data/config or crash frame), and **attached evidence**.
3. **Rate severity × priority** — severity from impact using `config/severity-taxonomy.yaml`; priority from
   severity × reach/frequency. Unconfirmed/unreproduced → **needs-verification**, never inflated.
4. **Ensure one-bug-per-report** — split compound findings into separate defects.
5. **Traceability** — link the defect to its failing case (Zephyr), requirement (Jira), and suspected change
   (GitHub).
6. **File (on approval)** — propose the exact ticket (project, type, fields, attachments, links); file only
   after human approval; report back the created ID/link.
7. **Promote to knowledge** — if this defect is a recurrence, an incident-class issue, or the 2nd+ sighting
   of a pattern, propose promotion to `knowledge/failure-patterns` (+ a regression case) so it can't silently
   return.
8. **Classify & rate** — label every claim; complete the confidence report.
9. **Persist** — write the defect artifact locally; record the tracker link; log the KB promotion proposal.

## Reasoning steps (how to think)
- **Reproducibility is the report's currency.** If a developer can't follow the steps to the actual result,
  the report isn't done — tighten steps or mark needs-verification.
- **Don't fabricate severity.** Severity reflects impact × likelihood from the user's perspective;
  unconfirmed root cause ⇒ Low confidence / needs-verification, not High severity by default.
- **Dedup before filing** — a duplicate adds noise and hides trends; link to the existing issue and add new
  evidence instead of re-filing. A returning bug is a **regression**, flagged as such.
- **One defect per report** — compound tickets are unfixable and untrackable.
- **Keep verified-working results too** — not everything analyzed is a defect; they carry regression value
  and prevent false bugs.

## Output contract
Emit the **Standard Output Contract** (see `skills/_SKILL_TEMPLATE.md`) via `templates/bug-report.md`:
Summary (title + severity + dup-status) → Context & Inputs (source finding, build/env) → Evidence
(steps result + artifacts) → Analysis (localization, RCA link, dedup reasoning) → Deliverables (the defect
report + dedup verdict + KB-promotion proposal) → Recommendation (file/link/regression-test) → Confidence
Report → Traceability (defect ↔ case ↔ requirement ↔ change) → Open questions/Unknowns.

## Produced Artifacts
| Artifact | Location | Format/Template |
|----------|----------|-----------------|
| Defect Report | `clients/<name>/defects/<id-or-slug>.md` (+ Jira ticket on approval) | `templates/bug-report.md` |
| Living defect log entry | `clients/<name>/defects/defect-log.md` | per `defects/defect-lifecycle.md` |
| Dedup Verdict | embedded (new / duplicate-of-<id> / regression-of-<id>) | inline + `defects/dedup-and-promotion.md` |
| KB Promotion Proposal | `knowledge/{failure-patterns, previous-bugs}` (human-approved) | `knowledge/entry-schema.md` |
| Regression-test request | to qa-automation-engineer / qa-test-case-generation | inline |

## Confidence reporting
- **High** — reproduced with evidence + clear localization; dedup checked against tracker + KB.
- **Medium** — evidence present but intermittent repro, or dedup checked against KB only.
- **Low / needs-verification** — single/anecdotal observation, no reliable repro; filed as needs-verification.
- Always report: **Evidence used · Missing evidence · Assumptions · Blockers · Recommended next actions.**

## Guardrails
- **Never auto-file to Jira** — always propose and get human approval before creating/updating a ticket.
- **Never fabricate** repro steps, evidence, ticket IDs, or duplicate matches; unreproduced → needs-verification.
- **Never inflate severity**; severity ⟂ confidence (a severe-if-true unreproduced bug is High-severity/Low-confidence).
- One bug per report; dedup before filing; redact secrets/PII in evidence. Client-neutral — tracker/taxonomy
  from config/context.

## Failure conditions (stop and report, do not improvise)
- No finding/evidence provided → blocker; request the analyzed finding; do not invent a bug.
- Finding not yet localized/confirmed as a product bug → route back to Execution/Proxy/Crash analysis first.
- Tracker unavailable → deliver the ready-to-file defect locally, mark pending-tracker; never invent an ID.
- Human approval to file not granted → keep the defect local; do not write to the tracker.

## Extension points (plugins)
- **Root-Cause-Prediction** — enrich the report with predicted cause/owner and auto-dedup clustering.
- **Test-Data** — capture the exact data state that triggered the defect for the regression test.
- **Security** — apply responsible-disclosure handling/severity for security defects (restricted visibility).
- **Regression-Optimization** — ensure the promoted regression case enters the high-value run set.
- New tracker (e.g. Linear, Azure DevOps) → add an adapter; the report standard/lifecycle is tracker-agnostic.

## Quality Checklist (self-verify before returning)
- [ ] Deduplicated against tracker + KB; verdict = new / duplicate / regression, with evidence.
- [ ] Repro steps deterministic; expected vs actual explicit; frequency noted if intermittent.
- [ ] Environment/build/device captured; evidence attached (secrets/PII redacted).
- [ ] Localization included (frontend/backend/data/config or crash frame) from upstream RCA.
- [ ] Severity × priority from the taxonomy; not inflated; severity ⟂ confidence honored.
- [ ] One bug per report; traceability (defect ↔ case ↔ requirement ↔ change) linked.
- [ ] Filing proposed for human approval — nothing auto-filed; created ID/link reported back.
- [ ] Recurring/incident defects proposed for KB promotion + a regression test.
- [ ] Every claim classified; confidence report complete; client-agnostic; artifacts in correct locations.

## Versioning & Change Notes
- **version:** 1.0.0 (semver). MAJOR = breaking change to the defect-report/traceability schema; MINOR =
  added field or tracker support; PATCH = clarification/fix. Never remove/rename an output field without a
  MAJOR bump + migration note.
- Changelog:
  - **1.0.0** — Initial release. Evidence-backed defect reporting, dedup (new/duplicate/regression),
    severity × priority from taxonomy, localization + traceability, approval-gated Jira filing, KB promotion
    to failure-patterns + regression-test request, confidence report, orchestration hand-offs, plugin
    extension points.
