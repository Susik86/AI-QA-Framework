# Project Bootstrap Guide

How to stand up a **brand-new AI QA project for any client without modifying AI-QA-Framework**. The
framework (CLAUDE.md, skills, prompts, templates, testing strategy, automation standards, integrations,
knowledge standards) is **inherited unchanged**. A new project supplies only *configuration + context*.

> **The golden boundary.** Framework = reusable, identical for every client, never edited per client.
> Project = `clients/<name>/` — context + config only, deep-merged over framework defaults (client wins).
> If a client seems to need a framework change, that is a signal to **generalize the framework**, not fork it.

---

## What a new project must provide (and nothing more)
1. **Project information** — name, description, teams, links.
2. **Technology stack** — platforms, frameworks, languages, tooling.
3. **Jira** — base URL, project key(s), issue-type/field conventions.
4. **GitHub** — repository/repositories, default branch, PR conventions.
5. **Figma** — file/project links for the surfaces under test.
6. **API documentation** — base URLs, OpenAPI/contract location, auth model.
7. **Business rules** — domain rules, roles/permissions model, critical flows.
8. **Environment information** — environments/tenants, URLs, device/browser targets, test-data + credential
   references (secrets by reference only).

Everything else — the agents, the workflow, the output contract, the standards, the governance — comes from
the framework.

## The bootstrap procedure (≈ 8 steps)
1. **Copy the skeleton** — `cp -r clients/_TEMPLATE clients/<name>` (or create `clients/<name>/` with the
   same subfolders: `project_context/ config/ knowledge/ test_cases/ reports/ defects/`).
2. **Fill Project Context** — copy `project_context/TEMPLATE-project-context.md` →
   `clients/<name>/project_context/project-context.md` and complete every **Required** field
   (`REQUIRED-VS-OPTIONAL.md`).
3. **Fill Technology Stack** — copy `project_context/TEMPLATE-technology-stack.md` →
   `clients/<name>/project_context/technology-stack.md`.
4. **Connect MCPs** — follow `MCP-CONNECTION-CHECKLIST.md`; put endpoints + credential *references* in
   `clients/<name>/config/`. Never commit secrets.
5. **Set config overrides** — in `clients/<name>/config/` set only what differs from framework defaults
   (enabled skills/plugins, severity/gate tweaks, environment map). Omit anything you don't override.
6. **Initialize knowledge** — follow `KNOWLEDGE-INITIALIZATION.md` to seed `clients/<name>/knowledge/`
   (architecture, known issues, release history) — the client's memory; framework standards are inherited.
7. **Validate** — run `VALIDATION-CHECKLIST.md`; resolve every Required gap or record it as an explicit
   Unknown (the framework will surface Unknowns, never fabricate).
8. **Onboard the AI** — run the **Project Onboarding Prompt** (`ONBOARDING-PROMPT.md`) or invoke
   `/qa-project-bootstrap`; the AI reads context + retrieves knowledge and confirms readiness before any QA
   activity.

## How inheritance works (nothing is duplicated into the client)
- The client's `CLAUDE.md` is (or `@`-includes) the framework `CLAUDE.md`; governance is not re-authored.
- Skills are discovered from the framework's `.claude/skills/`; the client does not copy them.
- Resolution at runtime: `effective = framework defaults ⊕ clients/<name>/config` (deep-merge; client wins).
- Project context + client knowledge are *added*, never overriding framework standards — they specialize them.

## Two ways to host a client project
- **Nested** (recommended for a monorepo of engagements): `clients/<name>/` inside AI-QA-Framework; skills
  resolve from the framework's `.claude/skills/`.
- **Standalone project**: a separate repo whose `CLAUDE.md` includes the framework's, with the framework's
  skills installed at user scope (`~/.claude/skills/`) or vendored read-only. Either way, **only** the eight
  inputs above are authored per client.

## Artifacts in this Bootstrap component
| Artifact | File |
|----------|------|
| Bootstrap Guide (this) | `project_context/BOOTSTRAP-GUIDE.md` |
| New Project Setup Checklist | `project_context/SETUP-CHECKLIST.md` |
| Project Context Template | `project_context/TEMPLATE-project-context.md` |
| Technology Stack Template | `project_context/TEMPLATE-technology-stack.md` |
| MCP Connection Checklist | `project_context/MCP-CONNECTION-CHECKLIST.md` |
| Knowledge Initialization Guide | `project_context/KNOWLEDGE-INITIALIZATION.md` |
| Required vs Optional project files | `project_context/REQUIRED-VS-OPTIONAL.md` |
| Project Validation Checklist | `project_context/VALIDATION-CHECKLIST.md` |
| Project Onboarding Prompt | `project_context/ONBOARDING-PROMPT.md` (runnable: `/qa-project-bootstrap`) |
| Copyable client skeleton | `clients/_TEMPLATE/` |
