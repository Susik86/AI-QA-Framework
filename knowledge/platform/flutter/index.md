# knowledge/platform/flutter/

**Purpose:** Flutter/Dart UI-testing norms. `scope: framework`. **Retrieval tags:** flutter, dart, semantics,
keys, maestro, appium, selectors. **Status:** seeded.

## Seed norms
- **pat-semantics-identifiers** — Flutter `Semantics(identifier:)` / `Key`/`ValueKey` surface as
  platform test ids (Android resource-id / iOS accessibilityIdentifier); request stable ids from dev where
  missing rather than relying on text/coordinates.
- **pat-release-build-semantics-lazy** — on **release/AOT** builds the accessibility/semantics tree is built
  lazily/partially; native drivers (Appium UiAutomator2/XCUITest) can find elements **flakily**. Prefer
  Maestro (tolerant a11y polling) on release builds, or a **debug/profile** build with the
  `flutter-integration` driver (Dart VM) to locate by Key reliably.
- **pat-driver-choice** — release build → Maestro (stable) or dev-added stable `Semantics` ids; debug/profile
  build → Appium `flutter-integration` for gray-box by Flutter Key.
- **pat-async-rebuilds** — widgets rebuild asynchronously; always assert with timeout-based waits, never
  fixed sleeps; expect list virtualization (scroll to reveal off-screen items).
