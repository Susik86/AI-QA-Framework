# automation/ — Automation Framework Standards

## Purpose
The standards and reference scaffolding for **authored, deterministic automation** — the muscle the AI
authors once and CI runs forever. Encodes how automation is written so suites are stable, reusable, and
cheap to maintain across clients and tools.

## Responsibilities
- Define engine standards for **Maestro** (mobile), **Playwright** (web), and **API** testing behind a
  common structure (suite layout, tags: smoke/regression, shared setup/teardown).
- Mandate the durability practices: **locator strategy** (testID/ref > text > coordinates=last resort),
  **Page Object Model**, **fixtures**, **test data** management, **environment management**, **evidence
  collection**, **retry policy**, **flaky-test policy**, **self-healing strategy**, and **automation review
  rules**.
- Enforce the **author-once / run-free** rule: committed suites run via CLI/CI with no AI in the loop; AI is
  used only to author or repair a flow.

## Expected files (automation-standards phase)
- `standards.md` — cross-tool suite layout, tagging, assertions-not-sleeps, idempotency, markers.
- `locator-strategy.md`, `page-object-model.md`, `fixtures-and-test-data.md`, `environment-management.md`.
- `evidence-collection.md`, `retry-policy.md`, `flaky-test-policy.md`, `self-healing.md`,
  `automation-review-rules.md`.
- `reference/` — tool-neutral scaffolds (a suite skeleton, shared-login sub-flow pattern, runner pattern).

## Extension points
- New automation tool → add its standards doc + a reference scaffold; expose it through the Automation
  Engineer skill and an MCP adapter. The suite layout/tagging contract stays identical.
- Self-healing / regression-optimization plugins hook in via `self-healing.md` and the review rules.

## Conventions
Config/creds are externalized (never hardcoded); created data is marker-stamped; tests are independent and
idempotent. Flaky tests are quarantined and flagged honestly — never left to mask real failures.
