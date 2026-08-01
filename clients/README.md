# clients/ — Client Instances

## Purpose
Where **every client project** is configured. The framework core stays identical for all clients; all
variation lives here. A client folder is **configuration + context only** — never framework logic, and the
framework is **never modified** for a client.

## Responsibilities
- Hold one folder per client (`clients/<name>/`) providing exactly what the framework needs to operate on
  that project — inheriting all behavior, agents, standards, and workflow from the core.
- Carry **only** project-specific data (see contents below); everything else is inherited.

## What a client folder contains (and nothing more)
```
clients/<name>/
  project_context/     # instance of project_context/ schema: overview, stack, architecture,
                       #   Jira config, Git repo, Figma, API docs, environments, business rules,
                       #   known issues, release history, test-data configuration
  config/              # OVERRIDES only (MCP endpoints/cred refs, policy tweaks, enabled skills/plugins)
  knowledge/           # client-specific KB overrides (architecture, known issues, regression history)
  test_cases/          # generated cases specific to the client (or Zephyr-linked)
  reports/             # emitted run reports + evidence (runtime output)
  defects/             # client defect log (mirrors/links Jira)
```

## Inheritance model
`effective behavior = framework core ⊕ clients/<name>/` (deep-merge; client overrides win). Agents,
prompts, templates, testing strategy, automation standards, and the workflow all come from the core. If a
client seems to need a core change, that's a signal to **generalize the core**, not to fork it.

## Extension points
- Onboard a new client → copy `project_context/TEMPLATE.md`, fill it, add config overrides, seed knowledge.
  No core edits. See `docs/ONBOARDING.md` (Phase 7).
- `clients/example-project/` (Phase 8) will demonstrate a full, framework-unmodified configuration.

## Conventions
Secrets are referenced from a secrets manager/env, never committed. Client folders may be private/gitignored
per engagement. A client folder must be removable without affecting the framework or other clients.
