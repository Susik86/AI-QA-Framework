# knowledge/testing-standards/

**Purpose:** framework-level QA principles every project inherits. Generic, reusable, `scope: framework`.
**What belongs:** universal testing standards (not client rules). **Retrieval tags:** strategy, coverage,
quality-bar, process. **Status:** seeded (extend as atomic `std-*.md` entries per `entry-schema.md`).

## Seed standards
- **`std-risk-based-prioritization`** *(atomic file present)* — allocate depth by impact × likelihood, never uniformly.
- **std-negative-and-edge-first** — generate negative/edge/permission/empty/offline cases before happy-path polish; the happy path is the easy 20%.
- **std-coverage-vs-criteria** — coverage is measured against acceptance criteria + risk, never by case count; always report what is NOT covered.
- **std-observable-expected-result** — a test is valid only if a stranger can execute it to the **same observable** result; "verify it works" is not an expected result.
- **std-classify-before-blaming** — a failure is a question, not a verdict, until classified (product-bug / test-defect / env-data / flaky).
- **std-reproduce-then-report** — reproduce and localize before reporting; unconfirmed → needs-verification, never inflated severity.
- **std-evidence-and-confidence** — every claim is classified (Observed/Evidence/Recommendation/Assumption/Unknown) and confidence-rated; never fabricate; missing data is an Unknown.
- **std-independent-idempotent-tests** — tests own their setup/teardown, are order-independent, and marker-stamp created data.

*(Each bullet is promotable to its own atomic `std-*.md` when first cited/refined.)*
