# Technology Stack — Notely (example-project)

> FICTIONAL example.

## Platforms under test  [R]
- [x] Web · [x] iOS · [x] Android · [x] API/Service · [ ] Desktop

## Client frameworks & languages  [R]
- **Mobile:** Flutter 3.x (Dart) — single codebase iOS+Android — **build type: release/AOT** for QA builds
  *(affects selectors & driver — see platform note)*.
- **Web:** React 18 + TypeScript — SPA (Vite).
- **Languages:** Dart, TypeScript, Node (backend).

## Backend / API  [R]
- **Stack:** Node.js + Express (TypeScript).
- **API style:** REST (JSON). **Contract:** OpenAPI `/openapi.yaml` in notely/api; semver-versioned.

## Test identifiers & instrumentation  [R]
- **Stable identifiers:** Web uses `data-testid` (consistent). Mobile uses Flutter `Semantics(identifier:)`
  on primary controls — **inconsistent coverage**; missing ids tracked as a dev request. Deep links:
  `notely://note/<id>`. Feature flags: LaunchDarkly-style config service.

## Automation tooling  [R]
- **Mobile automation:** **Maestro** (primary — reliable on the Flutter release build). Appium
  `flutter-integration` reserved for gray-box IF a debug build is provided (not currently).
- **Web automation:** **Playwright** (TypeScript).
- **API testing:** Postman/Newman + contract checks against OpenAPI.
- **Existing suites:** web smoke in notely/app-web `e2e/`; mobile login smoke in Maestro (partial).

## Build, CI/CD & environments  [R]
- **Build:** Flutter (Gradle/Xcode) · Vite (web) · npm (api). **CI/CD:** GitHub Actions — QA suites run on PR
  (smoke) and nightly (regression). **Distribution:** Firebase App Distribution (Android), TestFlight (iOS).

## Observability & runtime signals  [R]
- **Crash reporting:** Crashlytics (mobile). **Network capture:** mitmproxy (dev/staging; CA trust on test
  devices) + Playwright/DevTools network for web. **Logs/analytics:** structured logs → log sink; product
  analytics events. **Performance:** basic APM; **budgets not yet formalized** (Unknown).

## Devices / browsers matrix  [R]
- **Devices:** Pixel 6 (Android 14), Galaxy A22 (Android 13), iPhone SE (iOS 16), iPhone 14 (iOS 17) —
  serials/UDIDs referenced in `config/`. **Browsers:** Chrome, Firefox, Safari (latest-2). Viewports 360/768/1280.

## Platform norms & constraints  [O]
- **Flutter release/AOT → semantics tree built lazily; native Appium `find` is flaky.** Prefer Maestro
  (tolerant a11y polling); for reliable gray-box, request a debug/profile build to use the Appium
  `flutter-integration` driver by Flutter Key. (See `knowledge/platform/flutter`.)
- App defaults to device locale; supports en/es/de + RTL (ar) → localization testing applies.

### Notes for the agents
Selector/driver choice: **web → Playwright `data-testid`/roles; mobile → Maestro selectors** (testID/text),
coordinates only as last resort per-device. Automation Engineer + Execution Analysis apply
`knowledge/platform/{flutter,web,api}` norms.
