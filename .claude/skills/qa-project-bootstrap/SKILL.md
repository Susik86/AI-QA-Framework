---
name: qa-project-bootstrap
description: >
  Project Bootstrap for the AI-QA-Framework — stand up a brand-new AI QA project for any client WITHOUT
  modifying the framework, and onboard the AI to it. Use when starting QA on a new client/product: scaffold
  clients/<name>/ from the template, guide filling the eight required inputs (project info, tech stack, Jira,
  GitHub, Figma, API docs, business rules, environment), connect/verify MCPs, initialize the knowledge base,
  validate readiness, and produce a readiness report — before any testing. Trigger on: "set up a new
  project", "onboard client X", "bootstrap AI QA for this product", "create a new QA project", "initialize
  QA for <client>". Coordinates setup only; it never starts QA activity or approves anything without human
  gates. Client-agnostic — all specifics come from the client folder + MCPs + the Knowledge Base.
version: 1.0.0
tags: [qa, bootstrap, onboarding, project-setup, configuration, validation]
trigger_examples:
  - "Set up a new AI QA project for client Acme."
  - "Bootstrap QA for this mobile app from scratch."
  - "Onboard me to the <name> project and check readiness."
  - "Initialize a client project without touching the framework."
allowed_mcps:
  required: [knowledge-base]
  optional: [jira, github, figma, zephyr, maestro, playwright, proxy, crashlytics]
required_inputs: [client-name]
output_artifacts: [client-scaffold, onboarding-validation-report]
---

# Project Bootstrap

Turn "we have a new client" into a **validated, framework-inherited QA project**, then confirm readiness —
without editing AI-QA-Framework. This is the runnable wrapper around the Project Bootstrap component in
`project_context/`. Operates under `CLAUDE.md` governance; setup writes are human-gated.

## Purpose
Scaffold `clients/<name>/`, collect the eight required inputs, connect/verify MCPs, initialize client
knowledge, validate against the checklist, and emit a **readiness report (READY / CONDITIONAL / BLOCKED)** —
so a specialist Skill or `/qa-orchestrator` can safely run next. Every claim evidence-classified and
confidence-rated.

## When to use (auto-selection)
- Starting QA on a **new** client/product, or re-validating an existing client after context/MCP changes.
- Intents: "set up / bootstrap / onboard / initialize a (new) project/client".

## When NOT to use
- The project already exists and is validated → invoke the specialist skills or `/qa-orchestrator`.
- Running the actual QA workflow → **qa-orchestrator** (bootstrap precedes it).
- Editing framework standards/skills → that's framework development, not project bootstrap (and is not done
  per client).

## Hand-offs (orchestration)
- **Consumes from:** the user (client name + the eight inputs), `project_context/` bootstrap artifacts,
  `clients/_TEMPLATE/`.
- **Hands off to:** the **human** (approve the readiness report + any scaffold writes), then
  `qa-orchestrator` / the specialist agents for the first QA activity, and the Knowledge Base (seeded client
  memory).

## Inputs
- **Required:** **client-name** (kebab-case).
- **Optional (the eight inputs — else recorded as Unknowns):** project information, technology stack, Jira,
  GitHub, Figma, API documentation, business rules, environment information; existing sources to harvest for
  knowledge seeding.

## Dependencies (framework components)
- **Bootstrap artifacts:** `project_context/{BOOTSTRAP-GUIDE, SETUP-CHECKLIST, TEMPLATE-project-context,
  TEMPLATE-technology-stack, MCP-CONNECTION-CHECKLIST, KNOWLEDGE-INITIALIZATION, REQUIRED-VS-OPTIONAL,
  VALIDATION-CHECKLIST, ONBOARDING-PROMPT}.md`; the skeleton `clients/_TEMPLATE/`.
- **Knowledge:** `knowledge/` standards (inherited) + `knowledge/entry-schema.md` (for seeding).
- **Configuration:** `config/*` defaults; writes go to `clients/<name>/config/`.
- **Integrations:** `integrations/` routing + `MCP-CONNECTION-CHECKLIST.md` for wiring.

## MCP execution rules
- **Required:** **Knowledge Base** — inherit standards + retrieve anything already known about the client.
- **Optional:** all others — verify connectivity for the client's platforms; used indirectly later by the
  agents.
- **If an MCP is unavailable:** record it in `config/mcp-status.md` as a gap/Unknown; readiness reflects it;
  **never fabricate** a connection or that system's data.
- **Any write is governed:** scaffolding the client folder, writing context/config, seeding knowledge, and
  connecting MCPs are proposed and performed only with **human approval** (CLAUDE.md §8). Never start QA
  activity here.

## Workflow
1. **Confirm target** — get `<name>`; check whether `clients/<name>/` exists.
2. **Scaffold (on approval)** — copy `clients/_TEMPLATE/` → `clients/<name>/` (subfolders: project_context,
   config, knowledge, test_cases, reports, defects).
3. **Collect the eight inputs** — populate `project-context.md` + `technology-stack.md` from templates;
   anything unprovided is written as `UNKNOWN — <reason>`, never guessed.
4. **Connect & verify MCPs** — per `MCP-CONNECTION-CHECKLIST.md`; write endpoints + credential *references*
   to `config/`; record status in `config/mcp-status.md`. No secrets committed.
5. **Set config overrides** — only what differs from framework defaults.
6. **Initialize knowledge** — per `KNOWLEDGE-INITIALIZATION.md`; seed architecture/known-issues/
   release-history (redacted, schema-conformant).
7. **Validate** — run `VALIDATION-CHECKLIST.md`; compute PASS / CONDITIONAL / BLOCKED.
8. **Report readiness** — produce the onboarding validation report (Standard Output Contract) with the
   Unknowns list and the recommended first QA action. **Do not start QA.**
9. **Persist** — write the report to `clients/<name>/reports/onboarding-validation.md`; propose KB seed
   entries (human-approved).

## Reasoning steps (how to think)
- **Configuration, not modification.** Everything you produce lives in `clients/<name>/`; the framework is
  read-only. If something "requires" a framework change, flag it to generalize the framework — don't fork.
- **Unknowns over guesses.** Every unprovided required input is an explicit Unknown that lowers readiness;
  never invent business rules, endpoints, or environments.
- **Gate every write.** Scaffolding and connecting are outward actions — propose, get approval, then act.
- **Onboard ≠ test.** Stop at the readiness report; QA begins only after human approval.

## Output contract
Emit the **Standard Output Contract** (see `skills/_SKILL_TEMPLATE.md`): Summary (READY/CONDITIONAL/BLOCKED)
→ Context & Inputs (what was provided) → Evidence (files created, MCP status, knowledge seeded) → Analysis
(gaps + impact) → Deliverables (scaffold + validation report) → Recommendation (resolve X; first QA action)
→ Confidence Report → Traceability (inputs ↔ SoR links) → Open questions/Unknowns.

## Produced Artifacts
| Artifact | Location | Format/Template |
|----------|----------|-----------------|
| Client scaffold | `clients/<name>/…` | from `clients/_TEMPLATE/` |
| Project context | `clients/<name>/project_context/{project-context,technology-stack}.md` | from templates |
| MCP status | `clients/<name>/config/mcp-status.md` | per `MCP-CONNECTION-CHECKLIST.md` |
| Seeded knowledge | `clients/<name>/knowledge/*` | per `knowledge/entry-schema.md` |
| Onboarding Validation Report | `clients/<name>/reports/onboarding-validation.md` | Standard Output Contract |

## Confidence reporting
- **High** — all eight inputs provided + required MCPs connected + knowledge seeded; validation PASS.
- **Medium** — minor gaps recorded as Unknowns; CONDITIONAL.
- **Low / needs-verification** — required context or MCPs missing; BLOCKED or low-confidence CONDITIONAL.
- Always report: **Evidence used · Missing evidence · Assumptions · Blockers · Recommended next actions.**

## Guardrails
- **Never modify the framework**; all writes target `clients/<name>/`.
- **Never fabricate** context, endpoints, business rules, or MCP connectivity; unprovided → Unknown.
- **Never commit secrets** — references only; redact.
- **Gate all writes**; **never start QA activity** or approve a release in bootstrap. Client-agnostic.

## Failure conditions (stop and report, do not improvise)
- No client name → request it.
- Approval to scaffold/write withheld → produce the plan + a read-only readiness assessment; write nothing.
- Required inputs absent → scaffold with Unknowns and return BLOCKED/CONDITIONAL; do not guess.
- Framework not inheritable (skills not discoverable) → report the wiring blocker; do not re-create skills in
  the client.

## Extension points (plugins)
- **New MCP/vendor** → add to `MCP-CONNECTION-CHECKLIST.md`; bootstrap verifies it by capability.
- **Named pipelines** → let bootstrap pre-register client pipelines (PR-gate/hotfix/full-regression) in
  `config/pipelines.md` for the orchestrator.
- **Compliance onboarding** → a plugin can add required context fields + validation checks for regulated
  domains.
- New required input → add to `TEMPLATE-project-context.md` + `REQUIRED-VS-OPTIONAL.md` + the validation
  checklist; bootstrap picks it up.

## Quality Checklist (self-verify before returning)
- [ ] No framework file created/edited; all writes under `clients/<name>/`.
- [ ] Scaffold from `clients/_TEMPLATE/`; required subfolders present.
- [ ] Eight inputs captured or explicitly `UNKNOWN`; nothing guessed.
- [ ] MCPs verified; status recorded; no secrets committed (references only).
- [ ] Config holds only overrides; knowledge seeded per schema (redacted).
- [ ] Validation run; verdict READY/CONDITIONAL/BLOCKED with gaps listed.
- [ ] Readiness report persisted; **no QA activity started**; writes were human-gated.
- [ ] Every claim classified; confidence report complete; client-agnostic.

## Versioning & Change Notes
- **version:** 1.0.0 (semver). MAJOR = breaking change to the client scaffold/validation contract; MINOR =
  added input/step/plugin hook; PATCH = clarification/fix. Never remove/rename an output field without a
  MAJOR bump + migration note.
- Changelog:
  - **1.0.0** — Initial release. Client scaffolding from template, eight-input collection with Unknowns,
    MCP verification, knowledge initialization, validation + readiness report, fully human-gated writes,
    framework-inheritance guarantee, confidence report, extension points.
