<!--
TEMPLATE: Automation Recommendation (+ authored-flow manifest)
Produced by: qa-automation-engineer   |   Save to: clients/<name>/reports/automation/<feature>-recommendation.md
Realizes the Standard Output Contract. Labels: [OBS] [EV] [REC] [ASM] [UNK].
Rule: AUTHORED ≠ PASSING. A flow is "validated" only after an OBSERVED on-device/browser run.
-->
# Automation Recommendation — <feature>

## 1. Summary
<1–3 lines: how many cases recommended for automation vs manual, tools chosen, what was authored/validated.>

## 2. Context & Inputs
- **Inputs:** case suite + candidacy <link> · strategy priority <link> · change (repair targets) <link>
- **Selectors/testIDs available:** <yes/partial/none — list missing>
- **Targets:** app id/bundle & platform · base URLs · device/browser · env/creds refs
- **Knowledge retrieved:** automation standards, platform selector norms, flaky history — <ids>

## 3. Evidence
- [OBS] <validation run result> — <device/browser, run log/screenshot path>
- [EV] <flaky history / selector norm applied> — <KB id>

## 4. Analysis — Automate vs Manual (ROI = risk × frequency ÷ cost)
| Case | Decision | Tool | Rationale |
|------|----------|------|-----------|
| TC-… | automate-now | Maestro/Playwright/API | high-risk, stable UI |
| TC-… | defer-blocked | — | <blocker: bug / missing testID> |
| TC-… | keep-manual | — | exploratory / volatile / one-off |

## 5. Deliverables
### 5.1 Authored flows
| Flow file | Source case | Tool | Tags | Selectors | Validated? |
|-----------|-------------|------|------|-----------|-----------|
| `automation/<tool>/<feature>/<case>.<ext>` | TC-… | Maestro/PW/API | smoke,regression | testID/ref | **Yes (run <id>)** / needs-validation |
- **Shared setup used:** <_shared/login, fixtures> · **Data:** marker-stamped, externalized creds/config
- **Assertions:** end-state asserted with timeout (no sleeps) · **Idempotent & independent:** yes

### 5.2 Runner / CI wiring
- **Run smoke:** `<command>` · **Run regression:** `<command>` · **By feature:** `<command>`
- Invokes `source_code/runners/*`; **no AI in the execution loop**.

### 5.3 Requested testIDs (for dev)
| Element | Screen | Proposed id |
|---------|--------|-------------|
| <element> | <screen> | <TESTID> |

## 6. Recommendation
- [REC] <what to automate first; add these testIDs; keep X manual; CI schedule (smoke every build, regression nightly).>

## 7. Confidence Report
- **Confidence:** High (authored + validated) / Medium (authored, unvalidated) / Low (selectors inferred/missing)
- **Evidence used:** <validation runs, known selectors>
- **Missing evidence:** <no device/browser to validate; missing testIDs>
- **Assumptions:** <[ASM] selector guesses — flag>
- **Blockers:** <no target env; missing selectors>
- **Recommended next actions:** <validate on device; request testIDs; wire CI>

## 8. Traceability
Case ↔ flow file ↔ requirement/AC ↔ run ↔ (later) defect.

## 9. Open questions / Unknowns
- [UNK] <selector/flow uncertainty; broken-test that may be a product bug → routed to qa-execution-analysis/qa-bug-reporting>.
