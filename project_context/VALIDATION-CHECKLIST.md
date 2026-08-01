# Project Validation Checklist

Run before the first QA activity to confirm a `clients/<name>/` project is correctly configured and the
framework is properly inherited. A project **passes** when all Required checks are ✅ or every gap is an
explicitly recorded **Unknown**. This is a gate, not a formality — unvalidated context produces
low-confidence QA.

## A. Structure & inheritance
- [ ] `clients/<name>/` has `project_context/ config/ knowledge/` (test_cases/reports/defects optional).
- [ ] No framework files copied/edited into the client (skills/prompts/templates/standards/governance are
      inherited, not duplicated).
- [ ] Client `CLAUDE.md` inherits/includes the framework `CLAUDE.md` (governance not re-authored).
- [ ] Framework skills are discoverable (nested `.claude/skills/` or user-scope install).

## B. Project context (Required content — the eight inputs)
- [ ] **Project information** present.
- [ ] **Technology stack** present (`technology-stack.md`).
- [ ] **Jira** base URL + project key(s) recorded.
- [ ] **GitHub** repo(s) + default branch recorded (if code exists).
- [ ] **Figma** links recorded (if UI product).
- [ ] **API documentation** base URLs + contract location + auth model recorded (if API product).
- [ ] **Business rules** incl. **roles/permissions model** and **critical flows** recorded.
- [ ] **Environment information** (environments/tenants, URLs, device/browser targets, test-data,
      **authorized testing scope**) recorded.
- [ ] Every unfilled Required field is marked `UNKNOWN — <reason>` (not blank, not guessed).

## C. MCP connectivity
- [ ] Required MCPs for the client's platforms are **Connected** (`claude mcp list`).
- [ ] Endpoints + credential **references** in `clients/<name>/config/`; **no secrets committed**.
- [ ] `config/mcp-status.md` records live capabilities vs gaps + intended vendor per capability.
- [ ] Each gap is acknowledged as an Unknown (agents will not fabricate that system's data).

## D. Configuration
- [ ] `config/` contains **only overrides** (enabled skills/plugins, gates/thresholds, environment map,
      endpoints) — nothing that merely restates framework defaults.
- [ ] Any release gates/severity thresholds that differ from defaults are set explicitly.

## E. Knowledge
- [ ] `clients/<name>/knowledge/` seeded with at least architecture, known-issues, release-history
      (or explicitly noted greenfield/empty).
- [ ] Entries follow `knowledge/entry-schema.md`; dated/sourced/confidence-rated; **no secrets/PII**.

## F. Governance & security
- [ ] Human-approval gates understood (no outward/destructive action without approval; never approve releases).
- [ ] Authorized testing scope defined; no plan for out-of-scope/destructive probing.
- [ ] Secrets scan clean across the client folder (references only).

## G. Functional smoke of the wiring
- [ ] A single agent (e.g. `/qa-requirement-analysis` on a real ticket) runs and cites project context + KB.
- [ ] (Optional) `/qa-orchestrator` on a small target produces a run plan and pauses at the first gate.

## Verdict
- **PASS** — all Required checks ✅ or gaps recorded as Unknowns; secrets clean. Ready for QA.
- **CONDITIONAL** — non-critical gaps recorded; proceed with reduced, clearly-flagged confidence.
- **BLOCKED** — a Required input (context or required MCP) missing and not even recorded as Unknown; resolve
  before running QA.

Record the verdict + open Unknowns in `clients/<name>/reports/onboarding-validation.md`.
