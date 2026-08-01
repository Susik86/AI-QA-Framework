# New Project Setup Checklist

Complete top-to-bottom to onboard a client. **No framework files are edited** — every action targets
`clients/<name>/` or an MCP connection. Check each box; unresolved Required items become explicit Unknowns.

## 0. Prerequisites
- [ ] AI-QA-Framework available (nested repo, or framework skills installed at user scope).
- [ ] Client name chosen (kebab-case) → `<name>`.
- [ ] Access confirmed to the client's Jira, GitHub, Figma, API docs, and test environments.

## 1. Scaffold the client
- [ ] `cp -r clients/_TEMPLATE clients/<name>` (or recreate the subfolders).
- [ ] Confirm subfolders exist: `project_context/ config/ knowledge/ test_cases/ reports/ defects/`.

## 2. Project context (Required)
- [ ] Copy `TEMPLATE-project-context.md` → `clients/<name>/project_context/project-context.md`.
- [ ] Fill **Project information** (name, description, teams, links).
- [ ] Fill **Business rules** (domain rules, roles/permissions model, critical flows).
- [ ] Fill **Environment information** (environments/tenants, URLs, device/browser targets, test-data +
      credential *references*).

## 3. Technology stack (Required)
- [ ] Copy `TEMPLATE-technology-stack.md` → `clients/<name>/project_context/technology-stack.md`.
- [ ] Fill platforms, frameworks, languages, build/CI, automation tooling, and any known constraints.

## 4. Systems of record (Required)
- [ ] **Jira**: base URL + project key(s) + issue-type/field conventions recorded in project context.
- [ ] **GitHub**: repository(ies) + default branch + PR conventions recorded.
- [ ] **Figma**: file/project links for the surfaces under test recorded.
- [ ] **API documentation**: base URLs + OpenAPI/contract location + auth model recorded.

## 5. MCP connections
- [ ] Complete `MCP-CONNECTION-CHECKLIST.md`.
- [ ] Endpoints + credential *references* placed in `clients/<name>/config/` (secrets by reference only).
- [ ] `claude mcp list` shows the required MCPs connected (or the gap is recorded).

## 6. Configuration overrides (only what differs)
- [ ] `clients/<name>/config/` sets: enabled skills/plugins, severity/gate/threshold tweaks, environment map,
      MCP endpoints. Omit anything inherited unchanged from framework `config/`.

## 7. Knowledge initialization
- [ ] Complete `KNOWLEDGE-INITIALIZATION.md` — seed `clients/<name>/knowledge/` with architecture, known
      issues, release history, and any prior regression lessons.

## 8. Validation
- [ ] Run `VALIDATION-CHECKLIST.md`; all Required fields present or recorded as explicit Unknowns.
- [ ] Secrets scan: no credentials committed; only references.

## 9. AI onboarding
- [ ] Run the **Project Onboarding Prompt** (`ONBOARDING-PROMPT.md`) or invoke `/qa-project-bootstrap`.
- [ ] The AI confirms: context loaded, MCPs reachable, knowledge seeded, readiness verdict + any Unknowns.

## 10. First run (smoke of the framework itself)
- [ ] Invoke a single agent (e.g. `/qa-requirement-analysis` on a real ticket) to confirm end-to-end wiring.
- [ ] Optionally invoke `/qa-orchestrator` on a small target to confirm the full pipeline + gates.

**Done when:** all Required boxes checked, validation passes, and the onboarding prompt returns a readiness
verdict with Unknowns listed. The framework itself was not modified.
