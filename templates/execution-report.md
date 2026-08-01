<!--
TEMPLATE: Execution Report
Produced by: qa-execution-analysis   |   Save to: clients/<name>/reports/execution/<run-or-build>.md
Realizes the Standard Output Contract. Labels: [OBS] [EV] [REC] [ASM] [UNK].
Rules: classify before blaming · flaky is a CROSS-RUN verdict · GREEN ≠ done (report coverage delta).
-->
# Execution Report — <run id / build>

## 1. Summary
<1–3 lines: pass rate + headline (e.g. "42/45 pass; 2 product-bugs (1 Blocker), 1 flaky; auth path covered, perf skipped").>

## 2. Context & Inputs
- **Run:** <id> · **Build/RC:** <id> · **Env:** <…> · **Suite/tags:** <smoke/regression/feature>
- **Executor:** <CI / local / manual> · **Tool(s):** Maestro / Playwright / API
- **Inputs:** plan + exit criteria <link> · case suite <link> · change scope <link>
- **Knowledge retrieved:** known flaky areas, failure-patterns, prior triage — <ids>

## 3. Evidence
- [OBS] **Totals:** pass <n> / fail <n> / skip <n> · duration <…>
- [OBS] <per-failure artifact> — <screenshot/trace/log path>

## 4. Analysis — Failure triage
| Failure | Case | Class (product-bug / test-defect / env-data / flaky) | In changed area? | Evidence | Confidence | Route |
|---------|------|------------------------------------------------------|------------------|----------|-----------|-------|
| <name> | TC-… | product-bug | yes | <trace> | High | → RCA/Bug |
| <name> | TC-… | flaky | no | passes on retry (runs #a,#b) | Medium | → Automation (quarantine) |

### 4.1 Flaky detection (cross-run)
<Failures alternating/passing-on-retry across runs; quarantine recommendation. Single run → needs-verification.>

## 5. Deliverables
### 5.1 Flaky list
| Case | Pattern | Runs observed | Action |
|------|---------|---------------|--------|
| TC-… | intermittent on <step> | #a pass / #b fail | quarantine + flag |

### 5.2 Coverage delta (vs plan)
- **Executed vs planned:** <n/m>; **skipped:** <ids + why> · **New gaps:** <…>
- **Exit criteria status:** <met / not-met per criterion> — GREEN-but-skipped: <flag if risky path not run>

### 5.3 Evidence bundles (for product-bugs → qa-bug-reporting)
| Failure | Bundle path | Contents |
|---------|-------------|----------|
| <name> | `…/evidence/<id>/` | steps, build, env, screenshot/trace/logs, expected vs actual |

## 6. Recommendation
- [REC] <route product-bugs to RCA/Bug; repair test-defects; quarantine flaky; re-run for verification; close coverage gap.>

## 7. Confidence Report
- **Confidence:** High / Medium / Low
- **Evidence used:** <artifacts, run history>
- **Missing evidence:** <no history for flaky verdict; sparse artifacts>
- **Assumptions:** <[ASM] …>
- **Blockers:** <needs API/crash evidence → route to Proxy/Crash>
- **Recommended next actions:** <…>

## 8. Traceability
Case ↔ run ↔ build/change ↔ (later) defect. Coverage ↔ AC/risk.

## 9. Open questions / Unknowns
- [UNK] <failure needing deeper RCA; flaky-suspected-no-history> — next step to resolve.
