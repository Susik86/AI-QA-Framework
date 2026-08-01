# MCP Status — Notely (example-project)

Snapshot of capability connectivity (from `project_context/MCP-CONNECTION-CHECKLIST.md`). Gaps are recorded
as **Unknowns** — agents degrade gracefully and never fabricate a down system's data.

| Capability | MCP | Status | Notes |
|------------|-----|--------|-------|
| requirements / defects | Jira | ✅ Connected | projects NOTE, NQA |
| code / change | GitHub | ✅ Connected | 3 repos |
| design | Figma | ✅ Connected | web, mobile, Ink DS |
| test-management | Zephyr | ⚠️ Not connected | **gap** — cases kept local/draft, pending-sync |
| mobile-automation | Maestro | ✅ Connected | Pixel 6 + Galaxy A22 online |
| web-automation | Playwright | ✅ Connected | dev + staging base URLs |
| network | Proxy (mitmproxy) | ✅ Connected | dev/staging; CA trusted on test devices |
| crash | Crashlytics | ✅ Connected | notely-mobile |
| knowledge | Knowledge Base | ✅ Connected | framework + client scope |

## Gaps → impact
- **Zephyr not connected:** Test Case Generation writes local drafts (`test_cases/`), traceability marked
  *pending-sync*; coverage computed against acceptance criteria + local suite. Resolve to enable central
  traceability/coverage as system of record.

## Notes
- No secrets stored here — see `config.yaml` `auth_ref` references.
- prod excluded from write-flow/perf/security testing per authorized scope.
