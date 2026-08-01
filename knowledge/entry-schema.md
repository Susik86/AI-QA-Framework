# Knowledge Entry Schema

Every Knowledge Base entry is an **atomic, retrievable, evidence-linked fact** — one idea per file. Atomicity
is what makes retrieval precise (RAG returns the exact relevant fact, not a document to re-read). Agents
retrieve entries before reasoning and cite them as **Evidence**.

## File & location
- One entry per file: `knowledge/<category>/<slug>.md` (framework standards) or
  `clients/<name>/knowledge/<category>/<slug>.md` (client memory).
- `slug` = kebab-case, prefixed by type: `std-…` (standard), `pat-…` (pattern), `inv-…` (invariant),
  `bug-…`, `lesson-…`, `decision-…`, `mod-…` (module fact).

## Frontmatter (required)
```yaml
---
id: <category>/<slug>          # stable unique id (== path without .md)
title: <one-line statement of the fact>
category: <testing-standards | platform/flutter | failure-patterns | …>
type: standard | pattern | invariant | bug | lesson | decision | module-fact
scope: framework | client:<name>            # framework = reusable & generic; client = project memory
tags: [<retrieval tags: feature, module, platform, discipline, symptom>]
status: active | deprecated | superseded-by:<id>
confidence: high | medium | low             # confidence in the fact itself
source: <evidence: defect key, run id, doc link, RCA, or "framework-standard">
created: <YYYY-MM-DD>                        # pass dates in; do not invent
updated: <YYYY-MM-DD>
sightings: <n>                               # times observed (drives promotion; see promotion-rules.md)
links: [<related entry ids>]
---
```

## Body (concise, structured)
```
## Fact
<The atomic statement — what is true / what the standard is.>

## Why it matters (QA impact)
<How this changes testing: what to test, how deeply, what to watch.>

## How to apply
<Concrete guidance an agent uses at reasoning time.>

## Evidence
<Source(s): defect/run/doc/RCA links. For framework standards: the principle's basis.>
```

## Rules
- **Atomic** — if an entry states two facts, split it into two files.
- **Evidence-linked** — every non-framework entry cites its source; framework standards state their basis.
- **Dated & sourced** — pass timestamps in (the runtime cannot invent dates); never fabricate a source.
- **No secrets / no raw customer or production data** — redact; store only what QA needs.
- **Generic at framework scope** — `scope: framework` entries contain NO client/domain specifics; anything
  client-specific is `scope: client:<name>` under the client folder.
- **Point-in-time** — an entry reflects what was true when written; agents **re-verify against current
  code/data before asserting it as fact** (a `title` naming a file/flag may be stale).

## Example (framework standard)
```markdown
---
id: testing-standards/std-risk-based-prioritization
title: Allocate test depth by impact × likelihood, not uniformly
category: testing-standards
type: standard
scope: framework
tags: [strategy, risk, prioritization, coverage]
status: active
confidence: high
source: framework-standard
created: 2026-01-01
updated: 2026-01-01
sightings: 0
links: [testing-standards/std-negative-and-edge-first]
---
## Fact
Test effort is allocated in proportion to risk (impact × likelihood); uniform "test everything equally" is a
strategy failure.
## Why it matters (QA impact)
Finite QA effort must protect the highest-impact, most-likely-to-break areas; flat plans under-test risk and
over-test the trivial.
## How to apply
Build a risk register, rank by score, map depth (smoke → targeted → exhaustive) to rank; state out-of-scope.
## Evidence
Framework methodology (`testing_strategy/risk-based-testing.md`); reinforced by CLAUDE.md §4.
```
See `knowledge/testing-standards/std-risk-based-prioritization.md` for the live copy.
