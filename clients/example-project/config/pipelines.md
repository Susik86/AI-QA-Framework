# Named Pipelines — Notely (example-project)

Stage sequences the **QA Orchestrator** (`/qa-orchestrator`) selects by objective. Stage numbers per
`docs/WORKFLOW.md`. These are client selections; the workflow logic itself is inherited unchanged.

| Pipeline | When | Stages | Notes |
|----------|------|--------|-------|
| **pr-gate** | every PR (CI) | 2 → 5 → 7 → 9 → 10 → 14 | change-scoped: impact → risk → cases → automate → run smoke+impact-regression → report bugs. Fast. |
| **feature-full** | new feature to release | 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11/12 → 13 → 14 → 15 | full pipeline incl. design review + RCA + release readiness. |
| **hotfix** | urgent fix | 2 → 10 → 14 → 15 | minimal: impact → run targeted → bug/verify → readiness. Widen if it touches auth/sync (invariant). |
| **nightly-regression** | scheduled | 10 (full regression) → 11/12 → 13 → 14 | full regression run + triage + RCA + defects. No AI in the run itself. |
| **release-readiness** | pre-release | 15 (aggregates prior artifacts) | GO/CONDITIONAL/NO-GO recommendation + sign-off checklist. Human decides. |

## Selection rules
- Objective mentions a PR/branch → **pr-gate** (unless it touches auth/sync/data — then widen toward
  feature-full; sync is a `module-invariant`).
- "Full QA on <feature>" → **feature-full**.
- "Are we ready to release <build>" → **release-readiness**.
- Scheduled CI → **nightly-regression**.

Governance gates (Zephyr authoring, GitHub commit/PR, Jira filing) still pause for human approval within any
pipeline; the release decision is always the human's.
