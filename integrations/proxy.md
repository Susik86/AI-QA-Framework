# Adapter: Proxy

- **Capability:** `network` (traffic capture, API/contract validation, performance & security observations)
- **Vendor(s):** proxy/capture source (mitmproxy, Charles, HAR export, browser network); swappable
- **Used by:** Proxy Analysis (primary); part of RCA with Execution + Crash

## Operations
| op | kind | governed | inputs → returns |
|----|------|----------|------------------|
| `network.capture` | read | no | flow/session → captured requests/responses (HAR) |
| `network.getRequest` | read | no | id → method, url, status, headers, body, timing |
| `network.list` | read | no | filter → matching requests for a flow |
| `network.replay` | read* | no | request → response (read-only replay) |

\*Any replay/probe that issues a **live write call** or **security probing** is **governed** and permitted
**only within the authorized scope** in project context; **no destructive/DoS/out-of-scope actions** (CLAUDE.md §16).

## Client config
capture method + how enabled (proxy host/CA trust, or HAR path) · env base URLs · **authorized testing
scope** · optional contract/OpenAPI ref (for conformance).

## Health check
`network.capture` of a trivial known call (or read a provided HAR) → confirms capture pipeline works.

## Degradation (unavailable)
Analyze a **provided HAR/session**; if none, omit network claims as **Unknown** (never invent
requests/responses/status/timing). No contract → validate structurally, mark conformance **Unknown**.

## Governance & redaction
**Redaction is mandatory** — strip tokens/secrets/PII from captures before they enter reports/KB. Security
observations are observe-and-report only, in-scope only.

## Vendor swap
Any capture source producing HAR-equivalent data implements the same ops → Proxy Analysis unchanged.
