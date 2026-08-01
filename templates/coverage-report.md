<!--
TEMPLATE: Coverage Report
Produced by: qa-test-case-generation / qa-execution-analysis / qa-git-impact-analysis (coverage views)
Save to: clients/<name>/reports/coverage/<feature-or-run>.md
Realizes the Standard Output Contract. Labels: [OBS] [EV] [REC] [ASM] [UNK].
"Coverage" is measured against acceptance criteria + risk, NEVER by case count alone.
-->
# Coverage Report — <feature / release / run>

## 1. Summary
<1–3 lines: coverage posture — e.g. "18/20 acceptance criteria covered; 2 gaps on error states; risk R-2 uncovered".>

## 2. Context & Inputs
- **Subject:** <feature / release / run id>
- **Inputs:** requirements/AC <link> · strategy + risk register <link> · case suite <link> · execution results <link>
- **Coverage model:** `test_cases/coverage-model.md`

## 3. Evidence
- [EV] <case ↔ AC linkage> — <case id ↔ AC>
- [OBS] <executed vs planned from the run> — <run id>

## 4. Analysis
### 4.1 Requirement coverage (against acceptance criteria)
| AC / Requirement | Case(s) | Covered? | Executed? | Result | Class |
|------------------|---------|----------|-----------|--------|-------|
| AC-1 (<JIRA-KEY>) | TC-… | Yes | Yes | Pass | [EV] |
| AC-2 | — | **NO (gap)** | — | — | [UNK] |

### 4.2 Risk coverage (against the risk register)
| Risk | Depth planned | Depth achieved | Adequate? |
|------|---------------|----------------|-----------|
| R-1 (High) | exhaustive | targeted | **NO — under-covered** |

### 4.3 Coverage by type / area (optional)
| Area | Functional | API | Security | A11y | Perf | Notes |
|------|:---------:|:---:|:--------:|:----:|:----:|-------|
| <area> | ✓ | ✓ | ✗ | n/a | n/a | security deferred |

## 5. Deliverables
- **Coverage gaps** (uncovered AC / under-covered risks): <list, each with impact>.
- **Executed vs planned:** <n/m cases; skipped: <ids + why>>.
- **Exit-criteria coverage status:** <which strategy exit criteria are met by current coverage>.

## 6. Recommendation
- [REC] <cases to add; risks to cover before release; explicit deferrals to accept with sign-off.>

## 7. Confidence Report
- **Confidence:** High / Medium / Low
- **Evidence used:** <AC list, suite, run data>
- **Missing evidence:** <no AC baseline / partial run>
- **Assumptions:** <[ASM] …>
- **Blockers:** <…>
- **Recommended next actions:** <close gap on AC-2; run risk R-1 depth>

## 8. Traceability
AC/JIRA-KEY ↔ case ↔ automation ↔ run ↔ defect. Risk R-# ↔ coverage depth.

## 9. Open questions / Unknowns
- [UNK] <ambiguous coverage / unmeasured area> — why it matters.
<!-- Never imply full coverage by omission: always state what is NOT covered. -->
