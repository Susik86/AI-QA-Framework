# integrations/ — MCP Integration Layer

## Purpose
The vendor-independent boundary between the framework and the outside world. Every external system is
reached through an **MCP adapter** exposing a stable internal capability, so swapping a vendor changes one
adapter — never the agents or the workflow. This is Layer 2.

## Responsibilities
- Define an **adapter contract** per system: the capability it provides, the internal interface, required
  config (endpoints/credentials refs from the client), health checks, and graceful-degradation behavior.
- Own the **routing rules**: map a task intent → the correct MCP (system-of-record wins on conflict), and
  define fallback + "MCP unavailable → record Unknown, never fabricate" behavior.
- Keep integration **declarative contracts** here; executable adapter code lives in `source_code/adapters/`.

## Expected files (Phase 6)
Adapter docs: `jira.md`, `github.md`, `figma.md`, `zephyr.md`, `maestro.md`, `playwright.md`, `proxy.md`,
`crashlytics.md`, `knowledge-base.md`. Plus `routing-rules.md` (the full task-intent → MCP matrix) and
`adapter-contract.md` (the interface every adapter implements).

## MCP capability map (summary; full matrix in `routing-rules.md`)
Jira → requirements/criteria/epics/defects/traceability · GitHub → repo/PRs/review/impact/regression ·
Figma → UI/UX/design-validation/missing-states/a11y · Zephyr → cases/traceability/coverage ·
Maestro → mobile automation (regression/smoke) · Playwright → web automation (regression) ·
Proxy → traffic/API-validation/performance/security · Crashlytics → crash/ANR/stability ·
Knowledge Base → history/lessons/architecture/risks/patterns (queried by all).

## Extension points
- New system → add an adapter doc satisfying `adapter-contract.md` + code in `source_code/adapters/` + a
  routing entry. Agents consume the capability, not the vendor.
- Multiple vendors for one capability (e.g. Zephyr vs TestRail) → two adapters, same internal capability;
  the client config selects which.

## Conventions
Credentials are referenced, never stored. Adapters are the **only** place vendor specifics appear — no
vendor names leak into agents, prompts, or the workflow.
