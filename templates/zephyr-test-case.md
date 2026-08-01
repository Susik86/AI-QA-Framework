<!--
TEMPLATE: Test Case Suite (Zephyr-ready)
Produced by: qa-test-case-generation   |   Save to: clients/<name>/test_cases/<feature>/ (+ Zephyr on approval)
Realizes the Standard Output Contract at the SUITE level; §5 holds the individual cases (Zephyr field-mapped).
Labels: [OBS] [EV] [REC] [ASM] [UNK]. A case is valid only if a stranger can execute it to the same result.
-->
# Test Case Suite — <feature> (<JIRA-KEY>)

## 1. Summary
<1–3 lines: how many cases, class mix (positive/negative/edge/role/data/state), smoke count, coverage headline.>

## 2. Context & Inputs
- **Inputs:** strategy <link> · test conditions (requirement/design) <link> · change-driven needs <link>
- **Existing coverage checked (dedupe):** Zephyr <folder/ids> — extended, not duplicated
- **Knowledge retrieved:** case standard, failure-patterns (regression seeds) — <ids>

## 3. Evidence
- [EV] <condition/AC each case derives from> — <AC / DTC / TC-COND id>
- [EV] <failure-pattern seeding a regression case> — <KB id / defect key>

## 4. Analysis
- **Coverage rationale:** which AC/conditions/risks these cases cover; class mix per area.
- **Gaps:** any AC/condition with **no** case → listed in §9 and the coverage report.

## 5. Deliverables — Test Cases
<!-- Repeat this block per case. Fields map to Zephyr: Key, Name, Priority, Component/Labels, Status. -->
### <TC-FEATURE-01> — <title>
- **Objective:** <what this verifies (one behavior)>
- **Type:** positive / negative / edge / permission-role / data-driven / state-based
- **Priority:** P1 / P2 / P3   **Tags:** [ smoke | regression ]   **Automation:** now / blocked(<reason>) / manual-only
- **Role / preconditions:** <role; app/env state; data precondition (marker-stamped)>
- **Test data:** <data class / values / fixture ref>
- **Steps:**
  1. <deterministic action>
  2. <…>
- **Expected result:** <single, observable outcome — not "works">
- **Trace:** AC <…> / DTC <…> / R-# ↔ <JIRA-KEY>  ·  Zephyr: <key or "draft/pending-sync">

### <TC-FEATURE-02> — <title>
<…same fields…>

## 6. Deliverables — Suite-level
### 6.1 Traceability matrix
| Case | Type | Tags | Automation | AC / Condition | Zephyr key |
|------|------|------|-----------|----------------|-----------|
| TC-FEATURE-01 | positive | smoke,regression | now | AC-1 | <key/draft> |

### 6.2 Automation candidacy list (→ qa-automation-engineer)
| Case | Candidacy | Reason |
|------|-----------|--------|
| TC-FEATURE-01 | automate-now | high-risk, stable UI |
| TC-FEATURE-0x | blocked | <known bug / missing testID> |

## 7. Recommendation
- [REC] <smoke set to run every build; which to automate first; cases needing dev testIDs.>

## 8. Confidence Report
- **Confidence:** High / Medium / Low
- **Evidence used:** <strategy/conditions/AC present>
- **Missing evidence:** <no strategy; ambiguous AC>
- **Assumptions:** <[ASM] …>
- **Blockers:** <…>
- **Recommended next actions:** <author automation for smoke; confirm expected result for TC-x>

## 9. Traceability & Open questions
- **Traceability:** requirement/AC ↔ case ↔ (future) automation ↔ defect.
- **Uncovered AC / Unknowns:** [UNK] <AC with no case + why>.
