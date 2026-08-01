# Client Onboarding

How to stand up a new client QA project — a pure **configuration** act that **never modifies the framework**.
The detailed artifacts live in the **Project Bootstrap** component (`project_context/`); this is the
walkthrough that ties them together. Runnable end-to-end via **`/qa-project-bootstrap`**.

## The boundary (memorize this)
- **Framework** = `CLAUDE.md`, `.claude/skills/*`, `prompts/*`, `templates/*`, `testing_strategy/*`,
  `automation/*`, `integrations/*`, `knowledge/*` **standards**, `config/*` **defaults**, `source_code/*` —
  **identical for every client, never edited per client**.
- **Project** = `clients/<name>/` — **context + config only**, deep-merged over framework defaults
  (client wins). A client folder is removable without touching the framework.
- If a client seems to need a framework change → **generalize the framework** via an extension point
  (`EXTENDING.md`), never fork it.

## The only eight inputs a client provides
Project information · Technology stack · Jira · GitHub · Figma · API documentation · Business rules ·
Environment information. Everything else is inherited.

## Walkthrough
1. **Scaffold** — `cp -r clients/_TEMPLATE clients/<name>` (subfolders: project_context, config, knowledge,
   test_cases, reports, defects). See `clients/_TEMPLATE/README.md`.
2. **Project context** — copy `project_context/TEMPLATE-project-context.md` →
   `clients/<name>/project_context/project-context.md`; fill required fields (roles/permissions model +
   critical flows + environments + authorized scope). Unprovided → `UNKNOWN — <reason>`, never guessed.
3. **Technology stack** — copy `project_context/TEMPLATE-technology-stack.md` → fill (platforms, frameworks,
   test-ids, devices, automation tooling, observability). Note anything that changes selector/driver choice.
4. **Connect MCPs** — follow `project_context/MCP-CONNECTION-CHECKLIST.md`; put endpoints + credential
   **references** in `clients/<name>/config/`; record status in `config/mcp-status.md`. Never commit secrets.
5. **Config overrides** — set only what differs from framework defaults (enabled skills/plugins, gates/
   thresholds, environment map, named pipelines).
6. **Initialize knowledge** — follow `project_context/KNOWLEDGE-INITIALIZATION.md`; seed
   `clients/<name>/knowledge/` (architecture, known-issues, release-history). Framework standards are
   inherited, not copied.
7. **Validate** — run `project_context/VALIDATION-CHECKLIST.md` → PASS / CONDITIONAL / BLOCKED; record to
   `clients/<name>/reports/onboarding-validation.md`.
8. **Onboard the AI** — run `project_context/ONBOARDING-PROMPT.md` or `/qa-project-bootstrap`: the AI loads
   context, verifies wiring, validates, and returns a **readiness report** with any Unknowns — **without
   starting QA**.
9. **First run** — invoke a single agent (e.g. `/qa-requirement-analysis` on a real ticket), then
   `/qa-orchestrator` on a small target to confirm the full pipeline + gates.

## Required vs optional vs inherited
See `project_context/REQUIRED-VS-OPTIONAL.md` for the exact breakdown. Required content = the eight inputs.
Optional = accruing knowledge, generated cases/reports/defects. Inherited = everything in the framework core.

## Two hosting models
- **Nested** (monorepo of engagements): `clients/<name>/` inside AI-QA-Framework; skills resolve from the
  framework's `.claude/skills/`.
- **Standalone repo**: separate project whose `CLAUDE.md` includes the framework's; framework skills
  installed at user scope or vendored read-only. Either way, only the eight inputs are authored per client.

## Done when
All required inputs present (or explicit Unknowns), validation passes, MCPs connected (or gaps recorded), and
the readiness report is produced — with the framework unmodified.
