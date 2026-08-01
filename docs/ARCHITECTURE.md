# AI-QA-Framework — Architecture

The authoritative architecture specification. Defines the layers, the agent model, the MCP integration and
routing strategy, the global QA workflow, the knowledge/RAG model, the configuration/inheritance model, the
governance model, and the extensibility (plugin) model.

Audience: Senior QA Engineers and AI Engineers who maintain and extend the framework.

---

## 1. Design goals & constraints
- **Generic core, per-project edges.** The framework core never contains client/domain logic. Everything
  variable is injected via `clients/<name>/` (context + config). The same core serves unlimited clients.
- **Vendor- and framework-independent.** Tools (Jira, GitHub, Figma, Zephyr, Maestro, Playwright, proxy,
  Crashlytics) are reached only through the **MCP adapter layer** behind stable internal contracts. Swapping
  a vendor changes an adapter, not the agents or workflow.
- **Evidence-driven & human-governed.** See §7 Governance.
- **Author-once / run-free economics.** AI produces durable artifacts (cases, flows, analyses, knowledge);
  execution is deterministic (CLI/CI). Re-runs never re-spend AI tokens on solved work.

## 2. Layered architecture
```
Layer 6  GOVERNANCE      CLAUDE.md — identity, mindset, guardrails, human-approval gates, output standards
Layer 5  ORCHESTRATION   Global QA Workflow — sequences stages, routes each to a Skill + MCP(s)
Layer 4  AGENTS          11 reusable Skills (specialized QA agents) + prompts + templates
Layer 3  KNOWLEDGE       RAG knowledge base — standards, history, patterns; retrieval + ingestion rules
Layer 2  INTEGRATION     MCP adapter layer — one adapter per external system + routing rules
Layer 1  EXECUTION       Deterministic tools — Maestro, Playwright, API/proxy, crash sources, CI
         ─────────────────────────────────────────────────────────────────────────────────────
CONFIG   clients/<name>/  binds every layer to a concrete project (context + config only)
```
Dependencies point **downward only**: agents call integration + knowledge; the workflow calls agents;
governance constrains all. Nothing lower depends on anything higher. This is what keeps the core reusable.

## 3. Agent (Skill) architecture
Specialized agents, never one monolith. Each Skill is self-contained and reusable, and declares a fixed
**contract** so the orchestrator and other skills can compose them:

> **Purpose · Responsibilities · Inputs · Outputs · Required MCPs · Workflow · Reasoning steps ·
> Output format · Confidence reporting · Guardrails · Failure conditions · Extension points.**

Core agents (Phase 3):
| # | Agent (Skill) | Primary responsibility |
|---|---------------|------------------------|
| 1 | Requirement Analysis | Requirement → acceptance criteria, gaps, risks, testability |
| 2 | Git Impact Analysis | Diff/PR → affected areas → regression recommendation |
| 3 | Design Review | Figma/design → UX/Uge validation, missing states, a11y review |
| 4 | Test Strategy | Risk-based strategy: scope, types, depth, environments, entry/exit |
| 5 | Test Case Generation | Strategy → structured cases (positive/negative/edge/role), traceability |
| 6 | Automation Engineer | Cases → committed Maestro/Playwright/API automation (author-only) |
| 7 | Execution Analysis | Run results → pass/fail triage, flaky detection, coverage delta |
| 8 | Proxy Analysis | Traffic → API validation, perf & security observations, UI-vs-backend |
| 9 | Crash Analysis | Crashes/ANRs → reproduction, stack triage, stability signal |
| 10 | Bug Reporting | Findings → dedup'd, evidence-backed defects + traceability |
| 11 | Release Quality | Aggregate evidence → release-readiness assessment (recommend only) |

Agents communicate through **artifacts** (files in the KB / client folders), not hidden state — so any run
is auditable and resumable.

## 4. MCP integration & routing strategy
All external systems are accessed via MCP through the **integration layer** (`integrations/`,
`source_code/adapters/`). Each adapter exposes a stable internal capability; routing rules map a *task
intent* to the correct MCP. Clients override only endpoints/credentials.

| MCP | Framework capability | Used by (agents) |
|-----|----------------------|------------------|
| **Jira** | Requirements, acceptance criteria, epics, defects, traceability | Requirement, Bug, Release |
| **GitHub** | Repo, PRs, code review, impact analysis, regression recommendation | Git Impact |
| **Figma** | UI/UX review, design validation, missing states, a11y review | Design Review |
| **Zephyr** | Test cases, traceability, coverage | Test Case Generation, Release |
| **Maestro** | Mobile automation — regression, smoke | Automation, Execution |
| **Playwright** | Web automation — regression | Automation, Execution |
| **Proxy** | Traffic analysis, API validation, performance, security observations | Proxy Analysis |
| **Crashlytics** | Crash/ANR analysis, runtime stability, production investigation | Crash Analysis |
| **Knowledge Base** | Historical bugs, lessons, architecture, regression history, risks | ALL (retrieval) |

**Routing rules (summary — full matrix in `integrations/README.md`, Phase 6):**
- Read a requirement/criteria/epic → **Jira**. Write/update a defect → **Jira** (after human approval).
- "What changed / what to re-test" → **GitHub**. Design/UX/state/a11y questions → **Figma**.
- Author/store/trace a test case → **Zephyr**. Run mobile → **Maestro**; run web → **Playwright**.
- Inspect a request/response, latency, or security header → **Proxy**. A crash/ANR/stability question →
  **Crashlytics**. Any "have we seen this / what's the standard" → **Knowledge Base** first, always.
- If two MCPs could serve a task, prefer the **system of record** (Jira for requirements/defects, Zephyr
  for cases, GitHub for code). If a required MCP is unavailable, the agent degrades gracefully, records the
  gap as an **Unknown**, and never fabricates the missing data.

## 5. Global QA workflow (Layer 5)
Each stage names the responsible **Skill** and the **MCP(s)** it uses. Stages emit artifacts consumed by
the next; the human approves at governance gates (§7).

| # | Stage | Skill | MCP(s) | Output artifact |
|---|-------|-------|--------|-----------------|
| 1 | Requirement Analysis | Requirement Analysis | Jira, Knowledge | Requirement review + acceptance criteria |
| 2 | Git Impact Analysis | Git Impact Analysis | GitHub, Knowledge | Change-impact + regression scope |
| 3 | Figma Review | Design Review | Figma, Knowledge | Design/UX/a11y review + gaps |
| 4 | Requirement Gap Analysis | Requirement Analysis | Jira, Figma, Knowledge | Gap list + open questions |
| 5 | Risk Assessment | Test Strategy | Knowledge | Risk register (impact × likelihood) |
| 6 | Test Strategy | Test Strategy | Knowledge, Zephyr | Test strategy doc |
| 7 | Test Case Generation | Test Case Generation | Zephyr, Knowledge | Test cases + traceability |
| 8 | Automation Recommendation | Automation Engineer | Knowledge | Automate/manual decision per case |
| 9 | Automation Generation | Automation Engineer | Maestro, Playwright | Committed automated flows |
| 10 | Test Execution | Execution Analysis | Maestro, Playwright | Run results + evidence |
| 11 | Proxy Analysis | Proxy Analysis | Proxy | API/perf/security observations |
| 12 | Crash Analysis | Crash Analysis | Crashlytics | Crash/ANR triage + stability |
| 13 | Root Cause Analysis | Execution + Proxy + Crash | Knowledge | Correlated RCA (localized) |
| 14 | Bug Reporting | Bug Reporting | Jira, Knowledge | Evidence-backed defects |
| 15 | Release Readiness | Release Quality | Jira, Zephyr, Knowledge | Release-readiness report (recommend) |

The workflow is **composable, not rigid**: a change-only run may execute stages 2 → 5 → 7 → 10 → 15. The
orchestrator selects stages from the request + change-impact.

## 6. Knowledge / RAG model (Layer 3)
`knowledge/` holds framework-level standards + accumulated experience; each client adds overrides under
`clients/<name>/knowledge/`. Categories: testing-standards, architecture, previous-bugs, known-issues,
lessons-learned, security/performance patterns, accessibility, localization, compatibility, platform
(flutter/android/ios/web/api), automation-standards, regression-lessons, decision-history, module-library,
failure-patterns, module-invariants.

- **Retrieval:** every agent queries the KB *before* reasoning ("what's the standard / have we seen this?").
  Retrieval is scoped: framework standards ∪ client overrides, ranked by relevance + recency.
- **Ingestion:** confirmed findings are written back — a new recurring bug pattern, a regression lesson, a
  module invariant. The Bug and Execution agents propose entries; a human approves promotion.
- **Promotion to permanent knowledge:** an issue seen **N≥2** times, or any incident-class defect, is
  promoted from `previous-bugs`/`known-issues` into `failure-patterns`/`module-invariants` so future runs
  test for it automatically. Full rules in `knowledge/README.md` (Phase 5).

## 7. Governance model (Layer 6)
Defined in full in `CLAUDE.md` (Phase 2). Invariants:
- The AI **classifies every claim** as **Observed / Evidence / Recommendation / Assumption / Unknown** and
  attaches a **confidence** level with the basis for it.
- The AI **never fabricates** data, results, or evidence. Missing data is an **Unknown**, not a guess.
- The AI **never approves a release** and **never signs off** — it produces a recommendation; a human
  decides.
- **Human-approval gates** precede any outward/destructive action: writing to Jira, pushing code/PRs,
  submitting data in a live environment, or running write-flows in a real tenant.
- All outputs follow the **default output structure** (summary → evidence → analysis → recommendation →
  confidence → open questions).

## 8. Configuration & inheritance model
- `config/` = framework **defaults** (severity taxonomy, confidence model, retry/flaky policy, output
  standards, MCP routing defaults).
- `clients/<name>/config/` = **overrides only** (endpoints, credentials refs, policy tweaks, enabled
  skills/plugins). Resolution is **deep-merge: client overrides framework**; the framework core is never
  edited for a client.
- `project_context/` defines the **schema** a client must satisfy; `clients/<name>/project_context/` is the
  instance. Missing required context is surfaced as an Unknown, not assumed.

## 9. Extensibility (plugin model)
A new capability = **new Skill (`skills/`) + prompt (`prompts/`) + optional executable module
(`source_code/plugins/`) + optional template (`templates/`) + a workflow hook**. The agent contract (§3)
and the adapter contract (§4) are the only interfaces a plugin must satisfy. Planned examples: Visual
Testing, Accessibility, Security, Performance, API-Contract, Test-Data, Regression-Optimization,
Self-Healing, Release-Prediction, Root-Cause-Prediction. No core change is required to add any of them.

## 10. Build roadmap
Phase 1 (this) structure & architecture → 2 CLAUDE.md → 3 Skills → 4 Templates → 5 Knowledge →
6 MCP integration → 7 Documentation → 8 Example client. Each phase fills folders already documented here.
