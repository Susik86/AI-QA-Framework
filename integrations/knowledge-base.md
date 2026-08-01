# Adapter: Knowledge Base

- **Capability:** `knowledge` (retrieve standards/history/patterns; ingest & promote learnings) — the RAG layer
- **Vendor(s):** the framework's own KB (`knowledge/` ∪ `clients/<name>/knowledge/`); swappable backing store
  (filesystem, a vector store, or a managed RAG service) behind the same ops
- **Used by:** **every** agent (retrieve first); Bug/Execution/Crash/Proxy/Git/Release (ingest/promote)

## Operations
| op | kind | governed | inputs → returns |
|----|------|----------|------------------|
| `knowledge.retrieve` | read | no | query + scope (framework ∪ client) + tags → ranked entries (per `retrieval-rules.md`) |
| `knowledge.get` | read | no | entry id → entry |
| `knowledge.propose` | **write** | **yes** | draft entry (per `entry-schema.md`) → pending proposal |
| `knowledge.ingest` | **write** | **yes** | approved draft → stored/merged entry (increments `sightings` on dedupe) |
| `knowledge.promote` | **write** | **yes** | entry + trigger → failure-pattern/invariant + regression-case link |
| `knowledge.deprecate` | **write** | **yes** | entry id + reason/superseded-by → status update |

## Client config
Knowledge store location/binding · scope resolution (framework ∪ `clients/<name>/knowledge/`) · optional
index/embedding config if a vector store is used.

## Health check
`knowledge.retrieve` for a seeded standard (e.g. `testing-standards/std-risk-based-prioritization`) → returns
the entry.

## Degradation (unavailable)
Proceed on task inputs with **reduced grounding**; note it and **lower confidence**. Never fabricate a
"remembered" fact; absence of retrieval is an Unknown, not license to guess.

## Governance & redaction
`retrieve`/`get` are ungated. `propose`/`ingest`/`promote`/`deprecate` are **governed** — human-approved
(ingestion & promotion rules). Enforce redaction + framework-vs-client scope on every write; never store
secrets or raw customer/production data.

## Vendor swap
A vector store or managed RAG service can back the same six ops; `retrieval-rules.md`/`entry-schema.md` are
the contract, so agents are unchanged.
