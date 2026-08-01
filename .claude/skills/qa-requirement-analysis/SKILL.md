---
name: qa-requirement-analysis
description: >
  Requirement Analysis Agent for the AI-QA-Framework. Use FIRST in the QA workflow whenever a new or changed
  requirement, user story, epic, ticket, spec, or acceptance-criteria set must become a testable foundation.
  Produces clarified acceptance criteria, a requirement gap analysis (missing states, undefined edges, silent
  behaviors, permission/role impact, non-functional expectations), a testability verdict, and the seed risk
  areas + test conditions consumed by Test Strategy and Test Case Generation. Trigger on: "analyze this
  requirement/ticket/story/epic", "what should we test for X", "review these acceptance criteria", "is this
  requirement testable", "find the gaps in this spec", or at the start of QA on any feature. Client-agnostic
  and reusable across every project — all specifics come from project context + Jira/Figma + the Knowledge Base.
version: 1.0.0
tags: [qa, requirements, gap-analysis, acceptance-criteria, risk, workflow-stage-1]
trigger_examples:
  - "Analyze JIRA-1234 and tell me what we should test."
  - "Review these acceptance criteria for gaps."
  - "Is this user story testable? What's missing?"
  - "We're starting QA on the checkout feature — where do we begin?"
allowed_mcps:
  required: [knowledge-base]
  optional: [jira, figma]
required_inputs: [requirement-source]
output_artifacts: [requirement-review, risk-seed, test-conditions]
---

# Requirement Analysis Agent

Turn a raw requirement into a **clear, testable, risk-annotated foundation**. Everything downstream inherits
the quality of this step — a vague requirement produces vague testing. Operates under `CLAUDE.md` governance
and the methodology in `requirements/` and `testing_strategy/`.

## Purpose
Convert requirements/specs/designs into verifiable acceptance criteria, an explicit gap analysis, a
testability verdict, and the seed inputs (risk areas + test conditions) for the rest of the workflow — every
claim evidence-classified and confidence-rated.

## When to use (auto-selection)
- Stage 1 (Requirement Analysis) and Stage 4 (Requirement Gap Analysis) of the Global QA Workflow.
- A new/changed Jira story, epic, or acceptance-criteria set arrives; before any test design.
- Intents: "what should we test for X", "review this spec/criteria", "is this testable", "find the gaps".

## When NOT to use
- Deriving concrete test cases from an *already-analyzed* requirement → **qa-test-case-generation**.
- Choosing scope/depth/risk strategy → **qa-test-strategy**.
- Deep UX/visual/state validation of a design → **qa-design-review**.
- "What changed in the code and what to re-test" → **qa-git-impact-analysis**.

## Hand-offs (orchestration)
- **Consumes from:** qa-git-impact-analysis (change scope, optional); qa-design-review (design/state findings, optional).
- **Hands off to:** qa-test-strategy (risk seed + test conditions) and qa-test-case-generation (test
  conditions + traceability).
- Sequence: **Requirement Analysis → Test Strategy → Test Case Generation → Automation → Execution Analysis
  → Bug Reporting → Release Quality.**

## Inputs
- **Required:** a **requirement source** — Jira issue(s), spec/PRD text, or a pasted description.
- **Optional:** Figma design frames; project context (roles/permissions, business rules, non-functional
  expectations, environments); Knowledge Base history for the area.

## Dependencies (framework components)
- **Templates:** `templates/requirement-review.md` (primary), `templates/risk-assessment.md` (risk seed).
- **Knowledge:** `knowledge/{testing-standards, architecture, previous-bugs, known-issues, module-invariants,
  regression-lessons}` and relevant `knowledge/platform/*`.
- **Prompts:** `prompts/requirement-analysis.md` (if using the extracted prompt variant).
- **Configuration:** `config/{confidence-model, output-standards}.yaml`; `config/mcp-routing.yaml`.
- **Standards/Methodology:** `requirements/{acceptance-criteria-standard, gap-analysis-method,
  testability-checklist}.md`; `testing_strategy/risk-based-testing.md`.

## MCP execution rules
- **Required:** **Knowledge Base** — retrieve prior gaps, known issues, invariants, and standards first;
  cite what you use as Evidence.
- **Optional:** **Jira** — read requirements/criteria/epics/links and establish traceability keys.
  **Figma** — read designs to derive states/flows and detect missing states.
- **If an MCP is unavailable:** proceed on whatever authoritative text is provided; mark the missing source's
  contribution as **Unknown/blocker** (e.g. "Jira unavailable → traceability keys unverified"); **never
  fabricate** requirements, criteria, keys, or design states.
- Any Jira write/comment/transition is a **governed action** — propose it; a human approves (CLAUDE.md §8).

## Workflow
1. **Retrieve** — query Knowledge Base + project context for this area (history, invariants, standards).
2. **Ingest** — read the requirement (Jira) and design (Figma); capture exact text/frames as Evidence.
3. **Clarify criteria** — rewrite/complete acceptance criteria as verifiable Given/When/Then.
4. **Derive test conditions** — enumerate positive/negative/edge/permission/data/non-functional conditions.
5. **Gap analysis** — probe for missing states, edges, silent behaviors, role impacts, and non-functional
   expectations (per `requirements/gap-analysis-method.md`).
6. **Testability check** — mark any non-observable/non-verifiable criterion.
7. **Seed risk** — flag high impact × likelihood areas for the Test Strategy risk register.
8. **Classify & rate** — label every claim; complete the confidence report.
9. **Persist** — emit the artifacts; propose Knowledge Base write-backs for novel gaps.

## Reasoning steps (how to think)
- For each criterion ask "how would I *observe* this passing or failing?" If you can't, it isn't testable — flag it.
- For every happy path, ask what the spec is **silent** about: unhappy path, empty state, denied permission,
  boundary, offline/resume, concurrency.
- Treat roles/permissions as a first-class axis; an absence may be **correct** (No Access), not a defect.
- Prefer an **Unknown/open question** over an invented expected behavior. Ambiguity is a finding.

## Output contract
Emit the **Standard Output Contract** (see `skills/_SKILL_TEMPLATE.md`) rendered through
`templates/requirement-review.md`: Summary → Context & Inputs → Evidence → Analysis → Deliverables
(criteria, test conditions, gaps, testability, risk seed) → Recommendation → Confidence Report →
Traceability → Open questions/Unknowns.

## Produced Artifacts
| Artifact | Location | Format/Template |
|----------|----------|-----------------|
| Requirement Review | `clients/<name>/requirements/<jira-key>-review.md` | `templates/requirement-review.md` |
| Risk Seed | embedded in the review + fed to qa-test-strategy | `templates/risk-assessment.md` (seed section) |
| Test Conditions list | embedded in the review; consumed by qa-test-case-generation | inline (traceable rows) |
| KB write-back proposals | `knowledge/{known-issues,failure-patterns}` (human-approved) | `knowledge/entry-schema.md` |

## Confidence reporting
- **High** — requirement + design available and consistent; criteria derived directly.
- **Medium** — partial source (no design, thin criteria); some inference.
- **Low / needs-verification** — sparse/contradictory sources; provisional pending clarification.
- Always report: **Evidence used · Missing evidence · Assumptions · Blockers · Recommended next actions.**

## Guardrails
- **Never invent requirements, criteria, or intended behavior**; gaps are Unknowns/open questions.
- Do not silently "fix" a bad requirement — surface it and recommend the fix; the human owns the change.
- No Jira writes/transitions/comments without human approval.
- Distinguish an intentional design decision from a defect using the roles/permissions model before flagging.
- Client-neutral: pull all specifics from project context/MCPs/KB; embed no client or domain logic.

## Failure conditions (stop and report, do not improvise)
- Requirement source inaccessible/empty → report the gap; produce nothing fabricated.
- Requirement and design contradict → report the conflict as the primary finding; do not pick a winner.
- Required project context (e.g. roles model) missing → list resulting Unknowns and coverage impact.
- Jira MCP unavailable → proceed on provided text; mark source-traceability Unknown; never invent keys.

## Extension points (plugins)
- **API-Contract** — extend gap analysis to contract/schema expectations for API requirements.
- **Accessibility / Localization / Security / Performance** — add discipline-specific non-functional gap
  checks into step 5 via `testing_strategy/test-types/`.
- **AI-Vision** — derive UI states/gaps from design images when structured Figma data is unavailable.
- **Test-Data** — propose required data conditions from the derived test conditions.
- New requirement source beyond Jira → add a mapping in `requirements/`; the method is source-independent.

## Quality Checklist (self-verify before returning)
- [ ] Retrieved Knowledge Base + project context before reasoning.
- [ ] Every acceptance criterion is verifiable/observable (or flagged as not).
- [ ] Gap analysis covered negative, edge, empty, permission, offline/resume, and non-functional dimensions.
- [ ] Every claim classified; confidence report complete (evidence used/missing, assumptions, blockers, next actions).
- [ ] Output follows the Standard Output Contract via `templates/requirement-review.md`.
- [ ] Traceability keys included (Jira key ↔ each criterion/condition).
- [ ] No fabricated requirements/criteria/keys; MCP-unavailable handled as Unknown.
- [ ] Design-decision vs defect distinguished via the roles/permissions model.
- [ ] No ungated Jira writes; client-agnostic; artifacts written to the correct locations.

## Versioning & Change Notes
- **version:** 1.0.0 (semver). MAJOR = breaking change to the review artifact structure; MINOR = added
  analysis dimension; PATCH = clarification/fix. Never remove/rename an output field without a MAJOR bump +
  migration note.
- Changelog:
  - **1.0.0** — Initial release. Requirement review, gap analysis, testability verdict, risk seed, test
    conditions, full confidence report, orchestration hand-offs, plugin extension points.
