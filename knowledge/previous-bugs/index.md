# knowledge/previous-bugs/

**Purpose:** record of notable past defects, to prevent re-reporting and to seed regression coverage.
**Scope:** primarily **client** (`clients/<name>/knowledge/previous-bugs/`, `scope: client:<name>`) — real
defects are project-specific and are **not fabricated** at framework level. **Retrieval tags:** bug,
defect, <feature/module>, symptom. Used by Bug Reporting (dedupe) and Test Case Generation (regression seeds).

## How this accrues
Populated by **ingestion** (`ingestion-rules.md`): Bug Reporting proposes an entry (`type: bug`) for a
confirmed defect, with the tracker key as `source`. Seed the client's most important past defects during
onboarding (`KNOWLEDGE-INITIALIZATION.md`). Recurring/incident-class bugs are **promoted** to
`failure-patterns` (`promotion-rules.md`). Starts empty for a greenfield product.
