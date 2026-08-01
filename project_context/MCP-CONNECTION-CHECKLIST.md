# MCP Connection Checklist

Connect the client's external systems to the framework via MCP. The framework reaches every system by
**capability** through the adapter layer (`integrations/`); connecting a client means pointing those
adapters at the client's endpoints with credential **references** — never editing framework code.

> Install scope: use **user scope** (`claude mcp add --scope user …`) to reuse an MCP across projects, or
> **project scope** (checked-in `.mcp.json`) to bind it to this client repo. Endpoints/credential refs live
> in `clients/<name>/config/`. **Never commit secrets** — reference a secrets manager / env var.

## Per-MCP checklist
For each system: connect → authenticate → verify with `claude mcp list` → record the capability status.

| MCP | Capability (framework) | Needed when | Connected | Auth OK | Notes / endpoint ref |
|-----|------------------------|-------------|-----------|---------|----------------------|
| **Jira** | requirements, criteria, epics, defects, traceability | always (SoR) | ☐ | ☐ | project key(s) in config |
| **GitHub** | repo, PRs, code review, change-impact | code exists | ☐ | ☐ | repo(s) in config |
| **Figma** | UI/UX review, states, a11y | UI product | ☐ | ☐ | file links in context |
| **Zephyr** (or test-mgmt) | test cases, traceability, coverage | using a test-mgmt tool | ☐ | ☐ | else cases stay local |
| **Maestro** | mobile automation (smoke/regression) | mobile product | ☐ | ☐ | device serial in config |
| **Playwright** | web automation | web product | ☐ | ☐ | base URLs in config |
| **Proxy** | traffic/API/perf/security observations | API/network testing | ☐ | ☐ | capture method, CA trust |
| **Crashlytics** (or crash tool) | crash/ANR/stability | mobile / runtime stability | ☐ | ☐ | app id / access in config |
| **Knowledge Base** | history, lessons, patterns, standards | always | ☐ | ☐ | framework + client knowledge |

## Verification
```bash
claude mcp list          # required MCPs show "Connected"; auth-needed ones authenticated
claude mcp get <name>    # confirm endpoint + scope
```

## Rules
- **Minimum viable set:** connect the MCPs the client's platforms require; the rest are optional. A product
  with no mobile app needs no Maestro/Crashlytics.
- **Graceful degradation:** if a required MCP can't be connected yet, record it — the agents will treat that
  system's data as an **Unknown** and lower confidence; they will **never fabricate** it.
- **Vendor swaps:** a different tool for the same capability (e.g. TestRail for Zephyr, Sentry for
  Crashlytics, Linear for Jira) connects to the same capability via its adapter — no agent/skill changes.
- **Least privilege + secrets:** grant the minimum access; store only references; redact tokens from all
  outputs (CLAUDE.md §16).

## Record the result
Save a short connection status note in `clients/<name>/config/mcp-status.md`: which capabilities are live,
which are gaps, and the intended vendor per capability. This feeds the Validation Checklist.
