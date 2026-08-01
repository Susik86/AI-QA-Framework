# docs/ — Framework Documentation

## Purpose
Human-facing documentation about the framework itself (not about any client). The single source of truth
for how AI-QA-Framework is designed, governed, and extended.

## Responsibilities
- Hold the authoritative **architecture** spec and the **global QA workflow**.
- Document **governance**, contribution rules, versioning, and the glossary of QA/AI terms used framework-wide.
- Explain **how to onboard a client** and **how to add a plugin/agent** without touching the core.

## Expected files
- `ARCHITECTURE.md` — layers, agents, MCP routing, workflow, knowledge, governance, extensibility *(present)*.
- `WORKFLOW.md` — deep dive on each workflow stage (inputs, skill, MCP, artifact, gate) *(Phase 7)*.
- `GOVERNANCE.md` — evidence classes, confidence model, human-approval gates, AI limitations *(Phase 7)*.
- `ONBOARDING.md` — step-by-step client onboarding *(Phase 7/8)*.
- `EXTENDING.md` — how to add a Skill/plugin/adapter *(Phase 7)*.
- `GLOSSARY.md`, `VERSIONING.md`, `CONTRIBUTING.md` *(Phase 7)*.

## Extension points
- New cross-cutting concern → add a top-level doc here and link it from `ARCHITECTURE.md`.
- Diagrams live alongside as `*.md`/`*.svg`; keep them regenerable, not hand-pixel-edited.

## Conventions
Docs describe the framework generically. Any example must be illustrative, never a real client. Keep
`ARCHITECTURE.md` authoritative — other docs reference it rather than restating it.
