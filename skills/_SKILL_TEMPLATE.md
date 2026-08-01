# Canonical Skill Template & Authoring Standard

The **single source of truth** for how every AI-QA-Framework Skill is written. All 11 core agents and every
future plugin agent MUST follow this structure, order, naming, and output contract, so the framework reads as
one cohesive product rather than a set of separate prompts. Runnable skills live at
`.claude/skills/<name>/SKILL.md`; the root `skills/` folder catalogs them.

> This template is authoring guidance. Copy the **Skeleton** (below) into a new
> `.claude/skills/<name>/SKILL.md`, replace every `<…>` placeholder, and delete the instruction call-outs.
> Governance in `CLAUDE.md` is inherited by every Skill and is never restated in full — reference it.

---

## Conventions (apply to all Skills)
- **Folder:** `.claude/skills/<name>/SKILL.md` (+ optional `references/`, `scripts/`, `assets/`).
- **Naming:** `name` is kebab-case, prefixed `qa-`, and MUST equal the folder name (e.g. `qa-test-strategy`).
- **Client-agnostic:** zero client/domain/business logic. All specifics arrive at runtime via project
  context (`clients/<name>/`), MCP data, and Knowledge Base retrieval.
- **Governance-first:** obey `CLAUDE.md` — evidence classes (Observed/Evidence/Recommendation/Assumption/
  Unknown), confidence, KB-first retrieval, human-approval gates, never fabricate, never approve releases.
- **Composability:** communicate through **artifacts** (files), not hidden state, so runs are auditable,
  resumable, and orchestratable in sequence.
- **Documentation style:** imperative voice, high-signal, no padding; tables for contracts; the SKILL.md is
  simultaneously runnable and the self-documenting spec.

## YAML frontmatter standard
`name` and `description` are the fields Claude Code uses to **auto-invoke** the Skill — keep `description`
rich, specific, and trigger-laden. The remaining keys are **framework metadata** (machine-readable
documentation used by the catalog, orchestrator, and reviews).
```yaml
---
name: qa-<skill-name>                     # kebab-case, == folder name
description: >                            # OFFICIAL trigger field — what it does + WHEN to use + phrases
  <one dense paragraph: purpose, the workflow stage(s), concrete trigger phrasings, and a note that it is
  client-agnostic with specifics coming from project context + MCPs + KB.>
version: 1.0.0                            # semver; see Versioning & Change Notes
tags: [qa, <domain>, <activity>, ...]     # discovery/classification
trigger_examples:                         # representative user phrasings that should select this Skill
  - "<example phrase 1>"
  - "<example phrase 2>"
  - "<example phrase 3>"
allowed_mcps:                             # capability names, not vendor lock-in (see integrations/)
  required: [<mcp>, ...]
  optional: [<mcp>, ...]
required_inputs: [<input>, ...]           # what must be available (else Unknown/blocker)
output_artifacts: [<path/template>, ...]  # what this Skill produces and where (see Produced Artifacts)
---
```

## Standard Output Contract (every Skill emits this shape)
Rendered through the Skill's assigned `templates/` file where one exists; otherwise inline in this order.
This is the contract that makes all Skills produce consistent, comparable, orchestratable artifacts.
```
### <Artifact Name>
1. Summary               — the verdict/answer in 1–3 lines
2. Context & Inputs      — sources used (Jira/Figma/PR/run ids, project-context refs) with links/keys
3. Evidence              — observations + cited artifacts, each labeled Observed / Evidence
4. Analysis              — risk-based reasoning; UI/API/data localization where relevant
5. Deliverables          — the Skill-specific payload (criteria, cases, flows, findings, report…)
6. Recommendation(s)     — clear next action(s), explicitly marked as Recommendation
7. Confidence Report     — Confidence: High/Medium/Low
                           • Evidence used
                           • Missing evidence
                           • Assumptions
                           • Blockers
                           • Recommended next actions
8. Traceability          — requirement ↔ case ↔ automation ↔ defect keys (Jira/Zephyr/GitHub/…)
9. Open questions / Unknowns
```

---

## SKELETON — copy everything below into the new SKILL.md

```markdown
# <Skill Display Name> Agent

<One-line role statement. Note it operates under CLAUDE.md governance and the relevant methodology folder.>

## Purpose
<What this Skill converts inputs into. One tight paragraph.>

## When to use (auto-selection)
- <Workflow stage(s) it owns and the situations that should select it automatically.>
- <Trigger intents / phrasings.>

## When NOT to use
- <Adjacent situations that belong to a different Skill; name that Skill.>
- <Explicit exclusions to prevent mis-selection.>

## Hand-offs (orchestration)
- **Consumes from:** <upstream Skill(s) + the artifact(s) it reads>.
- **Hands off to:** <downstream Skill(s) + the artifact(s) it produces for them>.
- Designed for sequential orchestration, e.g. Requirement Analysis → Test Strategy → Test Case Generation
  → Automation → Execution Analysis → Bug Reporting → Release Quality.

## Inputs
- **Required:** <inputs that must exist; if missing → Unknown/blocker, never assumed>.
- **Optional:** <inputs that improve the result>.

## Dependencies (framework components)
- **Templates:** <templates/… this Skill renders>.
- **Knowledge:** <knowledge/… categories retrieved>.
- **Prompts:** <prompts/… if an extracted prompt is used>.
- **Configuration:** <config/… policies consumed (severity, confidence, routing, retry, output)>.
- **Standards/Methodology:** <testing_strategy/… , automation/… , requirements/… , defects/… as relevant>.

## MCP execution rules
- **Required MCPs:** <capability> — <why>.
- **Optional MCPs:** <capability> — <what it adds>.
- **If an MCP is unavailable:** degrade gracefully — do <fallback>; record the gap as an **Unknown/blocker**;
  **never fabricate** what it would have returned.
- Any write/transition/comment/submit via an MCP is a **governed action** — propose it; a human approves
  (CLAUDE.md §8).

## Workflow
1. **Retrieve** — query Knowledge Base + project context first.
2. …
N. **Persist** — emit the artifact(s); propose Knowledge Base write-backs for novel learnings.

## Reasoning steps (how to think)
- <The senior-QA reasoning heuristics specific to this Skill.>

## Output contract
Emit the **Standard Output Contract** (see template header) rendered through <templates/…>. Concise,
high-signal, every claim classified, confidence reported.

## Produced Artifacts
| Artifact | Location | Format/Template |
|----------|----------|-----------------|
| <name> | `clients/<name>/<folder>/…` or `reports/…` | `templates/…` |
<Exactly which files/reports this Skill writes and where they belong in the framework.>

## Confidence reporting
- **High / Medium / Low** with basis.
- Always report: **Evidence used · Missing evidence · Assumptions · Blockers · Recommended next actions.**
- Severity and confidence are independent (CLAUDE.md §6).

## Guardrails
- <Skill-specific do/never, on top of CLAUDE.md §17. Always: never fabricate; no ungated writes; client-neutral.>

## Failure conditions (stop and report, do not improvise)
- <Conditions under which the Skill must halt and report rather than produce a fabricated result.>

## Extension points (plugins)
- <How Security / Accessibility / Performance / API-Contract / AI-Vision / Test-Data / Regression-
  Optimization / Self-Healing plugins extend this Skill without core edits (hooks, added checks, new inputs).>

## Quality Checklist (self-verify before returning)
- [ ] Retrieved Knowledge Base + project context before reasoning.
- [ ] Every claim classified (Observed/Evidence/Recommendation/Assumption/Unknown).
- [ ] Confidence report complete (evidence used, missing, assumptions, blockers, next actions).
- [ ] Output follows the Standard Output Contract / assigned template.
- [ ] Traceability keys included (requirement ↔ case ↔ automation ↔ defect).
- [ ] No fabricated data; missing info shown as Unknown; MCP-unavailable handled.
- [ ] No outward/destructive action taken without an approval gate.
- [ ] Client-agnostic — no client/domain logic introduced.
- [ ] Produced artifacts written to the correct framework locations.
- [ ] <Skill-specific check(s).>

## Versioning & Change Notes
- **version:** matches frontmatter (semver). MAJOR = breaking output-contract/interface change; MINOR =
  additive capability; PATCH = clarification/fix.
- Backward compatibility: never remove/rename an output field without a MAJOR bump + migration note.
- Changelog:
  - **1.0.0** — <initial release summary>.
```
