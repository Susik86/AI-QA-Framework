# project_context/ — Project Context Contract

## Purpose
Defines the **contract** every client must satisfy before the framework can operate on their project. This
folder holds the **schema and template** — never real client data (that lives in `clients/<name>/project_context/`).

## Responsibilities
- Specify exactly what a project must declare so agents can reason without guessing: platforms, stack,
  environments/tenants, systems of record (Jira/Git/Figma/Zephyr), API surface, roles/permissions model,
  business rules, known constraints, release history pointers, and test-data configuration.
- Define **required vs optional** fields and how missing context is handled (surfaced as an **Unknown**,
  never assumed).
- Provide the **loader rules**: how the framework reads a client's context and merges it with defaults.

This folder is also the home of the **Project Bootstrap** component — the guides, templates, and checklists
that let anyone stand up a new client project without modifying the framework (runnable via
`/qa-project-bootstrap`).

## Contents (Project Bootstrap component)
| File | Role |
|------|------|
| `BOOTSTRAP-GUIDE.md` | Master guide: the framework/project boundary + 8-step procedure |
| `SETUP-CHECKLIST.md` | New Project Setup Checklist (end-to-end, top-to-bottom) |
| `TEMPLATE-project-context.md` | Project Context Template (the eight required inputs) |
| `TEMPLATE-technology-stack.md` | Technology Stack Template |
| `MCP-CONNECTION-CHECKLIST.md` | Connect/verify each MCP by capability (secrets by reference) |
| `KNOWLEDGE-INITIALIZATION.md` | Seed & grow the client Knowledge Base |
| `REQUIRED-VS-OPTIONAL.md` | What's required vs optional vs inherited (the boundary contract) |
| `VALIDATION-CHECKLIST.md` | Pre-QA validation gate (PASS/CONDITIONAL/BLOCKED) |
| `ONBOARDING-PROMPT.md` | The reusable AI onboarding prompt (used by `/qa-project-bootstrap`) |
| `clients/_TEMPLATE/` | The copyable client skeleton (sibling folder) |

*(Planned normative companions, to formalize later: `project-context.schema.md`, `loader-rules.md`. The
templates + REQUIRED-VS-OPTIONAL currently serve as the working contract.)*

## The eight required project inputs (everything else is inherited)
Project information · Technology stack · Jira · GitHub · Figma · API documentation · Business rules ·
Environment information. See `REQUIRED-VS-OPTIONAL.md` for the full required/optional/inherited breakdown.

## Extension points
- New capability that needs project input → add a field to the schema (backward-compatible/optional first),
  document its default and its "unknown" behavior.
- Plugins may declare additional context requirements in their own manifest, validated against this schema.

## Conventions
The schema is generic — no client/domain-specific fields. If a field only makes sense for one client, it
belongs in that client's folder, not here.
