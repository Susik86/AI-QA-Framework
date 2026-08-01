# MCP Routing Rules

Maps a **task intent** to the correct capability/MCP. Deterministic, so the same intent always routes the
same way. Mirrors `config/mcp-routing.yaml` (defaults) which clients may override in `clients/<name>/config/`.

## Intent → capability → MCP matrix
| Task intent | Capability | MCP (default vendor) | Access |
|-------------|-----------|----------------------|--------|
| Read a requirement / acceptance criteria / epic | `requirements` | **Jira** | read |
| Create/transition a defect; link traceability | `defects` | **Jira** | write (governed) |
| Read repo / diff / PR / review; change-impact | `code` | **GitHub** | read |
| Comment/check/merge/push | `code` | **GitHub** | write (governed) |
| UI/UX/design/state/a11y review of a design | `design` | **Figma** | read |
| Read/author test cases; coverage; traceability | `test-management` | **Zephyr** | read / write (governed) |
| Run/author mobile automation (smoke/regression) | `mobile-automation` | **Maestro** | read (author) / execute |
| Run/author web automation (regression) | `web-automation` | **Playwright** | read (author) / execute |
| Inspect traffic; validate API/contract; perf/security | `network` | **Proxy** | read |
| Crash/ANR/stability; production crash investigation | `crash` | **Crashlytics** | read |
| History, lessons, patterns, standards, invariants | `knowledge` | **Knowledge Base** | read / write (governed, human-approved) |

## System-of-record (SoR) precedence — on conflict
When two systems could answer, the **system of record wins**:
- Requirements & defects → **Jira** · Test cases & coverage → **Zephyr** · Code & change → **GitHub** ·
  Design → **Figma** · Crash/stability → **Crashlytics** · Traffic → **Proxy** · History/standards →
  **Knowledge Base**.
- Example: coverage numbers reconcile to **Zephyr**, not to a test run's local tally; requirement text
  reconciles to **Jira**, not to a PR description.

## Decision procedure (per task)
1. **Knowledge first.** Before external calls, query **Knowledge Base** ("what's the standard / have we seen
   this?"). Always.
2. **Route by intent** using the matrix (capability, not vendor).
3. **Classify access.** read → proceed; **write → propose + require human approval** (CLAUDE.md §8).
4. **Resolve conflicts** via SoR precedence; if still ambiguous, surface both and state the chosen basis.
5. **Fallback** if the primary MCP is unavailable (below).
6. **Record** which capability/MCP served the task (auditability).

## Fallback chains (when the primary is unavailable)
- `requirements`/`defects` (Jira down) → use provided text; mark tracker traceability **Unknown**; queue
  writes as **pending-tracker** (never invent keys).
- `code` (GitHub down) → analyze a provided raw diff; if none → **blocker**.
- `design` (Figma down) → review provided exports/screenshots; mark structural detail **Unknown**
  (an **AI-Vision** plugin can substitute image-based analysis).
- `test-management` (Zephyr down) → keep cases **local/draft, pending-sync**; never invent case ids.
- `mobile`/`web-automation` (tool down) → author flows unvalidated, mark **needs-validation**; never report
  a green run not observed.
- `network` (Proxy down) → analyze a provided HAR; else omit network claims as **Unknown**.
- `crash` (Crashlytics down) → analyze provided device logs; if unsymbolicated, attribution **Unknown**.
- `knowledge` (KB down) → proceed on inputs; note reduced grounding; lower confidence.

## Hard rules
- **Unavailable ⇒ Unknown, never fabricated.** A missing system's data is a recorded gap that lowers
  confidence and can block a GO — it is never invented.
- **Writes are always governed** — no create/transition/push/author/submit without human approval.
- **Capability-addressed** — agents route to a capability; the adapter (not the agent) knows the vendor, so
  a client swapping vendors changes only config + adapter.
- **Client overrides** — endpoints, enabled capabilities, and vendor selection come from
  `clients/<name>/config/`; routing logic here is generic and unchanged per client.
