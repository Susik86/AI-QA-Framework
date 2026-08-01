# knowledge/platform/android/

**Purpose:** Android QA norms. `scope: framework`. **Retrieval tags:** android, adb, logcat, permissions,
lifecycle, back-stack, widgets. **Status:** seeded.

## Seed norms
- **pat-adb-evidence** — capture evidence/logs via `adb` (screencap, `uiautomator dump`, `logcat`); clear the
  crash buffer before reproducing to get a clean trace.
- **pat-runtime-permissions** — runtime permissions (camera/location/notifications) must be tested granted,
  denied, and "don't ask again"; first-run prompts affect flows.
- **pat-lifecycle-and-backstack** — verify background/resume, process death + restore, rotation, and Back/Up
  navigation; state must survive.
- **pat-notifications-channels** — push/local notifications use named channels; verify delivery, tap
  deep-link, and post-logout data exposure.
- **pat-device-fragmentation** — test across OS versions and OEM skins; hardcoded coordinates are per-device
  — derive from a fresh hierarchy dump, prefer selectors.
