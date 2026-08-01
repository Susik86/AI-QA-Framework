# Extending the Framework

How to grow AI-QA-Framework **without breaking reusability**. Every extension is additive and goes through a
defined extension point — the core (governance, existing agents, workflow) stays stable. Golden rule: if a
client "needs" a change, **generalize the framework here**, never fork it per client.

## Add a new Skill / plugin agent
1. Create `.claude/skills/qa-<name>/SKILL.md` stamped from `skills/_SKILL_TEMPLATE.md` (full contract:
   Purpose · When to use / NOT · Hand-offs · Inputs · Dependencies · MCP rules · Workflow · Reasoning ·
   Output contract · Produced Artifacts · Confidence · Guardrails · Failure conditions · Extension points ·
   Quality Checklist · Versioning).
2. Add its prompt to `prompts/`; optional executable module to `source_code/plugins/<name>/` (with a
   manifest: id, capability, required MCPs, required context, config schema, hooks).
3. Add any output template to `templates/` (realizing the Standard Output Contract).
4. Register a **workflow hook** so the Orchestrator schedules it into the right stage once enabled.
5. Add a row to the `skills/README.md` catalog.
Planned plugin agents: Visual · Accessibility · Security · Performance · API-Contract · Test-Data ·
Regression-Optimization · Self-Healing · Release-Prediction · Root-Cause-Prediction — the architecture
already supports all of them via this path.

## Add a new MCP / vendor (adapter)
1. Create `integrations/<system>.md` per `integrations/adapter-contract.md` (capability, operations,
   config, health check, degradation, redaction).
2. Implement `source_code/adapters/<system>/` to the interface, with contract tests.
3. Register its capability + routing in `integrations/routing-rules.md`; add it to
   `project_context/MCP-CONNECTION-CHECKLIST.md`.
A second vendor for an existing capability (e.g. TestRail for Zephyr, Sentry for Crashlytics, Linear for
Jira) = a new adapter exposing the **same operations**; agents/skills/templates/workflow are unchanged, and
the client selects the vendor in `config/`.

## Add a new template
Add `templates/<artifact>.md` realizing the 9-section Standard Output Contract (evidence labels + Confidence
Report + traceability). Reference it from the producing Skill's *Produced Artifacts*.

## Add a knowledge category or entry
- **Category:** create `knowledge/<category>/index.md`; register it in `retrieval-rules.md`.
- **Entry:** add an atomic file per `knowledge/entry-schema.md`; growth happens via `ingestion-rules.md`
  (human-approved) and `promotion-rules.md` (recurring/incident → enforced). New platform → add under
  `knowledge/platform/`.

## Add a test type / discipline
Add `testing_strategy/test-types/<name>.md`; it becomes selectable by Test Strategy and injectable by Test
Case Generation. Pair with a plugin agent if it needs specialized execution.

## Add an automation tool
Add its standards to `automation/` + a `automation/reference/` scaffold + a `source_code/runners/` wrapper +
an adapter. The suite layout/tagging/runner **contract is unchanged** — Automation Engineer picks it up.

## Add a named pipeline
Define a stage sequence in `clients/<name>/config/pipelines.md` (e.g. PR-gate, hotfix, full-regression); the
Orchestrator selects it by objective. (Framework-wide defaults can live in `config/`.)

## Compatibility & versioning
- Every Skill/template/adapter carries a **semver** and **Change Notes**. MAJOR = breaking
  output-contract/interface change (+ migration note); MINOR = additive; PATCH = fix. Never remove/rename an
  output field without a MAJOR bump.
- Extensions must honor `CLAUDE.md` governance (evidence classes, confidence, gates, never-approve,
  never-fabricate) and stay **client-agnostic**. A change that can't stay generic belongs in a plugin or a
  client folder, not the core.

## Review checklist for any extension
- [ ] Additive via a defined extension point; core untouched.
- [ ] Client-agnostic; no client/vendor logic in the core.
- [ ] Honors governance + the Standard Output Contract.
- [ ] Versioned with Change Notes; catalog/routing/registration updated.
- [ ] Tests added (skill evals / adapter contract tests as applicable).
