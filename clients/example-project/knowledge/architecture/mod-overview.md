---
id: architecture/mod-overview
title: Notely module map + critical paths + centrality
category: architecture
type: module-fact
scope: client:example-project
tags: [architecture, module, centrality, critical-paths, notely]
status: active
confidence: high
source: onboarding (repos notely/app-mobile, app-web, api)
created: 2026-07-01
updated: 2026-07-01
sightings: 0
links: [module-invariants/inv-sync-no-data-loss]
---
## Fact
Notely's modules and their QA centrality:
| Module | Repos/paths | Centrality | Notes |
|--------|-------------|-----------|-------|
| Auth / session | api `/auth`, shared clients | **foundational** | OAuth2/JWT; blast radius = everything |
| Sync engine | api `/sync`, mobile `sync/`, web `sync/` | **foundational** | offline edits, LWW + conflict flag — historically riskiest |
| Notes | `notes/` all clients | high | core CRUD |
| Tasks | `tasks/` all clients | high | core CRUD + completion |
| Sharing / collaborators | api `/share`, clients `sharing/` | high | role enforcement (server-side) |
| Workspaces | api `/workspaces` | high | tenant boundary; soft-delete + restore |
| Billing (free-tier caps) | api `/billing` | medium | 3-collaborator cap enforcement |

**Critical paths:** sign-in · create/edit note · create/complete task · share/invite · **offline edit →
sync** · workspace switch.

## Why it matters (QA impact)
Auth and Sync are foundational: a small change there has an outsized blast radius (Git Impact must widen
scope). Sharing must be verified **server-side** per role, not just via hidden UI.

## How to apply
On any change touching Auth or Sync, escalate regression scope and run the sync invariant checks. Treat
Sharing changes as permission-sensitive (test all roles).

## Evidence
Repo structure + business rules in `project_context/project-context.md`.
