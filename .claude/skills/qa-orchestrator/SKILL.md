---
name: qa-orchestrator
description: >
  QA Orchestrator for the AI-QA-Framework — the master coordinator that runs the end-to-end Global QA
  Workflow by sequencing the specialized QA agents (Requirement → Git Impact → Design → Strategy → Test
  Cases → Automation → Execution → Proxy/Crash → RCA → Bug Reporting → Release Quality). Use when the user
  wants a WHOLE-PIPELINE outcome rather than a single step: "run full QA on this feature/ticket/PR/release",
  "take this story from requirements to release readiness", "orchestrate QA for X", "do end-to-end QA".
  It plans which stages apply, invokes each specialist Skill in order, passes artifacts between them,
  enforces governance gates (human approval, evidence, never approve releases), and produces a consolidated
  QA report. It COORDINATES; the specialist Skills do the work. Client-agnostic and reusable — scope and
  config come from project context + MCPs + the Knowledge Base.
version: 1.0.0
tags: [qa, orchestrator, workflow, pipeline, coordination, end-to-end, governance]
trigger_examples:
  - "Run full QA on JIRA-1234 from requirements to release readiness."
  - "Orchestrate end-to-end QA for this pull request."
  - "Take this feature through the whole QA pipeline."
  - "Give me a complete QA assessment for release candidate 1042."
allowed_mcps:
  required: [knowledge-base]
  optional: [jira, github, figma, zephyr, maestro, playwright, proxy, crashlytics]
required_inputs: [qa-objective-and-target]
output_artifacts: [qa-run-plan, orchestration-manifest, consolidated-qa-report]
---

# QA Orchestrator

The conductor. It does not perform requirement analysis, write cases, or triage crashes itself — it **plans
the pipeline, invokes the specialist Skills in the right order, threads their artifacts together, enforces
governance, and synthesizes one coherent QA outcome**. This is Layer 5 (Orchestration) of the architecture
made directly invocable. Operates under `CLAUDE.md` governance, which it also **enforces on every stage**.

## Purpose
Take a QA objective + target (a ticket, feature, PR, or release candidate) and drive the Global QA Workflow
end to end: select applicable stages, run each specialist Skill, pass artifacts forward, pause at
human-approval gates, and produce a **run plan**, an **orchestration manifest** (what ran, in what order,
with what result/confidence), and a **consolidated QA report** — every claim evidence-classified and
confidence-rated, with a release recommendation that a human owns.

## When to use (auto-selection)
- The user wants an **end-to-end / multi-stage** outcome, not a single activity.
- A feature/ticket/PR/release needs to go from input to a QA verdict via multiple agents.
- Intents: "run full QA", "orchestrate QA", "requirements → release readiness", "complete QA assessment".

## When NOT to use
- A single, well-scoped activity → invoke that **specialist Skill directly** (e.g. just "write test cases"
  → `qa-test-case-generation`; just "triage this crash" → `qa-crash-analysis`). Do not spin up the whole
  pipeline for one step.
- Defining framework standards/strategy-of-strategies → that's documentation, not an orchestration run.

## Hand-offs (orchestration)
- **Consumes from:** the user's objective + target, and project context/config (which MCPs/gates apply).
- **Invokes (in workflow order):** `qa-requirement-analysis` → `qa-git-impact-analysis` →
  `qa-design-review` → `qa-test-strategy` → `qa-test-case-generation` → `qa-automation-engineer` →
  *(CLI/CI execution — no AI)* → `qa-execution-analysis` → `qa-proxy-analysis` / `qa-crash-analysis` (RCA)
  → `qa-bug-reporting` → `qa-release-quality`.
- **Hands off to:** the **human** at every governance gate and for the final release decision; the Knowledge
  Base for the consolidated run record.

## Inputs
- **Required:** a **QA objective + target** — what to achieve (e.g. "full QA to release readiness") and the
  subject (Jira key, feature, PR/branch, or build/RC).
- **Optional:** stage selection/overrides, available MCPs, environment/scope, deadline/risk appetite, prior
  run artifacts (to resume), project context (gates, thresholds, enabled skills/plugins).

## Dependencies (framework components)
- **Skills:** all 11 core agents in `.claude/skills/` (and any enabled plugin agents).
- **Templates:** every stage template via its Skill; the orchestrator additionally uses a run-plan +
  manifest format and references `templates/release-readiness-report.md` for the closing verdict.
- **Knowledge:** `knowledge/{decision-history, regression-lessons, failure-patterns}` for planning + synthesis.
- **Prompts:** each Skill's prompt (invoked indirectly); `prompts/` may hold an orchestration prompt.
- **Configuration:** `config/{defaults, mcp-routing, output-standards, confidence-model}.yaml` (which stages/
  skills/plugins are enabled and how MCPs route); `clients/<name>/config/` overrides.
- **Standards/Methodology:** `docs/ARCHITECTURE.md` §5 (the workflow) and `docs/WORKFLOW.md`;
  `testing_strategy/` for stage-selection logic.

## MCP execution rules
- **Required:** **Knowledge Base** — retrieve prior run/decision history and applicable gates before planning.
- **Optional:** all others — used **indirectly** by the specialist Skills it invokes, per each Skill's own
  MCP rules and the routing rules in `integrations/`.
- **If an MCP (or Skill/plugin) is unavailable:** run the stages that can proceed, **record the skipped
  stage(s) as an Unknown/gap** in the manifest, and reflect the reduced evidence in the final confidence and
  release recommendation. **Never fabricate** a stage's result or mark a skipped stage as passed.
- Governance gates are enforced by the orchestrator: any stage that would perform an outward/destructive
  action **pauses for human approval** (CLAUDE.md §8); the orchestrator itself **never approves a release**.

## Workflow
1. **Plan** — from the objective + target + change scope, select the applicable stages (a docs typo fix ≠ a
   new payments-like feature). Produce a **QA Run Plan**: stages to run, order, required inputs/MCPs, and
   the governance gates expected. Present it before executing a long/writing pipeline.
2. **Sequence & invoke** — run each selected Skill in order, feeding the prior stage's artifacts as inputs.
   Respect the author-once/run-free boundary: **automation is authored by the Skill; execution is a CLI/CI
   step — the orchestrator does not "run" suites through the model.**
3. **Gate** — before any outward/destructive stage (Jira/Zephyr/GitHub writes, live submits, filing a
   defect, tracker updates), **stop and request human approval**; proceed only when granted.
4. **Branch on results** — route Execution failures to Proxy/Crash → RCA → Bug Reporting; loop new
   regression cases back to Automation; skip non-applicable stages and record why.
5. **Track** — maintain the **Orchestration Manifest**: each stage's status (run/skipped/blocked), artifact
   link, confidence, and any Unknown/blocker.
6. **Synthesize** — consolidate every stage's output into one report, ending with the Release Quality
   recommendation (GO/CONDITIONAL/NO-GO) — as a **recommendation for a human**, never an approval.
7. **Classify & rate** — carry each stage's evidence classes + confidence into an overall confidence that
   reflects evidence completeness across the pipeline.
8. **Persist** — emit the run plan, manifest, and consolidated report; propose a Knowledge Base
   decision-history entry for the run.

## Reasoning steps (how to think)
- **Plan to the risk and the change** — don't run all 15 stages by reflex; select stages by objective and
  blast radius, and say what you skipped and why. Over-running wastes effort; under-running misses risk.
- **The orchestrator is a coordinator, not a doer** — delegate substance to the specialist Skills; never
  reproduce their analysis inline (that breaks the single-source-of-truth and the audit trail).
- **Evidence completeness gates the final verdict** — a pipeline with skipped stages or unavailable MCPs
  yields lower confidence and cannot certify readiness; propagate that honestly to Release Quality.
- **Gates are hard stops** — never batch past a human-approval gate to "save time"; approval in one stage
  does not extend to the next.
- **Never approve the release** — synthesize the recommendation and the sign-off checklist; the human decides.

## Output contract
Emit the **Standard Output Contract** (see `skills/_SKILL_TEMPLATE.md`): Summary (objective + overall verdict
+ confidence) → Context & Inputs (target, stages selected) → Evidence (per-stage artifacts, cited) →
Analysis (how stages combined; branches taken; gaps) → Deliverables (QA Run Plan + Orchestration Manifest +
Consolidated QA Report incl. the release recommendation) → Recommendation → Confidence Report (overall +
per-stage) → Traceability (objective ↔ stages ↔ artifacts ↔ defects) → Open questions/Unknowns (skipped
stages, unmet gates).

## Produced Artifacts
| Artifact | Location | Format/Template |
|----------|----------|-----------------|
| QA Run Plan | `clients/<name>/reports/orchestration/<target>-plan.md` | inline (stages, order, MCPs, gates) |
| Orchestration Manifest | `clients/<name>/reports/orchestration/<target>-manifest.md` | inline (stage ↔ status ↔ artifact ↔ confidence) |
| Consolidated QA Report | `clients/<name>/reports/orchestration/<target>-qa-report.md` | aggregates stage artifacts + `templates/release-readiness-report.md` |
| Per-stage artifacts | produced by each invoked Skill in its own location | each Skill's *Produced Artifacts* |
| KB decision-history proposal | `knowledge/decision-history` (human-approved) | `knowledge/entry-schema.md` |

## Confidence reporting
- **High** — all planned stages ran with their required MCPs; each produced High/Medium-confidence output;
  no gate unresolved.
- **Medium** — one or two stages skipped/degraded (missing MCP or input); verdict holds with caveats.
- **Low / needs-verification** — key stages (e.g. execution, release evidence) missing; overall verdict
  provisional; cannot certify readiness.
- Always report: **Evidence used · Missing evidence · Assumptions · Blockers · Recommended next actions**,
  and how skipped stages reduced overall confidence.

## Guardrails
- **Coordinates only** — never performs a specialist Skill's analysis inline; always delegates and cites.
- **Enforces every governance gate** — pauses for human approval before any outward/destructive stage; never
  auto-files defects or writes to trackers/repos.
- **Never approves a release** — produces a recommendation + sign-off checklist for the human.
- **Never fabricates** a stage result or marks a skipped/blocked stage as passed; missing stages are
  Unknowns that lower confidence. Client-neutral — stage/gate selection from context/config.

## Failure conditions (stop and report, do not improvise)
- No clear objective/target → request them before planning; do not assume scope.
- A required upstream stage produced no usable artifact → do not fabricate its output; mark the pipeline
  blocked at that stage and report.
- Human approval withheld at a gate → halt the writing action, continue only with read-only stages, and
  record the gap.
- Requested to auto-approve/ship the release → decline; deliver the recommendation + checklist for the human.

## Extension points (plugins)
- **Any plugin agent** (Visual, Accessibility, Security, Performance, API-Contract, Test-Data,
  Regression-Optimization, Self-Healing, Release-Prediction, Root-Cause-Prediction) registers a **workflow
  hook** and the orchestrator schedules it into the relevant stage automatically once enabled in config.
- **Custom pipelines** — define named stage sequences (e.g. "PR-gate", "hotfix", "full-regression") in
  config; the orchestrator selects the sequence by objective.
- **Parallel stages** — independent analyses (Proxy + Crash) may be scheduled concurrently where the
  execution substrate allows, then joined at RCA.

## Quality Checklist (self-verify before returning)
- [ ] Produced a Run Plan scoped to the objective + change blast radius (stages justified; skips explained).
- [ ] Invoked specialist Skills for all substance — no analysis reproduced inline.
- [ ] Threaded artifacts stage-to-stage; branched failures to RCA → Bug correctly.
- [ ] Paused at every governance gate for human approval; nothing outward auto-executed.
- [ ] Respected author-once/run-free (no suites "run" through the model).
- [ ] Manifest records every stage's status/artifact/confidence, including skips/blocks.
- [ ] Overall confidence reflects evidence completeness; skipped stages lowered it honestly.
- [ ] Final output is a release **recommendation** + sign-off checklist — no approval/ship language.
- [ ] Every claim classified; no fabricated stage results; client-agnostic; artifacts in correct locations.

## Versioning & Change Notes
- **version:** 1.0.0 (semver). MAJOR = breaking change to the run-plan/manifest/report contract or stage
  interface; MINOR = added stage, named pipeline, or plugin-hook scheduling; PATCH = clarification/fix.
  Never remove/rename an output field without a MAJOR bump + migration note.
- Changelog:
  - **1.0.0** — Initial release. End-to-end Global QA Workflow orchestration: risk/change-scoped stage
    planning, specialist-Skill invocation with artifact threading, governance-gate enforcement,
    failure→RCA→Bug branching, run plan + orchestration manifest + consolidated report, recommend-only
    release governance, evidence-completeness-weighted confidence, plugin-hook scheduling, extension points.
