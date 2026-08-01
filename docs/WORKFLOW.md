# Global QA Workflow — Stage Reference

Deep reference for the end-to-end workflow. `docs/ARCHITECTURE.md` §5 is the authoritative summary; this doc
details each stage. The **QA Orchestrator** (`/qa-orchestrator`) sequences these stages; a human owns every
governance gate and the final release decision.

## Principles the workflow obeys
- **Composable, not rigid** — the Orchestrator selects the applicable stages from the objective + change
  blast radius. A docs-typo fix runs a short path (2 → 5 → 7 → 10 → 15); a new payments-like feature runs
  the full path. Skipped stages are recorded as gaps, never silently omitted.
- **Artifact-driven** — each stage reads prior artifacts and writes its own (see each Skill's *Produced
  Artifacts*), so runs are auditable and resumable.
- **Author-once / run-free** — automation is *authored* by a stage; *execution* is a deterministic CI/CLI
  step with no AI in the loop.
- **Gated** — any outward/destructive step pauses for human approval (see `GOVERNANCE.md`).

## Stages
Legend: **Skill** = responsible agent · **MCP** = capability used · **Artifact** = output (template) ·
**Gate** = human approval needed?

| # | Stage | Skill | MCP(s) | Artifact (template) | Gate |
|---|-------|-------|--------|---------------------|------|
| 1 | Requirement Analysis | qa-requirement-analysis | Knowledge, Jira, Figma | Requirement Review (`requirement-review`) | no |
| 2 | Git Impact Analysis | qa-git-impact-analysis | GitHub, Knowledge | Change-Impact & Regression Scope (`regression-strategy`) | no |
| 3 | Figma / Design Review | qa-design-review | Figma, Knowledge | Design Review (`design-review`) | no |
| 4 | Requirement Gap Analysis | qa-requirement-analysis | Jira, Figma, Knowledge | Gap section of Requirement Review | no |
| 5 | Risk Assessment | qa-test-strategy | Knowledge | Risk Register (`risk-assessment`) | no |
| 6 | Test Strategy | qa-test-strategy | Knowledge, Zephyr | Test Strategy (`test-strategy`) | no |
| 7 | Test Case Generation | qa-test-case-generation | Knowledge, Zephyr, Jira | Case Suite + Traceability (`zephyr-test-case`) | **yes** if authoring in Zephyr |
| 8 | Automation Recommendation | qa-automation-engineer | Knowledge | Automation Recommendation (`automation-recommendation`) | no |
| 9 | Automation Generation | qa-automation-engineer | Maestro, Playwright, GitHub | Authored flows + runner | **yes** to commit/PR |
| 10 | Test Execution | *CI/CLI (no AI)* → qa-execution-analysis | Maestro, Playwright, GitHub | Execution Report (`execution-report`) | no (analysis); running is deterministic |
| 11 | Proxy Analysis | qa-proxy-analysis | Proxy, Knowledge | RCA/network (`root-cause-analysis`) | no (write-flow probes gated) |
| 12 | Crash Analysis | qa-crash-analysis | Crashlytics, Knowledge | RCA/crash (`root-cause-analysis`) | no |
| 13 | Root Cause Analysis | execution + proxy + crash | Knowledge | Correlated RCA (`root-cause-analysis`) | no |
| 14 | Bug Reporting | qa-bug-reporting | Knowledge, Jira | Defect (`bug-report`) | **yes** to file to tracker |
| 15 | Release Readiness | qa-release-quality | Knowledge, Jira, Zephyr, GitHub, Crashlytics | Release Readiness (`release-readiness-report`) | **decision is the human's; agent recommends only** |

## Stage detail (inputs → output)
1. **Requirement Analysis** — in: requirement (Jira)/spec + design (Figma) + KB. out: verifiable acceptance
   criteria, test conditions, gaps, testability verdict, seed risk. → feeds 5, 6, 7.
2. **Git Impact** — in: PR/diff/branch + module map (KB). out: behavioral change, affected areas, blast
   radius, regression scope + new-cases-needed. → scopes 5, 6, 9, 10, 15.
3. **Design Review** — in: Figma + criteria + (optional) build. out: state-coverage verdict, a11y/l10n
   findings, design⇄req/impl gaps, design test conditions. → feeds 4, 6, 7.
4. **Requirement Gap Analysis** — consolidates 1+3 into the definitive gap/open-question list.
5. **Risk Assessment** — in: 1+2+3 + history (KB). out: ranked risk register (impact × likelihood).
6. **Test Strategy** — in: risk register + constraints. out: scope (in/out), test types × depth,
   environments/data, measurable entry/exit criteria. → feeds 7, 8, 15.
7. **Test Case Generation** — in: strategy + conditions + failure-patterns. out: structured cases
   (pos/neg/edge/role/data/state) + regression cases + traceability + automation candidacy. → feeds 9, 10.
8. **Automation Recommendation** — automate-now / defer-blocked / keep-manual per case (ROI).
9. **Automation Generation** — authored Maestro/Playwright/API flows to standards, validated once, committed
   (gated) + runner wiring. → CI runs them.
10. **Test Execution** — CI/CLI runs the suite (no AI); qa-execution-analysis triages results, detects
    flakiness, computes coverage delta, routes failures. → feeds 11–14, 15.
11–13. **Proxy / Crash / RCA** — localize failures (UI vs backend vs data vs config vs crash frame) with
    evidence; correlate to change.
14. **Bug Reporting** — dedup'd, evidence-backed, severity-rated defects; file on approval; promote recurring
    ones to knowledge + regression cases.
15. **Release Readiness** — aggregate all evidence → GO/CONDITIONAL/NO-GO **recommendation** + release notes
    + human sign-off checklist. The human decides.

## Named pipelines (config-selectable)
Clients may define sequences in `clients/<name>/config/pipelines.md` (e.g. **PR-gate** = 2→5→7→9→10→14;
**hotfix** = 2→10→14→15; **full-regression** = all). The Orchestrator selects by objective.
