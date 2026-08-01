# Adapter: Crashlytics

- **Capability:** `crash` (crash/ANR analysis, runtime stability, production crash investigation) — SoR for crash/stability
- **Vendor(s):** Crashlytics (swappable: Sentry, Play Vitals, App Store crash reports, local logcat/`.ips`)
- **Used by:** Crash Analysis (primary); Release Quality (stability signal); part of RCA

## Operations
| op | kind | governed | inputs → returns |
|----|------|----------|------------------|
| `crash.listIssues` | read | no | build/filter → crash/ANR issues ranked by impact |
| `crash.getIssue` | read | no | issue id → stack trace, class, device/OS breakdown, first/last-seen, build |
| `crash.getStability` | read | no | build → crash-free rate, affected users/sessions, trend |
| `crash.getTrace` | read | no | issue → full (symbolicated if symbols available) stack |
| `crash.captureLocal` | read | no | device → logcat crash buffer / iOS `.ips` (on-device repro) |

## Client config
app id / project · `auth_ref` · symbol/mapping availability · crash-free thresholds & release gates · supported device/OS matrix.

## Health check
`crash.getStability` for the current build (or a bounded `listIssues`) → confirms access + auth.

## Degradation (unavailable)
Analyze **provided device logs**; if the trace is **unsymbolicated**, report it raw with frame attribution
**Unknown**; if crash-free metrics are absent, omit the stability rate. **Never fabricate** frames,
crash-free numbers, affected-user counts, or a reproduction not achieved.

## Governance & redaction
Reads are ungated; filing a crash defect (Jira) is governed. Redact PII from traces/logs in reports/KB.

## Vendor swap
Sentry/Play Vitals implement the same ops → Crash Analysis + stability signal unchanged.
