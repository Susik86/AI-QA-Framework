# Glossary

Shared vocabulary for AI-QA-Framework. Terms are used consistently across `CLAUDE.md`, skills, templates,
knowledge, and integrations.

## Governance & reasoning
- **Observed / Evidence / Recommendation / Assumption / Unknown** — the five **claim classes**; every
  statement the AI makes is labeled as one (see `GOVERNANCE.md`). Missing data is an **Unknown**, never a guess.
- **Confidence (High/Medium/Low)** — the AI's certainty in a claim, with basis + Evidence used / Missing /
  Assumptions / Blockers / Next actions. **Independent of severity.**
- **needs-verification** — a finding not yet reproduced or root-caused; reported honestly, not inflated.
- **Human-approval gate** — a checkpoint where a human must approve before an outward/destructive action.
- **Governed action** — any write/submit/publish/delete/send; always requires approval.
- **Recommend-only** — the AI recommends (esp. release readiness); a human decides. It never approves releases.

## Workflow & agents
- **Skill / Agent** — a specialized, runnable QA capability (`.claude/skills/qa-*`). 11 core + Orchestrator +
  Bootstrap.
- **Orchestrator** — `qa-orchestrator`; sequences the specialist skills into the end-to-end workflow.
- **Global QA Workflow** — the 15-stage pipeline (`docs/WORKFLOW.md`).
- **Hand-off** — the artifact one skill produces for the next (skills communicate via artifacts, not hidden state).
- **Standard Output Contract** — the uniform 9-section output shape every skill/template emits.
- **Author-once / run-free** — AI authors/analyzes once; deterministic tools/CI execute forever with no AI
  in the loop.

## Testing concepts
- **Risk-based testing** — allocate depth by **impact × likelihood**, not uniformly.
- **Risk register** — ranked list of risk items with impact/likelihood scores.
- **Blast radius** — the full set of features/modules a code change can affect (direct + indirect).
- **Smoke vs Regression** — smoke = fast critical-path set (every build); regression = full (pre-release/nightly).
- **Coverage** — measured against **acceptance criteria + risk**, never by case count; gaps always reported.
- **Traceability** — the linkage requirement ↔ case ↔ automation ↔ defect (↔ run).
- **Localization (of a defect)** — attributing a failure to a layer: frontend / backend / data / config /
  native-crash. *(Distinct from l10n below.)*
- **Flaky** — an intermittent, non-deterministic failure; a **cross-run** verdict (a single run cannot prove it).
- **Failure pattern** — a recurring failure signature promoted to enforced knowledge + a regression test.
- **Module invariant** — a rule that must always hold for a module; checked on every relevant change.
- **Promotion** — moving a recurring/incident/invariant finding into enforced knowledge (`N≥2` or
  incident/security/data-integrity, or invariant) + a permanent regression case.
- **Marker** — a unique stamp on created test data for unambiguous lookup/cleanup.

## Disciplines (test types)
- **a11y (accessibility)** · **l10n/i18n (localization/internationalization)** · **compatibility** (devices/
  OS/browsers) · **performance** · **security** · **exploratory** (charter-based). See `testing_strategy/test-types/`.

## Integration & knowledge
- **Capability** — what an integration provides (e.g. `requirements`, `crash`); agents address capabilities,
  not vendors.
- **Adapter** — the component wrapping a vendor to a capability (`integrations/*`); swapping vendors changes
  one adapter.
- **MCP** — Model Context Protocol connection to an external system, reached through an adapter.
- **System of Record (SoR)** — the authoritative source for a data type (Jira=requirements/defects,
  Zephyr=cases/coverage, GitHub=code, Crashlytics=crash…); wins on conflict.
- **RAG / Knowledge Base** — the retrieval-augmented memory (`knowledge/`); retrieved before reasoning,
  grown by ingestion + promotion.
- **Entry** — one atomic fact/pattern/invariant file in the KB (`entry-schema.md`).
- **Retrieval / Ingestion / Promotion** — query the KB / store new learnings / make recurring learnings
  permanent.

## Framework structure
- **Framework core** — the reusable, client-agnostic parts; identical for every client, never edited per client.
- **Client project** — `clients/<name>/`; context + config only, deep-merged over defaults (client wins).
- **Project Bootstrap** — the component (`project_context/` + `/qa-project-bootstrap`) that stands up a new
  client without modifying the framework.
- **Plugin** — an additive agent/capability registered via an extension point (`docs/EXTENDING.md`); no core change.
- **Deep-merge (⊕)** — `effective = framework defaults ⊕ clients/<name>/config`; client overrides win.
