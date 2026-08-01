# clients/_TEMPLATE/ — Copyable Client Skeleton

The starting point for a new client project. **Copy, don't edit here:**
`cp -r clients/_TEMPLATE clients/<name>` (or run `/qa-project-bootstrap`, which does this on approval).

## Structure
```
clients/<name>/
  project_context/   [REQUIRED]  project-context.md + technology-stack.md (from project_context/ templates)
  config/            [REQUIRED]  overrides only: MCP endpoints + credential REFERENCES, enabled skills/plugins,
                                 gate/severity/threshold tweaks, environment map, mcp-status.md, pipelines.md
  knowledge/         [REQUIRED]  client memory: architecture/, known-issues/, release-history/ (+ more over time)
  test_cases/        [OPTIONAL]  generated cases + traceability (or Zephyr-linked)
  reports/           [OPTIONAL]  execution/coverage/change-impact/crash/network/release/orchestration outputs
  defects/           [OPTIONAL]  local defect log + records (mirror/link to the tracker)
```

## Rules
- **Inherit, don't duplicate:** the framework's CLAUDE.md, skills, prompts, templates, standards, and
  knowledge *standards* are inherited — never copied into a client.
- **Config = overrides only:** set just what differs from framework `config/` defaults.
- **Secrets by reference only** — never commit credential values.
- **A client folder must be removable** without affecting the framework or other clients.

## Onboarding
Follow `project_context/BOOTSTRAP-GUIDE.md` + `SETUP-CHECKLIST.md`, or invoke `/qa-project-bootstrap`.
Validate with `project_context/VALIDATION-CHECKLIST.md` before starting QA.
