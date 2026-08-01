# clients/example-project/ — Worked Example

A complete, **framework-unmodified** client configuration for a **fictional, generic** product — **"Notely"**,
a cross-platform notes & tasks app (web + iOS + Android + REST API). It exists to demonstrate that onboarding
a client is pure *configuration + context* — every agent, template, standard, and workflow is **inherited**
from AI-QA-Framework; nothing in the framework core was touched to create this.

> ⚠️ Everything here is **fictional and illustrative** — no real client, no real credentials (references
> only), no domain/regulated logic. Copy the *shape*, not the content.

## What this example contains (and only this)
```
example-project/
  project_context/
    project-context.md        # the 8 inputs, filled
    technology-stack.md        # platforms, frameworks, tooling
  config/
    config.yaml                # OVERRIDES only (deep-merged over framework config/ defaults)
    mcp-status.md              # which capabilities are connected vs gaps
    pipelines.md               # named orchestration pipelines
  knowledge/
    architecture/mod-overview.md   # seeded client architecture (module map + critical paths)
    known-issues/ki-offline-sync-duplicate.md
    release-history/rel-2026-06.md
  reports/
    onboarding-validation.md   # sample readiness report (Standard Output Contract)
  test_cases/  defects/        # populated at runtime (see their READMEs)
```

## How it was created
1. `cp -r clients/_TEMPLATE clients/example-project`
2. Filled `project_context/` from `project_context/TEMPLATE-*.md`.
3. Connected MCPs (`project_context/MCP-CONNECTION-CHECKLIST.md`) → `config/`.
4. Seeded `knowledge/` (`project_context/KNOWLEDGE-INITIALIZATION.md`).
5. Validated (`project_context/VALIDATION-CHECKLIST.md`) → `reports/onboarding-validation.md`.
6. Ready for `/qa-orchestrator` or any specialist skill. **Zero framework files changed.**

## Try it
Open AI-QA-Framework as the project, then (illustratively): `/qa-requirement-analysis` on a Notely ticket,
or `/qa-orchestrator` with objective "full QA to release readiness for the Share-note feature".
