# knowledge/platform/

**Purpose:** reusable, platform-specific QA norms the agents apply when reasoning about a given technology.
`scope: framework`, generic across clients on that platform. **Retrieval tags:** platform, <flutter|android|
ios|web|api>, selectors, gestures, lifecycle.

## Subcategories
- **`flutter/`** — Flutter/Dart UI testing norms (semantics, keys, driver choice).
- **`android/`** — Android norms (adb, logcat, permissions, lifecycle, back-stack).
- **`ios/`** — iOS norms (accessibility identifiers, WebDriverAgent, device constraints).
- **`web/`** — web/SPA norms (roles/refs, hydration/loading, session).
- **`api/`** — API norms (status semantics, contracts, idempotency, pagination).

Platform quirks that are **client-specific** (e.g. a particular app's build variant) live in the client
folder; only generally-true platform facts belong here.
