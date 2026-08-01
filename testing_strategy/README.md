# testing_strategy/ — QA Methodology

## Purpose
The framework's **testing methodology** — the reusable "how a Senior QA thinks" applied to each discipline.
Agents (especially Test Strategy) consult these to produce risk-based, defensible strategies rather than
ad-hoc test lists.

## Responsibilities
- Define **risk-based testing** as the backbone: prioritize by impact × likelihood; set depth and coverage
  to risk, not to convenience.
- Provide a methodology reference per **test type**: functional, mobile, web, API, performance, security,
  accessibility, localization, compatibility, and exploratory (charter-based).
- Define **entry/exit criteria**, coverage models, and how strategy adapts to change-impact scope.

## Expected files (Phase 5/7)
- `risk-based-testing.md` — the core method (risk register, prioritization, depth mapping).
- `test-types/` — one doc per discipline (`performance.md`, `security.md`, `accessibility.md`,
  `localization.md`, `compatibility.md`, `api.md`, `mobile.md`, `web.md`, `exploratory.md`).
- `entry-exit-criteria.md`, `coverage-model.md`, `regression-strategy.md`.

## Extension points
- New discipline or a plugin-driven test type → add a `test-types/<name>.md` and reference it from the Test
  Strategy skill and the strategy template.

## Conventions
Methodology is generic and evidence-driven. It states *how to decide* what to test and how deeply — the
concrete cases are produced by the Test Case Generation agent using these methods + the client context.
