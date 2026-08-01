# Changelog

All notable changes to AI-QA-Framework are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) · Versioning: [SemVer](https://semver.org/).

## [1.0.0] — 2026-08-01
First public release. A complete, specified, enterprise AI Quality-Engineering framework.

### Added
- **Governance** — `CLAUDE.md`, an 18-section operating constitution: AI-QA identity, the five claim classes
  (Observed/Evidence/Recommendation/Assumption/Unknown), confidence model, human-approval gates,
  never-fabricate / never-approve-releases rules, MCP routing, output standards.
- **Architecture** — 6-layer model (Governance → Orchestration → Agents → Knowledge → Integration →
  Execution) documented in `docs/ARCHITECTURE.md`; per-folder responsibility READMEs.
- **13 AI Skills** (`.claude/skills/`) — 11 QA agents (Requirement Analysis, Git Impact, Design Review,
  Test Strategy, Test Case Generation, Automation Engineer, Execution Analysis, Proxy Analysis, Crash
  Analysis, Bug Reporting, Release Quality) + **QA Orchestrator** + **Project Bootstrap** — all on one
  canonical 17-section contract (`skills/_SKILL_TEMPLATE.md`).
- **12 output templates** (`templates/`) realizing the 9-section Standard Output Contract.
- **Knowledge Base (RAG)** (`knowledge/`) — entry schema + retrieval / ingestion / **promotion** rules
  (N≥2 / incident / invariant → permanent regression coverage) + 22 categories with seeded framework standards.
- **MCP Integration Layer** (`integrations/`) — adapter contract + routing rules + 9 adapters
  (Jira, GitHub, Figma, Zephyr, Maestro, Playwright, Proxy, Crashlytics, Knowledge Base); capability-not-vendor.
- **Project Bootstrap** (`project_context/`, `clients/_TEMPLATE/`) — onboard any client with 8 inputs and
  zero framework edits; guides, templates, checklists, and a runnable `qa-project-bootstrap` skill.
- **Documentation** (`docs/`) — Architecture, Workflow, Governance, Onboarding, Extending, Glossary.
- **Example client** — `clients/example-project/` (fictional "Notely"), a full framework-unmodified configuration.
- **Executive presentation** — `docs/EXECUTIVE_PRESENTATION.{md,pptx,pdf}` + editable diagrams
  (`docs/diagrams/*.svg`, `*.mmd`) and reproducible build scripts.
- **Self-assessment** — `docs/REVIEW-v1.md` (production-readiness review, 78/100) and
  `docs/PUNCHLIST-v1.1.md` (prioritized remediation).

### Known limitations (tracked for v1.1 — see ROADMAP.md)
- A referenced standards/config substrate (`config/*.yaml` and several `*/`-standards docs) and the
  agent `prompts/` are specified but not yet filled; `source_code/` is specification-only.
- Governance is enforced by design/instruction, not yet by automated hooks.
- No self-validation (link-checker / lint / contract tests) yet.

[1.0.0]: https://example.com/AI-QA-Framework/releases/tag/v1.0.0
