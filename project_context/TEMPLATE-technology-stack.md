# Technology Stack — <CLIENT/PROJECT NAME>

> Copy to `clients/<name>/project_context/technology-stack.md` and complete. This tells the agents *how* the
> product is built so they choose correct selectors, tools, and platform norms. **[R]** required · **[O]**
> optional. Mark unknowns `UNKNOWN — <reason>`.

## Platforms under test  [R]
- [ ] Web  · [ ] iOS · [ ] Android · [ ] API/Service · [ ] Desktop · [ ] Other: <...>

## Client frameworks & languages  [R]
- **Mobile:** <e.g. Flutter / React Native / native Kotlin / native Swift> — <version> — <build type: debug/
  release/AOT>  *(affects selector strategy & automation driver)*
- **Web:** <e.g. Angular / React / Vue / Next> — <version> — <SPA/SSR>
- **Languages:** <Dart, Kotlin, Swift, TypeScript, …>

## Backend / API  [R if applicable]
- **Stack:** <e.g. Node/Express, Java/Spring, .NET, Python/FastAPI>
- **API style:** <REST / GraphQL / gRPC / WebSocket>
- **Contract:** <OpenAPI/Swagger location; schema versioning>

## Test identifiers & instrumentation  [R for UI]
- **Stable identifiers available?** <testID / accessibility-id / data-testid / semantics keys> — where and
  how consistent. *(Determines locator strategy; note gaps to request from dev.)*
- **Deep links / URL scheme:** <...>  [O]
- **Feature flags / config system:** <...>  [O]

## Automation tooling  [R]
- **Mobile automation:** <Maestro / Appium> — <driver, constraints, e.g. debug build needed for Flutter VM>
- **Web automation:** <Playwright / Cypress / Selenium> — <version>
- **API testing:** <Postman/Newman / REST client / contract tools>
- **Existing suites?** <location, framework, CI wiring>  [O]

## Build, CI/CD & environments  [R]
- **Build system:** <Gradle / Xcode / npm / …>
- **CI/CD:** <GitHub Actions / GitLab CI / Bitrise / Jenkins> — <where test runs are triggered>
- **Artifact/app distribution:** <TestFlight / Firebase App Distribution / internal>  [O]

## Observability & runtime signals  [R if available]
- **Crash reporting:** <Crashlytics / Sentry / Play Vitals> — <access>
- **Network capture/proxy:** <mitmproxy / Charles / HAR / browser devtools> — <how enabled, CA trust>
- **Logs & analytics:** <log sink, analytics events, dashboards>  [O]
- **Performance metrics:** <APM, budgets>  [O]

## Devices / browsers matrix  [R for UI]
- **Devices:** <model, OS version, adb serial / UDID>
- **Browsers:** <name + version + viewport targets>
- **Device farm:** <BrowserStack/Sauce/local — if any>  [O]

## Platform norms & constraints  [O]
- <Known platform quirks the agents should apply — e.g. Flutter semantics lazily built on release builds;
  RTL/localization support; min OS; offline behavior; anything that shapes test design or automation.>

---
### Notes for the agents
Anything here that changes selector/automation/driver choice (e.g. "Flutter release build → native selector
flakiness; prefer Maestro or a debug build for the flutter-integration driver") should be called out so
Automation Engineer and Execution Analysis apply the right platform knowledge from `knowledge/platform/*`.
