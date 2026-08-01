# config/ — Framework Default Configuration

## Purpose
The framework's **default policies** — the behavior that applies to every project unless a client overrides
it. This is the tuning surface that keeps agent behavior consistent and auditable across clients.

## Responsibilities
- Define **default** values for: severity/priority taxonomy, confidence model, retry & flaky-test policy,
  evidence/output standards, and MCP routing defaults.
- Provide the **resolution contract**: `effective = deep-merge(framework config, clients/<name>/config)` —
  client overrides win; the framework core is never edited per client.
- Stay **data, not logic** — declarative policy files an agent reads, not code paths.

## Expected files
- `defaults.yaml` — global toggles, enabled skills/plugins, default environments model.
- `severity-taxonomy.yaml` — Blocker/High/Medium/Low definitions + examples + SLA hints.
- `confidence-model.yaml` — confidence levels + the evidence basis each requires.
- `output-standards.yaml` — the default output structure + evidence-labeling rules.
- `retry-flaky-policy.yaml` — retry counts, flaky quarantine thresholds, self-heal switches.
- `mcp-routing.yaml` — default task-intent → MCP routing (mirrors `integrations/`).

## Extension points
- New policy area → add a new `*.yaml`; document it here and reference from `ARCHITECTURE.md`/`CLAUDE.md`.
- Never hardcode a client value here — that belongs in `clients/<name>/config/`.

## Conventions
Secrets are **never** stored here — only references/keys resolved from the environment or a secrets manager.
Every policy file is versioned; changes are reviewed like code.
