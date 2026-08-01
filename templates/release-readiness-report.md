<!--
TEMPLATE: Release Readiness Report
Produced by: qa-release-quality   |   Save to: clients/<name>/reports/release/<build-or-rc>-readiness.md
Realizes the Standard Output Contract. Labels: [OBS] [EV] [REC] [ASM] [UNK].
GOVERNANCE: RECOMMEND ONLY — never approve/sign off/ship. Missing evidence cannot certify readiness.
Severity (not count) and change-vs-coverage drive the verdict. Always publish the NOT-COVERED list.
-->
# Release Readiness — <build / RC id>   ·   Recommendation: **GO / CONDITIONAL / NO-GO**

## 1. Summary
<1–3 lines: the recommendation + the single most important reason. This is a recommendation for a human; it is not an approval.>

## 2. Context & Inputs
- **Build/RC:** <id> · **Scope/change:** <PRs / features in this build> · **Env:** <…>
- **Evidence sources:** execution report <link> · coverage <link> · defects (Jira) <query> · crash/stability <link> · perf/security <link> · change-impact <link>
- **Gate policy:** framework default ⊕ `clients/<name>/config` overrides · **Knowledge:** prior release decisions — <ids>

## 3. Evidence
- [OBS] **Smoke:** pass/fail · **Regression (scope):** pass/fail (<n/m>) · [OBS] **Crash-free:** <rate vs threshold>
- [OBS] **Open defects:** Blocker <n> · High <n> · Medium <n> · Low <n>
- [EV] **Perf/security observations:** <summary>

## 4. Analysis
### 4.1 Exit-criteria evaluation (from the test strategy)
| Exit criterion | Met? | Evidence |
|----------------|------|----------|
| All Blocker/High resolved | yes/no | <defect query> |
| Smoke green | yes/no | <run> |
| Impact-scoped regression green | yes/no | <run> |
| Coverage of AC ≥ target | yes/no | <coverage report> |
| Crash-free ≥ threshold | yes/no | <stability> |

### 4.2 Rubric application
<NO-GO if any Blocker open / smoke red / changed critical area untested / critical evidence missing. CONDITIONAL if High defects have an accepted, documented workaround + acknowledged residual risk. GO only if all above hold.>  **→ Verdict basis:** <…>

### 4.3 Change vs coverage
<Did the build's changed critical areas get tested? Any changed area with no coverage = NO-GO regardless of green elsewhere.>

## 5. Deliverables
### 5.1 Open Blocker/High defects (must list)
| Key | Severity | Area | Status / workaround |
|-----|----------|------|---------------------|
| <KEY> | Blocker | <area> | open / <workaround> |

### 5.2 NOT covered / deferred (never imply coverage by omission)
- <area/test-type not run + why + residual risk>

### 5.3 Release notes
- **Shipped (features/fixes):** <from change set + resolved defects>
- **Known issues:** <open, with workarounds> · **Deferred:** <…>

### 5.4 Human sign-off checklist (the release owner confirms)
- [ ] Reviewed open Blocker/High defects and residual risk
- [ ] Accepts the NOT-covered/deferred list
- [ ] Smoke + impact-regression results reviewed
- [ ] Crash-free / perf / security thresholds acceptable
- [ ] Rollback plan in place
- [ ] **Decision:** GO / HOLD (human)

## 6. Recommendation
- [REC] **<GO / CONDITIONAL / NO-GO>** — <reasoning>. Conditions (if CONDITIONAL): <…>.
  *This is a recommendation; the release decision and sign-off are the human release owner's.*

## 7. Confidence Report
- **Confidence in recommendation:** High / Medium / Low
- **Evidence used:** <which sources were present>
- **Missing evidence:** <e.g. no crash metrics → cannot certify stability> — **lowers confidence; cannot GO on absent data**
- **Assumptions:** <[ASM] …>
- **Blockers:** <missing execution results / undefined exit criteria>
- **Recommended next actions:** <obtain X evidence; resolve Blocker Y; re-assess>

## 8. Traceability
Build/RC ↔ change set (PRs) ↔ requirements/AC ↔ cases/coverage ↔ defects ↔ decision (→ knowledge/decision-history).

## 9. Open questions / Unknowns
- [UNK] <evidence gap that must be closed to firm up the verdict>.
