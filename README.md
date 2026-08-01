# AI-QA-Framework

> **An AI Quality-Engineering Operating System** — a reusable, enterprise, vendor-independent, evidence-driven,
> human-governed framework that makes an AI behave like a Senior QA Engineer across the entire lifecycle.

![Version](https://img.shields.io/badge/version-1.0.0-0B2545)
![License](https://img.shields.io/badge/license-MIT-12B5A5)
![Status](https://img.shields.io/badge/status-v1.0%20release-3E8E7E)
![Skills](https://img.shields.io/badge/AI%20skills-13-1B6CA8)
![Templates](https://img.shields.io/badge/templates-12-1B6CA8)
![Integrations](https://img.shields.io/badge/MCP%20adapters-9-1B6CA8)
![Governance](https://img.shields.io/badge/governance-human--in--the--loop-F4A62A)

A reusable, enterprise-grade **AI Quality Engineering framework**. It makes an AI system behave like an
experienced **Senior QA Engineer and Quality Engineering Lead** across the full quality lifecycle —
requirement analysis, design review, test strategy, test-case generation, automation, execution analysis,
runtime/observability analysis, root-cause analysis, defect reporting, and release-readiness assessment.

> **The framework is generic and stays unchanged for every client.** All client-specific detail lives in
> `clients/<name>/`. There is **no** client, telecom, or fintech logic anywhere in the framework core.

---

## Principles (non-negotiable)
Reusable · Modular · Scalable · Maintainable · Extensible · Enterprise-Ready · Vendor-Independent ·
Framework-Independent · **Evidence-Driven** · **Human-Governed**.

Two that shape everything:
- **Evidence-Driven** — every conclusion is traceable to an artifact (a log, a response, a screenshot, a
  requirement). The AI labels each statement as **Observed / Evidence / Recommendation / Assumption /
  Unknown** and reports **confidence**. It never fabricates.
- **Human-Governed** — the AI *analyzes, recommends, and drafts*; humans *decide, approve, and sign off*.
  The AI **never approves a release** and **never performs an outward/destructive action without approval.**

## Economic model
**AI authors and analyzes once; deterministic tools and CI execute forever.** Authoring a test or an
analysis costs tokens deliberately, once. Running committed automation is a plain CLI/CI command with no AI
in the loop. The framework is designed so re-runs and re-analysis never re-spend tokens on solved work.

---

## Capability scope
Mobile QA · Web QA · API QA · Automation QA · Performance · Security · Accessibility · Localization ·
Compatibility · Exploratory · Root-Cause Analysis · Release-Readiness Assessment.

## Layered architecture (see `docs/ARCHITECTURE.md` for the full spec)
```
        ┌─────────────────────────────────────────────────────────────┐
Layer 6 │ GOVERNANCE      CLAUDE.md — identity, guardrails, human gates │
        ├─────────────────────────────────────────────────────────────┤
Layer 5 │ ORCHESTRATION   Global QA Workflow (stage → skill → MCP)      │
        ├─────────────────────────────────────────────────────────────┤
Layer 4 │ AGENTS (Skills) 11 specialized reusable QA agents            │
        ├─────────────────────────────────────────────────────────────┤
Layer 3 │ KNOWLEDGE       RAG knowledge base + retrieval/ingestion      │
        ├─────────────────────────────────────────────────────────────┤
Layer 2 │ INTEGRATION     MCP adapter layer + routing rules            │
        ├─────────────────────────────────────────────────────────────┤
Layer 1 │ EXECUTION       Maestro · Playwright · API · Proxy · Crash    │
        └─────────────────────────────────────────────────────────────┘
             ▲ CONFIGURATION binds all layers per project ▲
             clients/<name>/  (context + config only — never framework edits)
```

## Repository map
| Folder | Layer | Responsibility |
|--------|-------|----------------|
| `CLAUDE.md` | 6 | AI QA Engineer identity, mindset, governance, guardrails *(Phase 2)* |
| `docs/` | — | Framework documentation: architecture, workflow, governance, glossary |
| `config/` | Config | Framework **default** policies (severity, confidence, retry, output, routing) |
| `project_context/` | Config | The **contract/schema** a client must supply; loader rules |
| `knowledge/` | 3 | RAG knowledge base structure + retrieval/ingestion rules |
| `prompts/` | 4 | Reusable prompt library, one per Skill |
| `skills/` | 4 | The 11 reusable QA agents (Skills) *(Phase 3)* |
| `templates/` | 4 | Reusable output templates (reviews, reports, RCA, …) *(Phase 4)* |
| `testing_strategy/` | 4 | QA methodology per discipline (risk-based, perf, security, a11y, …) |
| `automation/` | 1/4 | Automation framework standards (Maestro/Playwright/API, POM, flaky, self-heal) |
| `test_cases/` | 4 | Test-case authoring standards + traceability/coverage model |
| `reports/` | 4 | Report standards + emitted run reports (runtime output) |
| `requirements/` | 4 | Requirement-analysis & gap-analysis standards |
| `defects/` | 4 | Defect taxonomy, bug-report & RCA standards, lifecycle |
| `integrations/` | 2 | MCP adapter contracts + routing rules *(Phase 6)* |
| `source_code/` | 1–3 | Executable engine, MCP adapters, runners, RAG, plugins |
| `clients/` | Config | Per-client instances (context + config only) *(example in Phase 8)* |

## How a client is onboarded (no framework changes, ever)
1. Create `clients/<name>/`.
2. Fill `project_context/` from the framework schema (stack, environments, Jira/Git/Figma, business rules).
3. Point `config/` overrides at the client's MCP endpoints and policy tweaks.
4. Seed `knowledge/` overrides (client architecture, known issues, release history).
5. Run the workflow — the framework core is untouched.

## Extensibility
New agents (Visual, Accessibility, Security, Performance, API-Contract, Test-Data, Regression-Optimization,
Self-Healing, Release-Prediction, Root-Cause-Prediction) plug in as **new Skills + a prompt + optional
`source_code/plugins/` module + a workflow hook** — no core changes. See `skills/README.md` and
`source_code/plugins/README.md`.

## What's inside (v1.0)
| Component | Delivered |
|---|---|
| **Governance** | `CLAUDE.md` — 18-section operating constitution (evidence classes, confidence, human gates) |
| **13 AI Skills** | 11 QA agents + **QA Orchestrator** + **Project Bootstrap** (`.claude/skills/`) |
| **12 Templates** | one per output artifact, all on the Standard Output Contract (`templates/`) |
| **Knowledge Base** | RAG: entry-schema + retrieve/ingest/**promote** rules + 22 categories (`knowledge/`) |
| **9 MCP adapters** | Jira · GitHub · Figma · Zephyr · Maestro · Playwright · Proxy · Crashlytics · Knowledge (`integrations/`) |
| **Project Bootstrap** | onboard any client with 8 inputs, zero core edits (`project_context/`, `clients/_TEMPLATE/`) |
| **Documentation** | Architecture · Workflow · Governance · Onboarding · Extending · Glossary (`docs/`) |
| **Example client** | `clients/example-project/` — a full, framework-unmodified configuration |
| **Executive deck** | `docs/EXECUTIVE_PRESENTATION.{md,pptx,pdf}` + editable diagrams (`docs/diagrams/`) |

## Documentation
Start with [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md), then
[`docs/WORKFLOW.md`](docs/WORKFLOW.md) · [`docs/GOVERNANCE.md`](docs/GOVERNANCE.md) ·
[`docs/ONBOARDING.md`](docs/ONBOARDING.md) · [`docs/EXTENDING.md`](docs/EXTENDING.md) ·
[`docs/GLOSSARY.md`](docs/GLOSSARY.md). Honest self-assessment in
[`docs/REVIEW-v1.md`](docs/REVIEW-v1.md) with the [`docs/PUNCHLIST-v1.1.md`](docs/PUNCHLIST-v1.1.md).

## Status & honesty note
**v1.0 — complete and demonstrated.** The framework is fully specified end-to-end, with a governance layer,
13 runnable skills, 12 templates, a seeded knowledge base, a 9-adapter integration layer, full documentation,
and a worked example client. Self-assessed production readiness is **78/100** (see `docs/REVIEW-v1.md`): the
core is complete; a documented set of standards/config substrate files and self-validation is scheduled for
**v1.1** (see [`ROADMAP.md`](ROADMAP.md) and `docs/PUNCHLIST-v1.1.md`). Nothing here is overstated — current
capabilities and roadmap are kept explicitly separate, consistent with the framework's own evidence rules.

## Project
[Changelog](CHANGELOG.md) · [Release notes](RELEASE_NOTES.md) · [Roadmap](ROADMAP.md) ·
[Contributing](CONTRIBUTING.md) · [Code of Conduct](CODE_OF_CONDUCT.md) · [Security](SECURITY.md) ·
[License: MIT](LICENSE)

*Built as a portfolio demonstration of enterprise AI-QA architecture. All example data is fictional; the
framework contains no client, domain, or regulated logic.*
