# knowledge/platform/web/

**Purpose:** web/SPA QA norms. `scope: framework`. **Retrieval tags:** web, spa, playwright, roles, refs,
hydration, session, network. **Status:** seeded.

## Seed norms
- **pat-stable-locators** — prefer role/accessible-name and `data-testid`/refs over CSS/XPath tied to
  structure; re-snapshot after navigation (refs go stale in SPAs).
- **pat-hydration-and-loading** — SPA routes can hang on a loading overlay; wait for a **specific element/
  text**, not fixed sleeps; re-navigate/refresh to recover rather than failing.
- **pat-session-expiry** — web sessions time out (often overnight); expect redirects to login and re-auth.
- **pat-network-and-console** — use browser network + console (Chrome DevTools/Playwright) to localize
  UI-vs-backend and to catch console errors as signals.
- **pat-responsive-web** — verify across breakpoints/viewports and keyboard-only navigation.
