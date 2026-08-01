# knowledge/ — Knowledge Base (RAG)

## Purpose
The framework's long-term memory: testing standards + accumulated experience that make the AI reason like a
team that has shipped for years. Retrieved **before** every analysis so the AI applies known standards and
avoids repeating past mistakes. This is Layer 3 of the architecture.

## Responsibilities
- Hold **framework-level** standards and generic, reusable patterns (no client specifics — client knowledge
  lives in `clients/<name>/knowledge/` and is merged at retrieval time).
- Define **retrieval rules** (how agents query), **ingestion rules** (how findings are written back), and
  **promotion rules** (how recurring issues become permanent, enforced knowledge).

## Structure (categories = subfolders, present)
```
testing-standards/     architecture/          previous-bugs/       known-issues/
lessons-learned/       security-patterns/     performance-patterns/ accessibility/
localization/          compatibility/         automation-standards/ regression-lessons/
decision-history/      module-library/        failure-patterns/     module-invariants/
platform/{flutter,android,ios,web,api}/
```

## Expected files (Phase 5 fills content)
- Each category: an `index.md` + atomic entry files (one fact/pattern/lesson per file, with metadata:
  id, tags, source, date, confidence, links).
- Root: `retrieval-rules.md`, `ingestion-rules.md`, `promotion-rules.md`, `entry-schema.md`.

## Retrieval
Agents query the KB first, scoped to **framework standards ∪ client overrides**, ranked by relevance +
recency. A retrieved entry is cited as **Evidence** in outputs; if nothing relevant exists, that gap is an
**Unknown** — never backfilled with a guess.

## Ingestion & promotion
- Confirmed findings are proposed for write-back by the Bug/Execution agents; a **human approves** promotion.
- **Promotion rule:** an issue observed **N≥2 times**, or any incident-class defect, moves from
  `previous-bugs`/`known-issues` into `failure-patterns` / `module-invariants` so future runs test for it
  automatically. This is how recurring issues become permanent, enforced knowledge.

## Extension points
- New knowledge category → add a subfolder + `index.md`; register it in `retrieval-rules.md`.
- New platform → add under `platform/`.

## Conventions
One atomic fact per entry (RAG-friendly). Entries are evidence-linked and dated. Never store secrets or raw
customer data.
