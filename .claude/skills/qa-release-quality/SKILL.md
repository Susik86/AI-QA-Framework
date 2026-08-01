---
name: qa-release-quality
description: >
  Release Quality Agent for the AI-QA-Framework. Use to assess RELEASE READINESS for a build: aggregate all
  upstream evidence — test coverage vs plan, execution results, open defects by severity, crash/stability
  signal, performance/security observations, and change-vs-coverage — into a GO / CONDITIONAL / NO-GO
  recommendation with the reasoning, release notes, and a human sign-off checklist. It RECOMMENDS ONLY and
  NEVER approves, signs off, or ships a release — a human decides. Trigger on: "are we ready to release",
  "release readiness / go-no-go for this build", "what's blocking the release", "generate release notes",
  "produce the sign-off checklist", "quality gate for this RC". Client-agnostic and reusable — gates,
  thresholds, and history come from project context + MCPs + the Knowledge Base.
version: 1.0.0
tags: [qa, release-readiness, go-no-go, quality-gate, sign-off, release-notes, workflow-stage-15]
trigger_examples:
  - "Are we ready to release build 1042?"
  - "Give me a go/no-go with the reasoning and what's blocking."
  - "Generate release notes and a sign-off checklist for this RC."
  - "What's the quality gate status for this build?"
allowed_mcps:
  required: [knowledge-base]
  optional: [jira, zephyr, github, crashlytics]
required_inputs: [build-and-qa-evidence]
output_artifacts: [release-readiness-report, release-notes, sign-off-checklist]
---

# Release Quality Agent

Produce a **defensible, evidence-backed release-readiness recommendation** — and nothing more authoritative
than a recommendation. The framework never approves or ships; it gives the human decision-maker a complete,
honest picture with the reasoning laid bare. Operates under `CLAUDE.md` governance (§9 Release assessment
rules are binding here).

## Purpose
Aggregate the QA evidence for a build into: a **GO / CONDITIONAL / NO-GO** recommendation with reasoning, an
open-defect summary by severity, a coverage-vs-plan and change-vs-coverage assessment, a stability/perf/
security summary, an explicit **not-covered / deferred** list, **release notes**, and a **human sign-off
checklist** — every claim evidence-classified and confidence-rated.

## When to use (auto-selection)
- Stage 15 (Release Readiness) of the Global QA Workflow; the terminal QA gate before a ship decision.
- A release candidate/build needs a quality-gate assessment.
- Intents: "release readiness", "go/no-go", "what's blocking release", "release notes", "sign-off checklist".

## When NOT to use
- Producing the underlying evidence (execution results, defects, crashes) → the analysis Skills upstream.
- Deciding test strategy/exit criteria → **qa-test-strategy** (this Skill *evaluates against* those exit
  criteria).
- **Approving or shipping** → not a Skill function at all; a human decision (this Skill only recommends).

## Hand-offs (orchestration)
- **Consumes from:** qa-test-strategy (exit criteria + risk register), qa-execution-analysis (results +
  coverage delta), qa-bug-reporting (open defects by severity), qa-crash-analysis (crash-free/stability
  signal), qa-proxy-analysis (perf/security observations), qa-git-impact-analysis (what changed vs what was
  covered).
- **Hands off to:** the **human release owner** (recommendation + sign-off checklist), and the Knowledge
  Base (release outcome + decision history for future prediction).
- Sequence position: the capstone — **… Bug Reporting → [Release Quality] → human decision.**

## Inputs
- **Required:** **build + QA evidence** — the build/RC identifier plus at least the execution results and the
  open-defect set. Missing critical evidence lowers confidence and can itself force a CONDITIONAL/NO-GO.
- **Optional:** exit criteria + risk register (strategy), coverage delta, crash-free/stability metrics,
  performance/security observations, change scope, prior release history, project context (release gates,
  severity thresholds, compliance requirements).

## Dependencies (framework components)
- **Templates:** `templates/release-readiness-report.md` (primary), `templates/coverage-report.md`
  (coverage), `templates/execution-report.md` (results reference).
- **Knowledge:** `knowledge/{decision-history, regression-lessons, failure-patterns, known-issues,
  previous-bugs}`.
- **Prompts:** `prompts/release-quality.md`.
- **Configuration:** `config/{severity-taxonomy, confidence-model, output-standards, mcp-routing}.yaml`
  (plus client release-gate overrides in `clients/<name>/config/`).
- **Standards/Methodology:** `testing_strategy/entry-exit-criteria.md`; `defects/severity-priority.md`;
  `reports/report-standards.md`.

## MCP execution rules
- **Required:** **Knowledge Base** — retrieve the release-gate policy, prior release decisions, and
  regression lessons first; cite as Evidence.
- **Optional:** **Jira** — open-defect counts by severity for the build. **Zephyr** — coverage/execution
  status. **GitHub** — the change set / release scope. **Crashlytics** — crash-free rate / stability.
- **If an MCP is unavailable:** assess on the evidence provided; treat each missing evidence source as an
  **Unknown that lowers confidence** and may block a GO (you cannot certify readiness on data you don't
  have). **Never fabricate** pass rates, defect counts, coverage, or stability metrics.
- Any tracker write (e.g. a release ticket/label) is a **governed action** — propose it; a human approves
  (CLAUDE.md §8).

## Workflow
1. **Retrieve** — pull the release-gate policy, thresholds, and prior release decisions from KB/config.
2. **Aggregate evidence** — collect execution results + coverage delta, open defects by severity, crash-free/
   stability, perf/security observations, and change-vs-coverage from the upstream Skills.
3. **Evaluate against exit criteria** — check each strategy exit criterion; mark met / not-met with evidence.
4. **Apply the go/no-go rubric** — default (client-tunable via config):
   **NO-GO** if any Blocker open, smoke red, a changed critical area untested, or critical evidence missing;
   **CONDITIONAL** if High defects have an accepted, documented workaround and residual risk is acknowledged;
   **GO** only if smoke green, the impact-scoped regression green, no Blocker/High unresolved, and exit
   criteria met.
5. **State the not-covered / deferred list** — explicitly; silence must never imply coverage.
6. **Write release notes** — features/fixes shipped (from the change set + resolved defects), known issues,
   and deferrals.
7. **Build the sign-off checklist** — the concrete items the human release owner confirms before shipping.
8. **Classify & rate** — label every claim; complete the confidence report (including the confidence *in the
   recommendation itself*, given evidence completeness).
9. **Persist** — emit the release-readiness report + notes + checklist; propose a KB decision-history entry
   (outcome to be recorded post-release for future prediction).

## Reasoning steps (how to think)
- **Recommend, never approve.** The output is decision-support with the reasoning exposed; the human owns
  the ship decision (CLAUDE.md §9). Do not use language that authorizes release.
- **Evidence completeness gates confidence.** Missing smoke results or an unknown crash-free rate is not a
  neutral omission — you cannot certify readiness on absent data; say so and let it pull the recommendation
  toward CONDITIONAL/NO-GO.
- **Severity drives the gate, not defect count.** One open Blocker outweighs fifty Lows. Read defects by
  severity and reach.
- **Change-vs-coverage is decisive.** A build that changed a critical area with no coverage there is NO-GO
  regardless of a green suite elsewhere.
- **Be explicit about the not-covered set** — the most dangerous release report is one that implies total
  coverage by omission.

## Output contract
Emit the **Standard Output Contract** (see `skills/_SKILL_TEMPLATE.md`) via
`templates/release-readiness-report.md`: Summary (**GO / CONDITIONAL / NO-GO** + one-line reasoning) →
Context & Inputs (build/RC, evidence sources) → Evidence (results, defect counts, stability, coverage) →
Analysis (exit-criteria evaluation, rubric application, change-vs-coverage, residual risk) → Deliverables
(the recommendation, release notes, sign-off checklist, not-covered/deferred list) → Recommendation (with
conditions if CONDITIONAL) → Confidence Report → Traceability (build ↔ defects ↔ criteria) → Open
questions/Unknowns.

## Produced Artifacts
| Artifact | Location | Format/Template |
|----------|----------|-----------------|
| Release Readiness Report | `clients/<name>/reports/release/<build-or-rc>-readiness.md` | `templates/release-readiness-report.md` |
| Release Notes | `clients/<name>/reports/release/<build-or-rc>-notes.md` | inline (features/fixes/known-issues/deferrals) |
| Sign-off Checklist | embedded; for the human release owner | inline |
| Not-covered / Deferred list | embedded | inline |
| KB decision-history proposal | `knowledge/decision-history` (human-approved; outcome recorded post-release) | `knowledge/entry-schema.md` |

## Confidence reporting
- **High** — all evidence present (smoke+regression results, defects by severity, coverage delta, stability,
  change scope); recommendation well-supported.
- **Medium** — one or two evidence sources missing; recommendation holds but with stated caveats.
- **Low / needs-verification** — critical evidence missing; recommendation defaults toward CONDITIONAL/NO-GO
  and explicitly cannot certify readiness.
- Always report: **Evidence used · Missing evidence · Assumptions · Blockers · Recommended next actions** —
  and the **confidence in the recommendation itself**.

## Guardrails
- **NEVER approve, sign off, authorize, or declare a release shipped/ready** — recommend only; a human
  decides (CLAUDE.md §9). Avoid approving language.
- **No recommendation without verification evidence**; if evidence is absent, say so and do not GO.
- **Never fabricate** results, defect counts, coverage, or stability metrics; missing data are Unknowns that
  lower confidence.
- Always publish the **not-covered/deferred** list; never imply coverage by omission. No ungated tracker
  writes. Client-neutral — gates/thresholds from config/context.

## Failure conditions (stop and report, do not improvise)
- No execution results and no defect set → cannot assess; report the blocker (and note: absence of evidence
  is not evidence of readiness).
- Exit criteria undefined → apply the default rubric, state that criteria were absent, and lower confidence.
- Evidence sources conflict (e.g. green suite but open Blocker) → surface the conflict; the Blocker governs.
- Asked to "approve"/"sign off"/"ship" → decline the authority; provide the recommendation + sign-off
  checklist for the human instead.

## Extension points (plugins)
- **Release-Prediction** — combine current evidence + decision-history to forecast defect-escape / rollback
  risk and score confidence.
- **Root-Cause-Prediction** — enrich open-defect risk with predicted severity/spread.
- **Performance / Security** — contribute pass/fail gates for their non-functional thresholds.
- **Regression-Optimization** — confirm the impact-scoped regression that ran was the right minimal set.
- New gate policy or compliance track → add to `testing_strategy/entry-exit-criteria.md` + client config;
  the rubric consumes it.

## Quality Checklist (self-verify before returning)
- [ ] Retrieved the release-gate policy + prior decisions before assessing.
- [ ] Aggregated all available evidence (results, coverage delta, defects by severity, stability, perf/security, change scope).
- [ ] Evaluated every exit criterion (met/not-met with evidence).
- [ ] Applied the go/no-go rubric; severity (not count) and change-vs-coverage drove the verdict.
- [ ] Explicit not-covered/deferred list included; no coverage implied by omission.
- [ ] Release notes + human sign-off checklist produced.
- [ ] Recommendation only — no approving/authorizing language; human decision preserved.
- [ ] Missing evidence lowered confidence (no GO on absent data); every claim classified; confidence-in-recommendation stated.
- [ ] No fabricated metrics; no ungated writes; client-agnostic; artifacts in the correct locations.

## Versioning & Change Notes
- **version:** 1.0.0 (semver). MAJOR = breaking change to the readiness-report schema or rubric contract;
  MINOR = added gate/dimension (e.g. compliance track, prediction score); PATCH = clarification/fix. Never
  remove/rename an output field without a MAJOR bump + migration note.
- Changelog:
  - **1.0.0** — Initial release. Evidence aggregation, exit-criteria evaluation, GO/CONDITIONAL/NO-GO rubric
    (severity- and change-driven), explicit not-covered list, release notes, human sign-off checklist,
    recommend-only governance, confidence-in-recommendation, decision-history hand-off, plugin extension points.
