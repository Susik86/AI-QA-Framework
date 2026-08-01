# Knowledge Ingestion Rules

How new knowledge enters the Base. Ingestion is how the framework **learns** — turning confirmed findings
into reusable memory — while staying evidence-driven and human-governed. Agents **propose**; a **human
approves**; nothing is silently written into authoritative knowledge.

## What gets ingested
- **Confirmed findings** worth remembering: a new failure signature, a regression lesson, a module
  invariant discovered, a release decision + outcome, a validated platform quirk.
- **Corrections/updates** to existing entries when reality drifted (code/flag/behavior changed).
- **New framework standards** — only via deliberate framework maintenance (not per client, not per run).

## What must NOT be ingested
- Unconfirmed/anecdotal observations (those stay `needs-verification` in the report, not the KB).
- Secrets, tokens, or raw customer/production data (redact; store only the QA-relevant fact).
- Client-specific facts into framework scope — client learnings go to `clients/<name>/knowledge/`
  (`scope: client:<name>`). Only generic, reusable truths become `scope: framework`.
- Duplicates — extend/merge an existing entry instead of creating a near-copy (see dedupe below).

## Who proposes (by Skill)
| Source Skill | Typical ingestion proposal | Target category |
|--------------|----------------------------|-----------------|
| Bug Reporting | new/confirmed defect signature | previous-bugs → (promotion) failure-patterns |
| Execution Analysis | new flaky area, confirmed failure-pattern | regression-lessons, failure-patterns |
| Proxy / Crash | API failure pattern, crash signature, perf/security observation | failure-patterns, security/performance-patterns |
| Git Impact | newly-discovered high-blast-radius module | module-library, module-invariants |
| Test Strategy / Requirement | recurring risk or gap pattern | regression-lessons, decision-history |
| Release Quality | release decision + outcome | decision-history |

## The ingestion workflow
1. **Draft** — the proposing agent writes a candidate entry to the correct scope/category using
   `entry-schema.md`, with `source`, `confidence`, `created/updated`, and `sightings`.
2. **Dedupe** — search existing entries (retrieval-rules). If a match exists: **increment `sightings`**,
   append the new evidence/link, bump `updated` — do **not** create a near-duplicate.
3. **Redact & validate** — strip secrets/PII; confirm schema compliance; confirm scope (framework=generic,
   client=specific).
4. **Human approval** — a human reviews and approves the write/merge (governed action, CLAUDE.md §8).
   Unapproved drafts remain proposals in the run report, not in the KB.
5. **Link** — connect the entry to related entries, the source defect/run, and any regression case created.
6. **Promotion check** — if `sightings` now meets the threshold, trigger `promotion-rules.md`.

## Lifecycle
- Update in place when facts refine (bump `updated`, adjust `confidence`).
- **Deprecate**, don't delete, when a fact stops being true: set `status: deprecated` or
  `superseded-by:<id>` so history and traceability survive.
- Post-release, record actual outcomes against `decision-history` entries (closes the prediction loop).
