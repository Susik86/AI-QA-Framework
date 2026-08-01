# Adapter: Playwright

- **Capability:** `web-automation` (author + execute web flows: regression) and web capture for cross-client
- **Vendor(s):** Playwright (swappable: Cypress, Selenium; same capability)
- **Used by:** Automation Engineer (author + validate), Execution Analysis (results), Proxy/Design (drive UI for capture/comparison); CI executes with no AI

## Operations
| op | kind | governed | inputs → returns |
|----|------|----------|------------------|
| `web-automation.snapshot` | read | no | page → accessibility snapshot/refs (authoring, stable locators) |
| `web-automation.validateFlow` | read* | no | spec + browser → observed run result + evidence |
| `web-automation.runSuite` | execute | no** | tag/feature → results (CI-invoked, **no AI in loop**) |
| `web-automation.capture` | read | no | page → screenshot/DOM/console/network evidence |
| `web-automation.driveForCapture` | read* | no | flow → navigate to generate traffic/state (for Proxy/Design) |

\*executes navigation/flows; any **live write-flow** (submit/publish) is **governed** (human-approved).
\*\*suite runs are deterministic CI/CLI steps — no AI in the execution loop.

## Client config
`base_url`(s) per env · browser/viewport targets · credentials **ref** · spec/suite location.

## Health check
`snapshot` of the base URL (or a health route) confirms reachability + auth/session.

## Degradation (unavailable)
No browser/tool → author specs **unvalidated**, marked **needs-validation**; never report an unobserved
green run. SPA pitfalls (hydration hangs, session expiry) handled per `knowledge/platform/web`.

## Governance & redaction
Read/navigation is ungated; live write-flows are governed. Redact secrets from captured DOM/network/console
in evidence.

## Vendor swap
Cypress/Selenium implement the same ops → web automation + cross-client capture unchanged.
