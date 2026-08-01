# Knowledge Retrieval Rules

How agents query the Knowledge Base. **Every Skill retrieves before it reasons** (CLAUDE.md §12) — the KB is
the first input, not an afterthought. Retrieval turns generic agents into a team that remembers.

## Scope of a query
`results = framework standards (knowledge/) ∪ client memory (clients/<name>/knowledge/)`
- **Framework standards** apply to every project (generic, reusable).
- **Client memory** specializes for the current project; it **adds to**, never overwrites, standards.
- If no client is bound (e.g. framework self-test), query framework scope only.

## What to retrieve, per stage (minimum)
| Stage / Skill | Retrieve |
|---------------|----------|
| Requirement Analysis | prior gaps, known-issues, module-invariants for the area; testing standards |
| Git Impact | architecture/module-library, module-invariants, failure-patterns, regression-lessons |
| Design Review | accessibility/localization/compatibility standards, prior UI defects, platform norms |
| Test Strategy | testing standards, failure-patterns, regression-lessons, security/performance patterns |
| Test Case Generation | case standards, failure-patterns (→ regression cases), prior coverage |
| Automation Engineer | automation-standards, platform selector norms, known flaky areas |
| Execution Analysis | known flaky areas, failure-patterns, prior triage decisions |
| Proxy / Crash | security/performance patterns, prior API/crash defects, platform norms, invariants |
| Bug Reporting | previous-bugs, known-issues (dedupe), failure-patterns (promotion) |
| Release Quality | decision-history, regression-lessons, release gates |

## Ranking
Rank candidate entries by:
1. **Relevance** — tag/category/module match to the query context.
2. **Scope precedence** — a client entry that specializes a standard ranks above the generic standard for
   that project (both may be returned; the client one is the applied specialization).
3. **Recency** — newer `updated` wins ties (issues and code drift over time).
4. **Confidence & sightings** — higher-confidence and frequently-sighted (promoted) entries rank higher.
5. **Status** — never return `deprecated`/`superseded` as authoritative; follow `superseded-by`.

## Using results
- Cite each used entry as **Evidence** (its `id`) in the output.
- **Re-verify before asserting** — an entry is point-in-time; confirm a named file/flag/behavior still
  exists in current code/data before stating it as fact. If it drifted, propose an update (ingestion).
- **No relevant entry → Unknown**, never a guess. Absence of knowledge is itself reportable (a coverage gap
  or a candidate for ingestion after this run).
- Conflicting entries → prefer higher scope-precedence + recency + confidence; surface the conflict if
  material.

## Determinism & auditability
Retrieval is stateless and reproducible: same query + same KB → same ranked set. Record which entry ids were
used in the artifact so any conclusion is auditable back to its evidence.
