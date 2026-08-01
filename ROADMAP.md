# Roadmap

Public roadmap for AI-QA-Framework. Current capabilities and future work are kept explicitly separate,
consistent with the framework's own evidence rules. Detailed remediation lives in `docs/PUNCHLIST-v1.1.md`;
the production-readiness assessment is in `docs/REVIEW-v1.md`.

## ✅ v1.0 — Released (2026-08-01)
Complete, specified enterprise framework: governance (`CLAUDE.md`), 6-layer architecture, 13 skills
(11 agents + Orchestrator + Bootstrap), 12 templates, RAG knowledge base (22 categories), 9 MCP adapter
specs, Project Bootstrap, full documentation, a worked example client, and an executive presentation.
Self-assessed readiness **78/100**.

## 🔜 v1.1 — "Complete & self-validating" (next)
Goal: close the spec-vs-substrate gap and make the framework validate itself — **no new scope**.
- Fill the referenced `config/*.yaml` policy substrate (severity, confidence, routing, output, retry, defaults).
- Fill referenced standards/methodology docs (`testing_strategy/`, `automation/`, `requirements/`,
  `defects/`, `test_cases/`, `reports/`).
- Resolve the `prompts/` layer (single source of agent reasoning).
- Add a **link/reference validator** + **skill/template lint** in CI (zero dangling references).
- Align the `source_code/` executable story (reposition or thin-implement).
- Add `CHANGELOG` discipline + compatibility notes.
- **Exit:** zero dangling references · CI green · re-review target **≥ 90/100**.

## 🌐 v2.0 — "Enforced & executable platform"
- **Hook-enforced governance** — approval gates enforced by tooling, not only instructions.
- **Executable engine** — implement `source_code/` orchestration, live MCP adapters, deterministic runners,
  and a RAG index over `knowledge/` (atomic entries + embeddings).
- **First plugin agents** — Accessibility, API-Contract, Security (via the documented extension path).
- **Scale hardening** — parallel-stage orchestration, large knowledge bases, multi-client concurrency,
  telemetry on agent decisions and defect-escape.
- **Closed-loop learning** — wire release `decision-history` outcomes into a Release-Prediction plugin.

## How to influence the roadmap
Open a Feature Request (see `.github/ISSUE_TEMPLATE/`) or start a discussion. Priorities weigh enterprise
value, reusability, and the framework's governance principles.
