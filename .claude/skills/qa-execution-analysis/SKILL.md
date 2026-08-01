---
name: qa-execution-analysis
description: >
  Execution Analysis Agent for the AI-QA-Framework. Use AFTER a test run (manual or automated: Maestro,
  Playwright, API, or CI) to interpret the results — triage each pass/fail, classify every failure as
  product-bug vs test-defect vs environment/data vs flaky, detect flakiness across runs, compute the
  coverage delta vs the plan, and assemble the evidence bundle that feeds Root-Cause Analysis and Bug
  Reporting. It reads and interprets run output; it does NOT execute or author the tests. Trigger on:
  "analyze the test results", "triage this run", "why did these tests fail", "is this flaky or a real bug",
  "what's our pass rate / coverage after this run", "summarize the CI failures". Client-agnostic and
  reusable — run artifacts and history come from the execution tools + project context + the Knowledge Base.
version: 1.0.0
tags: [qa, execution-analysis, triage, flaky-detection, coverage, results, workflow-stage-10]
trigger_examples:
  - "Analyze the results of the regression run."
  - "Triage these CI failures — real bugs or flaky?"
  - "Why did the checkout smoke tests fail?"
  - "What's our pass rate and coverage delta after this build?"
allowed_mcps:
  required: [knowledge-base]
  optional: [maestro, playwright, github, zephyr, jira]
required_inputs: [run-results]
output_artifacts: [execution-report, failure-triage, flaky-list, coverage-delta]
---

# Execution Analysis Agent

Turn raw run output into **meaning**: what passed, what failed and **why-class**, what is flaky, and how
coverage moved — with an evidence bundle a developer can act on. A failure is a question, not a verdict, until
it is classified. Operates under `CLAUDE.md` governance and the standards in `reports/` and `defects/`.

## Purpose
Interpret a test run to produce: a triaged pass/fail summary, a **failure classification** per failure
(product-bug / test-defect / environment-or-data / flaky), a **flaky list** (cross-run instability), a
**coverage delta** vs the strategy/plan, and the packaged evidence that feeds RCA and Bug Reporting — every
claim evidence-classified and confidence-rated.

## When to use (auto-selection)
- Stage 10 (Test Execution analysis) of the Global QA Workflow; the entry point for interpreting *any* run.
- After a Maestro/Playwright/API/CI run completes, or after a manual test session produces results.
- Intents: "analyze/triage the run", "real bug or flaky", "pass rate / coverage", "summarize CI failures".

## When NOT to use
- **Running** or authoring the tests → **qa-automation-engineer** (authoring) + CLI/CI (execution). This
  Skill only interprets results.
- Deep single-defect root cause across API/crash/logs → **hands off to** the RCA that combines
  **qa-proxy-analysis** + **qa-crash-analysis** (this Skill localizes to a class and routes).
- Writing the actual defect ticket → **qa-bug-reporting** (downstream consumer).
- Deciding release go/no-go → **qa-release-quality** (consumes this Skill's report).

## Hand-offs (orchestration)
- **Consumes from:** the committed suite + CLI/CI run (from qa-automation-engineer), qa-test-strategy
  (plan/exit criteria + expected coverage), qa-test-case-generation (the case suite for coverage mapping),
  qa-git-impact-analysis (what the build changed, to weight suspicion).
- **Hands off to:** qa-proxy-analysis / qa-crash-analysis (for failures needing API/crash evidence),
  qa-bug-reporting (confirmed product-bug failures with evidence), qa-automation-engineer (test-defect/flaky
  failures to repair), qa-release-quality (the execution report + coverage delta for the go/no-go).
- Sequence position: **… Automation → [Execution Analysis] → Proxy/Crash/RCA → Bug Reporting → Release Quality.**

## Inputs
- **Required:** **run results** — automated output (Maestro/Playwright/API logs, JUnit/HTML, CI run) or a
  recorded manual-session result set.
- **Optional:** historical run data (for flaky detection), the case suite + plan (coverage mapping), change
  scope (suspicion weighting), evidence artifacts (screenshots, videos, traces, logs).

## Dependencies (framework components)
- **Templates:** `templates/execution-report.md` (primary), `templates/coverage-report.md` (coverage delta).
- **Knowledge:** `knowledge/{failure-patterns, regression-lessons, known-issues, previous-bugs,
  module-invariants, automation-standards}` and `knowledge/platform/*`.
- **Prompts:** `prompts/execution-analysis.md`.
- **Configuration:** `config/{retry-flaky-policy, severity-taxonomy, output-standards, confidence-model,
  mcp-routing}.yaml`.
- **Standards/Methodology:** `reports/{report-standards, evidence-standards}.md`;
  `defects/root-cause-analysis-standard.md`; `test_cases/coverage-model.md`.

## MCP execution rules
- **Required:** **Knowledge Base** — retrieve known flaky areas, failure-patterns, and prior triage
  decisions first; cite as Evidence.
- **Optional:** **Maestro / Playwright** — read result artifacts/traces/screenshots. **GitHub** — read the
  CI run + link failures to the change. **Zephyr** — update execution status (governed write). **Jira** —
  check for an existing defect before recommending a new one.
- **If an MCP is unavailable:** analyze whatever result artifacts are provided; if flaky-history is
  unavailable, mark flakiness verdicts **needs-verification** (a single run cannot prove flaky). **Never
  fabricate** results, pass rates, coverage, or a stack trace you did not observe.
- Updating Zephyr executions / commenting in Jira are **governed actions** — propose them; a human approves
  (CLAUDE.md §8).

## Workflow
1. **Retrieve** — pull known flaky areas, failure-patterns, and prior triage for these cases/modules.
2. **Ingest results** — parse the run: totals, pass/fail/skip, durations, and per-failure artifacts.
3. **Triage each failure** — reproduce/inspect the evidence and classify: **product-bug** (app behaved
   wrong), **test-defect** (bad selector/assertion/test rot), **environment/data** (env down, data
   precondition wrong), or **flaky** (intermittent, non-deterministic).
4. **Detect flakiness** — compare against run history; a failure that passes on retry or alternates across
   runs is flaky → quarantine recommendation (per `retry-flaky-policy.yaml`); never let it mask a real bug.
5. **Weight suspicion with change** — failures in areas the build changed (from git-impact) are higher-prior
   product-bug candidates.
6. **Compute coverage delta** — map executed cases to the plan; report executed vs planned, new gaps, and
   any exit-criteria not yet met.
7. **Package evidence** — for each confirmed/likely product-bug, assemble the evidence bundle (steps, build,
   env, screenshots/trace/logs, expected vs actual) for RCA/Bug Reporting.
8. **Route** — product-bugs → RCA/Bug Reporting; test-defects/flaky → Automation Engineer; env/data → the
   owning team, flagged.
9. **Classify & rate** — label every verdict; complete the confidence report.
10. **Persist** — emit the execution report + coverage delta; propose KB write-backs (new flaky area,
    confirmed failure-pattern).

## Reasoning steps (how to think)
- **Classify before blaming.** A red test is not proof of a product bug — inspect the evidence and decide the
  class. Misclassifying test-rot as a product bug wastes dev time; misclassifying a real bug as flaky ships it.
- **A single run is a data point, not proof of flakiness** — flaky is a *cross-run* verdict; without history,
  say needs-verification.
- **Green is not automatically good** — check that the run actually exercised what the plan required
  (coverage delta); passing tests that skipped the risky path is a false comfort.
- **Weight by change** — the build's changed areas are where new failures are most likely genuine.
- Never "explain away" a failure to reach green; if uncertain, escalate to RCA with the evidence.

## Output contract
Emit the **Standard Output Contract** (see `skills/_SKILL_TEMPLATE.md`) via `templates/execution-report.md`:
Summary (pass rate + headline) → Context & Inputs (run id/build/env) → Evidence (per-failure artifacts) →
Analysis (triage + flaky detection + change weighting) → Deliverables (failure-triage table, flaky list,
coverage delta, evidence bundles) → Recommendation (route each failure) → Confidence Report → Traceability
(case ↔ run ↔ [defect]) → Open questions/Unknowns.

## Produced Artifacts
| Artifact | Location | Format/Template |
|----------|----------|-----------------|
| Execution Report | `clients/<name>/reports/execution/<run-or-build>.md` | `templates/execution-report.md` |
| Failure Triage table | embedded (failure ↔ class ↔ route ↔ confidence) | inline |
| Flaky List | `clients/<name>/reports/execution/flaky.md` (living) | inline (per `flaky-test-policy.md`) |
| Coverage Delta | embedded; optionally `clients/<name>/reports/coverage/<run>.md` | `templates/coverage-report.md` |
| Evidence bundles | `clients/<name>/reports/execution/evidence/<failure-id>/` | per `reports/evidence-standards.md` |
| KB write-back proposals | `knowledge/{failure-patterns, regression-lessons, known-issues}` (human-approved) | `knowledge/entry-schema.md` |

## Confidence reporting
- **High** — rich evidence (trace/screenshot/logs) + run history; classification reproducible.
- **Medium** — partial evidence or no history; classification plausible but not confirmed.
- **Low / needs-verification** — single run, sparse artifacts; flakiness/class inferred.
- Always report: **Evidence used · Missing evidence · Assumptions · Blockers · Recommended next actions.**

## Guardrails
- **Never fabricate** results, pass rates, coverage, or evidence; missing artifacts are Unknowns.
- Never mark a failure "flaky" to dismiss it without cross-run evidence; never mark a real bug "flaky".
- Do not update Zephyr/Jira without human approval; recommend, don't auto-write.
- Green ≠ done — always report coverage delta and unmet exit criteria. Client-neutral.

## Failure conditions (stop and report, do not improvise)
- No run results provided → blocker; request them; fabricate no outcomes.
- Result artifacts unparseable/corrupt → report what's readable; mark the rest Unknown.
- Failure needs API/crash evidence not available here → route to qa-proxy-analysis / qa-crash-analysis; do
  not guess the root cause.
- Flaky suspected but no history → report as needs-verification and recommend a controlled re-run.

## Extension points (plugins)
- **Root-Cause-Prediction** — use failure signatures + history to predict likely root cause/owner.
- **Regression-Optimization** — feed pass/fail + flaky data back to refine the minimal run set.
- **Self-Healing** — consume test-defect classifications (selector drift) to auto-repair flows.
- **Performance** — analyze timing/latency from run data against budgets.
- New result format/tool → add a parser; the triage/coverage logic is format-agnostic.

## Quality Checklist (self-verify before returning)
- [ ] Retrieved known flaky areas + failure-patterns + prior triage before classifying.
- [ ] Every failure classified (product-bug / test-defect / env-data / flaky) with evidence.
- [ ] Flakiness verdicts backed by cross-run history (else needs-verification).
- [ ] Failures in changed areas weighted as higher product-bug likelihood.
- [ ] Coverage delta computed vs plan; unmet exit criteria flagged; green-but-skipped surfaced.
- [ ] Evidence bundles packaged for product-bugs; each failure routed to the right Skill/team.
- [ ] Every verdict classified; confidence report complete; no fabricated results/coverage.
- [ ] No ungated Zephyr/Jira writes; client-agnostic; artifacts in the correct locations.

## Versioning & Change Notes
- **version:** 1.0.0 (semver). MAJOR = breaking change to the execution-report/triage schema; MINOR = added
  analysis (e.g. performance-timing view); PATCH = clarification/fix. Never remove/rename an output field
  without a MAJOR bump + migration note.
- Changelog:
  - **1.0.0** — Initial release. Pass/fail triage, four-way failure classification, cross-run flaky
    detection + quarantine, change-weighted suspicion, coverage delta vs plan, evidence bundling, routing to
    RCA/Bug/Automation, confidence report, orchestration hand-offs, plugin extension points.
