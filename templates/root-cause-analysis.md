<!--
TEMPLATE: Root Cause Analysis (shared by qa-proxy-analysis [network], qa-crash-analysis [crash], and RCA synthesis)
Save to: clients/<name>/reports/{network|crash|rca}/<id>.md
Realizes the Standard Output Contract. Labels: [OBS] [EV] [REC] [ASM] [UNK].
Use the variant section(s) that apply; delete the rest. Redact secrets/PII from all evidence.
-->
# Root Cause Analysis — <finding / crash / failure>

## 1. Summary
<1–3 lines: what failed + the localization verdict (frontend / backend / data / config / native-crash) + confidence.>

## 2. Context & Inputs
- **Subject:** <flow / endpoint / crash issue> · **Build/RC:** <id> · **Env:** <…> · **Device/OS:** <…>
- **Authorized scope confirmed:** <yes — for any security-relevant network analysis>
- **Inputs:** execution failure <link> · capture/logs <path> · change scope <link>
- **Knowledge retrieved:** failure-patterns, prior API/crash defects, invariants — <ids>

## 3. Evidence  (redacted)
- [OBS] **UI observation:** <what the user/screen showed>
- [OBS] **Network (proxy variant):** request `<METHOD path>` → status `<code>`; body `<shape/excerpt>`; headers `<auth/content-type>`; latency `<ms>` — <HAR excerpt path>
- [OBS] **Crash (crash variant):** class <crash/ANR/handled>; top frames:
  ```
  <trimmed, symbolicated stack — relevant frames only>
  ```
  crash-free `<rate>`, affected `<users/sessions>`, first-seen build `<id>` — <source>

## 4. Analysis
### 4.1 Network validation (proxy variant)
| Check | Result | Note |
|-------|--------|------|
| Status semantics (2xx/4xx/5xx correct) | pass/fail | <e.g. 200 with empty body> |
| Payload / contract conformance | pass/fail | <missing/extra/typed fields> |
| Headers / auth | pass/fail | <…> |
| Performance vs budget | pass/fail | <latency/size/retries> |
| Security (authorized scope only) | observation | <transport/authz/exposure> |

### 4.2 Crash localization (crash variant)
<Responsible frame/module; last user action; preceding network/log event; reproduction + frequency (or "not reproduced").>

### 4.3 Localization verdict
<UI wrong + response correct → **frontend**. UI correct + response wrong/500 → **backend**. Count/data mismatch → **caching/aggregation → needs-verification**. Crash → module/frame + suspected change.>  **Verdict:** <layer> — **Confidence:** <…>

### 4.4 Correlation to change
<First-seen build / spike vs the code change (GitHub); do not blame the current build for a long-standing issue without evidence.>

## 5. Deliverables
- **Root cause (or best-supported hypothesis):** <…> — Class: [EV]/[ASM]
- **Reproduction:** <minimal steps + frequency> or "not reproduced (needs-verification)"
- **For qa-bug-reporting:** localization verdict + redacted evidence bundle + severity input.
- **Stability signal (crash):** crash-free <rate> vs threshold; release-blocker? <yes/no>.

## 6. Recommendation
- [REC] <where the fix likely belongs (which team/layer); regression test to add; monitoring to watch.>

## 7. Confidence Report
- **Confidence:** High / Medium / Low
- **Evidence used:** <capture/trace/metrics/contract>
- **Missing evidence:** <no symbols; no contract; no history; not reproduced>
- **Assumptions:** <[ASM] …>
- **Blockers:** <symbols unavailable; scope limits>
- **Recommended next actions:** <symbolicate; capture body; controlled re-run>

## 8. Traceability
Endpoint/crash-id ↔ UI observation ↔ build/change ↔ (later) defect ↔ regression case.

## 9. Open questions / Unknowns
- [UNK] <unresolved cause / uncorroborated mismatch / unsymbolicated frame> — how to confirm.
