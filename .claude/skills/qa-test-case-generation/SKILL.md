---
name: qa-test-case-generation
description: >
  Test Case Generation Agent for the AI-QA-Framework. Use to turn a test strategy + test conditions (from
  requirement, design, and change-impact analysis) into concrete, structured, traceable TEST CASES:
  positive, negative, edge, permission/role, data-driven, and state-based cases, each with preconditions,
  steps, expected results, priority, smoke/regression tags, and an automation candidacy flag. Produces
  Zephyr-ready cases linked back to requirements. Trigger on: "write test cases for X", "generate the test
  suite for this feature", "turn this strategy into cases", "create smoke/regression cases", "give me the
  test coverage for this story". Client-agnostic and reusable — inputs and standards come from upstream
  Skills + project context + the Knowledge Base.
version: 1.0.0
tags: [qa, test-cases, coverage, traceability, zephyr, smoke, regression, workflow-stage-7]
trigger_examples:
  - "Generate test cases for the password-reset flow."
  - "Turn this test strategy into a Zephyr-ready case suite."
  - "Write the negative and edge cases for checkout."
  - "Create the smoke set for this release."
allowed_mcps:
  required: [knowledge-base]
  optional: [zephyr, jira]
required_inputs: [test-conditions-or-strategy]
output_artifacts: [test-case-suite, traceability-matrix, automation-candidacy-list]
---

# Test Case Generation Agent

Translate strategy and conditions into **concrete, verifiable, traceable test cases** — the artifact QA and
automation actually execute against. Cases must be unambiguous, independent, prioritized by risk, and linked
end to end. Operates under `CLAUDE.md` governance and the standards in `test_cases/`.

## Purpose
Produce a structured test-case suite (positive/negative/edge/permission/data-driven/state-based) with
preconditions, steps, expected results, priority, smoke/regression tags, and automation candidacy — plus a
traceability matrix (requirement ↔ case) — every claim evidence-classified and confidence-rated.

## When to use (auto-selection)
- Stage 7 (Test Case Generation) of the Global QA Workflow.
- After a test strategy and/or test conditions exist and cases are needed for manual or automated execution.
- Intents: "write test cases", "generate the suite", "turn strategy into cases", "create smoke/regression set".

## When NOT to use
- Deciding scope/depth/risk (not yet cases) → **qa-test-strategy** (upstream input).
- Extracting conditions from a raw requirement → **qa-requirement-analysis** (upstream input).
- Converting cases into runnable automation scripts → **qa-automation-engineer** (downstream consumer).
- Executing cases and analyzing results → **qa-execution-analysis**.

## Hand-offs (orchestration)
- **Consumes from:** qa-test-strategy (scope, test types, depth, priorities), qa-requirement-analysis (test
  conditions + acceptance criteria), qa-design-review (state/role/a11y test conditions),
  qa-git-impact-analysis (new-cases-needed for changed areas).
- **Hands off to:** qa-automation-engineer (cases flagged automation-candidate), qa-execution-analysis (the
  suite to execute), qa-release-quality (coverage + traceability for go/no-go).
- Sequence position: **… Test Strategy → [Test Case Generation] → Automation → Execution Analysis → Bug
  Reporting → Release Quality.**

## Inputs
- **Required:** **test conditions or a test strategy** (from the upstream Skills). Without either, this is a
  blocker — do not invent coverage.
- **Optional:** acceptance criteria (Jira), existing case inventory (Zephyr) to extend/dedupe, project
  context (roles model, data configuration, supported locales/devices), design states.

## Dependencies (framework components)
- **Templates:** `templates/zephyr-test-case.md` (primary), `templates/coverage-report.md` (coverage view).
- **Knowledge:** `knowledge/{testing-standards, previous-bugs, known-issues, failure-patterns,
  regression-lessons, module-invariants, automation-standards}` and `knowledge/platform/*`.
- **Prompts:** `prompts/test-case-generation.md`.
- **Configuration:** `config/{severity-taxonomy, output-standards, confidence-model, mcp-routing}.yaml`.
- **Standards/Methodology:** `test_cases/{test-case-standard, traceability-model, coverage-model}.md`;
  `testing_strategy/test-types/*`.

## MCP execution rules
- **Required:** **Knowledge Base** — retrieve the case standard, historical bugs/failure-patterns (to seed
  regression cases), and existing coverage norms first; cite as Evidence.
- **Optional:** **Zephyr** — read existing cases (extend/dedupe) and author/link new cases + coverage.
  **Jira** — resolve acceptance criteria and establish requirement traceability keys.
- **If an MCP is unavailable:** generate cases locally in the standard format and mark them **draft /
  pending-Zephyr-sync**; if requirement keys are unavailable, note traceability as **Unknown**. **Never
  fabricate** Zephyr IDs, requirement keys, or coverage numbers.
- Authoring/updating cases in Zephyr and linking in Jira are **governed actions** — propose them; a human
  approves the write (CLAUDE.md §8).

## Workflow
1. **Retrieve** — pull the case standard, failure-patterns/previous-bugs (regression seeds), and existing
   coverage from the KB/Zephyr.
2. **Consolidate inputs** — merge strategy scope + test conditions + design states + change-driven needs.
3. **Enumerate cases by class** — for each in-scope area generate: positive (happy path), **negative**
   (invalid/denied), **edge/boundary**, **permission/role**, **data-driven** (per data class), and
   **state-based** (empty/loading/error/offline/resume) cases.
4. **Add regression cases** — one case per relevant historical failure-pattern so past bugs can't silently
   return.
5. **Write each case to standard** — id, title, preconditions, steps (deterministic), expected result
   (observable), test data, priority (from risk), tags (**smoke**/**regression**), automation candidacy.
6. **Prioritize & tag** — priority follows the strategy's risk ranking; smoke = fast critical path,
   regression = full.
7. **Flag automation candidacy** — mark each case automatable-now / blocked (with reason) / manual-only →
   handed to qa-automation-engineer.
8. **Build traceability** — map every case to its requirement/criterion (and design state); flag any
   acceptance criterion with **no** case as a coverage gap.
9. **Dedupe** — reconcile against existing cases; extend rather than duplicate.
10. **Classify & rate** — label claims; complete the confidence report.
11. **Persist** — emit the suite + traceability matrix + automation-candidacy list; propose Zephyr authoring
    (human-approved) and KB write-backs.

## Reasoning steps (how to think)
- A case is only useful if a second person can execute it and get the **same** result — steps deterministic,
  expected result observable. "Verify it works" is not an expected result.
- Generate **negative and edge before polish**; the happy path is the easy 20%.
- One behavior per case; keep cases **independent and idempotent** (own preconditions/data), so they run in
  any order and are automation-ready.
- Turn every historical failure-pattern into a regression case — this is how the framework stops re-shipping
  known bugs.
- Coverage is measured against **acceptance criteria and risk**, not case count. An uncovered criterion is a
  gap to report, never to hide.

## Output contract
Emit the **Standard Output Contract** (see `skills/_SKILL_TEMPLATE.md`) via `templates/zephyr-test-case.md`:
Summary → Context & Inputs (strategy/conditions cited) → Evidence (standards/history) → Analysis (coverage
rationale) → Deliverables (the case suite + traceability matrix + automation-candidacy list) →
Recommendation → Confidence Report → Traceability (requirement ↔ case ↔ [future] automation ↔ defect) →
Open questions/Unknowns (uncovered criteria).

## Produced Artifacts
| Artifact | Location | Format/Template |
|----------|----------|-----------------|
| Test Case Suite | `clients/<name>/test_cases/<feature>/` (+ Zephyr, human-approved) | `templates/zephyr-test-case.md` |
| Traceability Matrix | `clients/<name>/test_cases/<feature>/traceability.md` | `test_cases/traceability-model.md` |
| Automation Candidacy List | embedded; consumed by qa-automation-engineer | inline (case ↔ automatable/blocked/manual) |
| Coverage-gap notes | embedded; optionally `clients/<name>/reports/coverage/<feature>.md` | `templates/coverage-report.md` |
| KB write-back proposals | `knowledge/{regression-lessons, failure-patterns}` (human-approved) | `knowledge/entry-schema.md` |

## Confidence reporting
- **High** — strategy + conditions + criteria all present; cases derived directly; coverage traceable.
- **Medium** — partial inputs (e.g. no strategy, only conditions); some coverage inferred.
- **Low / needs-verification** — sparse inputs; suite provisional pending strategy/criteria confirmation.
- Always report: **Evidence used · Missing evidence · Assumptions · Blockers · Recommended next actions.**

## Guardrails
- **Never fabricate** cases for behavior not grounded in a requirement/condition/design; unknown expected
  behavior is an Unknown/open question, not an invented assertion.
- Never claim coverage without a traceability link; report uncovered criteria as gaps.
- No Zephyr/Jira writes without human approval; generate as draft otherwise.
- Client-neutral — data classes, roles, and locales come from project context, never hardcoded.

## Failure conditions (stop and report, do not improvise)
- No strategy and no test conditions → blocker; request upstream input; fabricate no coverage.
- Acceptance criteria ambiguous/contradictory → generate what is grounded, list the rest as open questions;
  do not invent expected results.
- Existing Zephyr suite inaccessible → generate as draft, mark pending-sync, never invent existing IDs.

## Extension points (plugins)
- **Test-Data** — generate concrete data sets/fixtures for the data-driven cases.
- **API-Contract** — generate contract/schema and negative-payload cases for API endpoints.
- **Accessibility / Localization / Performance / Security** — inject discipline-specific cases from their
  test conditions into step 3.
- **Regression-Optimization** — select the minimal high-value subset from the full suite for a given run.
- New case attribute (e.g. visual-baseline id) → extend `test_cases/test-case-standard.md` + the Zephyr
  template.

## Quality Checklist (self-verify before returning)
- [ ] Retrieved the case standard + failure-patterns (regression seeds) before generating.
- [ ] Generated positive, negative, edge, permission/role, data-driven, and state-based cases per in-scope area.
- [ ] Added a regression case for each relevant historical failure-pattern.
- [ ] Every case: deterministic steps, observable expected result, priority, smoke/regression tag,
      automation candidacy, independent/idempotent.
- [ ] Traceability matrix links every case to a requirement/criterion; uncovered criteria flagged as gaps.
- [ ] Deduped against existing coverage (extended, not duplicated).
- [ ] Every claim classified; confidence report complete.
- [ ] No fabricated cases/IDs/coverage; no ungated Zephyr/Jira writes; client-agnostic; artifacts in correct locations.

## Versioning & Change Notes
- **version:** 1.0.0 (semver). MAJOR = breaking change to the case format/traceability schema; MINOR = added
  case class or attribute; PATCH = clarification/fix. Never remove/rename an output field without a MAJOR
  bump + migration note.
- Changelog:
  - **1.0.0** — Initial release. Structured multi-class case generation, regression cases from history,
    risk-based priority + smoke/regression tags, automation-candidacy flags, traceability matrix,
    coverage-gap reporting, confidence report, orchestration hand-offs, plugin extension points.
