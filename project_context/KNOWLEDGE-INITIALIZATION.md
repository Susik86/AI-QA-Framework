# Knowledge Initialization Guide

Seed the client's **Knowledge Base** so agents retrieve real project memory instead of re-deriving it every
run. Framework-level standards (testing standards, patterns, platform norms) are **inherited** from
`knowledge/`; the client adds *project-specific* memory under `clients/<name>/knowledge/`, merged with the
framework at retrieval time (client entries specialize, never overwrite, framework standards).

> Retrieval scope at runtime = **framework standards ∪ client knowledge**, ranked by relevance + recency.
> Entry format follows `knowledge/entry-schema.md` (one atomic fact per file; id, tags, source, date,
> confidence, links). No secrets or raw customer/production data.

## What to seed at onboarding (day 1)
Create these under `clients/<name>/knowledge/` — start small; grow continuously.

| Category | Seed with | Why it matters |
|----------|-----------|----------------|
| `architecture/` | system overview, module map, critical paths, tech constraints | powers change-impact & risk |
| `known-issues/` | current open/known defects & workarounds | prevents re-reporting; informs risk |
| `previous-bugs/` | notable past defects (esp. recurring) | seeds regression cases |
| `release-history/` | recent releases, incidents, rollbacks | powers release-readiness & prediction |
| `regression-lessons/` | "bugs that came back" and why | drives targeted regression |
| `module-invariants/` | rules that must always hold per module | invariant checks in every run |
| `failure-patterns/` | recurring failure signatures | auto-tested by future runs |
| `decision-history/` | prior QA/release decisions + outcomes | consistency + prediction |

*(Platform norms — Flutter/Android/iOS/Web/API — are usually inherited from framework `knowledge/platform/*`;
add client-specific platform quirks only where they differ.)*

## How to seed
1. **Harvest existing sources** — pull from Jira (recent/known bugs), release notes, incident write-ups,
   architecture docs, and any prior QA reports. Cite the source in each entry.
2. **Write atomic entries** — one fact/pattern/lesson per file, per `knowledge/entry-schema.md`; tag by
   module/feature; set an honest confidence.
3. **Don't boil the ocean** — seed the critical paths and known-risk areas first; the KB grows as QA runs.
4. **Redact** — never store secrets, tokens, or raw customer/production data.

## How knowledge grows (continuous, human-approved)
- Agents **propose** write-backs from confirmed findings (a new failure-pattern, a regression lesson, a
  release decision). A **human approves** promotion — nothing is auto-written into permanent knowledge.
- **Promotion rule:** an issue observed **N≥2 times**, or any incident-class defect, is promoted into
  `failure-patterns` / `module-invariants` and paired with a regression case, so future runs test for it
  automatically. This is how recurring issues become permanent, enforced coverage.

## Validation
- [ ] `clients/<name>/knowledge/` exists with at least `architecture/`, `known-issues/`, `release-history/`
      seeded (or explicitly noted empty for a greenfield product).
- [ ] Entries follow the schema, are dated/sourced/confidence-rated, and contain no secrets.
- [ ] Retrieval sanity check: an agent asked "what do we know about <critical flow>" returns the seeded
      entries.
