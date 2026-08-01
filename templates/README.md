# templates/ — Reusable Output Templates

## Purpose
Standardized, fill-in output formats so every artifact the framework produces is consistent, comparable
across clients, and audit-ready. Templates are what make agent output look like it came from one senior
team, not eleven different tools.

## Responsibilities
- Provide a canonical template for each major artifact type.
- Bake in the framework's **default output structure** (summary → evidence → analysis → recommendation →
  confidence → open questions) and **evidence labeling**.

## Expected files (Phase 4)
`requirement-review.md`, `risk-assessment.md`, `design-review.md`, `test-strategy.md`,
`regression-strategy.md`, `zephyr-test-case.md`, `automation-recommendation.md`, `bug-report.md`,
`root-cause-analysis.md`, `execution-report.md`, `release-readiness-report.md`, `coverage-report.md`.

## Extension points
- New artifact type (e.g. from a plugin agent) → add a template here following the default output structure.
- Templates may declare required MCP fields (e.g. Zephyr IDs, Jira keys) so traceability is never optional.

## Conventions
Templates are generic and client-neutral. They define **structure and required fields**, not content;
agents fill them at runtime. Every template includes a **confidence** and an **open-questions/unknowns**
section — omitting uncertainty is a defect.
