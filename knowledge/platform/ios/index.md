# knowledge/platform/ios/

**Purpose:** iOS QA norms. `scope: framework`. **Retrieval tags:** ios, xcuitest, accessibility-identifier,
webdriveragent, permissions, lifecycle. **Status:** seeded.

## Seed norms
- **pat-accessibility-identifiers** — target elements by `accessibilityIdentifier`; request stable ids from
  dev where missing.
- **pat-physical-device-automation** — local UI automation of a **physical** iPhone typically needs a signed
  **WebDriverAgent** (XCUITest); some open-source tooling is Simulator-only. Confirm the client's automation
  substrate; record the constraint if physical automation is blocked.
- **pat-permissions-and-att** — system permission alerts (location/camera/notifications/ATT) interrupt flows;
  test allow/deny paths.
- **pat-lifecycle** — verify background/resume, memory-warning termination + state restoration, rotation, and
  safe-area/dynamic-type layout.
- **pat-crash-reports** — collect `.ips` crash logs / Crashlytics; symbolication needed for meaningful frames.
