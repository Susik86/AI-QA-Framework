# knowledge/automation-standards/

**Purpose:** reusable automation engineering standards (mirrors `automation/`), retrievable by the Automation
and Execution agents. Generic, `scope: framework`. **Retrieval tags:** automation, selectors, flaky,
maestro, playwright, api, ci. **Status:** seeded.

## Seed standards
- **std-author-once-run-free** — AI authors/repairs automation once; CI executes it forever with **no AI in the loop**. Never "run" a committed suite through the model to inspect the app.
- **std-selector-priority** — locate by testID/accessibility-id/ref > visible text > coordinates (last resort, per-device). Stable selectors are what let suites survive UI/build changes.
- **std-assertions-not-sleeps** — assert the observable end-state with timeout-based waits; never fixed `sleep`s.
- **std-authored-not-passing** — "authored" ≠ "passing"; a flow is green only after an **observed** on-device/browser validation run.
- **std-flaky-honesty** — a flaky suite is worse than none; quarantine + flag flakes; never edit a test to force green over a real defect.
- **std-externalize-config** — creds/config/data injected via env/fixtures; never hardcoded; created data marker-stamped.
- **std-tags-smoke-regression** — smoke = fast critical path (every build); regression = full (pre-release/nightly); organized by feature folder.
