<!--
TEMPLATE: Regression Strategy / Change-Impact & Regression Scope
Produced by: qa-git-impact-analysis   |   Save to: clients/<name>/reports/change-impact/<pr-or-sha>.md
Realizes the Standard Output Contract. Labels: [OBS] [EV] [REC] [ASM] [UNK].
-->
# Change-Impact & Regression Scope — <PR #/branch/SHA range>

## 1. Summary
<1–3 lines: what changed (behaviorally), the blast radius, and the recommended regression scope.>

## 2. Context & Inputs
- **Change reference:** <PR link / branch / SHA range>
- **Stated intent:** <PR description / linked JIRA-KEY>
- **Inputs:** module map / architecture (KB) · existing coverage (Zephyr) · requirement (optional)
- **Knowledge retrieved:** module-library, module-invariants, failure-patterns, regression-lessons — <ids>

## 3. Evidence
- [OBS] **Changed files:** <path — +add/-del summary>; <path — …>
- [EV] <touched area has prior regression / invariant> — <KB id / defect key>

## 4. Analysis
### 4.1 Functional change (behavior, not lines)
<What user-observable behavior changed.>

### 4.2 Affected features / modules
| Changed file/area | Feature/Module | Direct/Indirect | Class |
|-------------------|----------------|-----------------|-------|
| <path> | <feature> | direct | [OBS] |

### 4.3 Blast radius
<Shared components, auth, data models, config, permissions, API contracts touched; centrality weighting; history in these areas. Note deliberate widening for auth/data-migration/permissions.>

### 4.4 Coverage mapping
| Affected area | Existing cases/automation (Zephyr) | Gap? |
|---------------|------------------------------------|------|
| <area> | <case ids / flow> | none / NEW CASE NEEDED |

## 5. Deliverables
### 5.1 Regression scope (recommended run)
- **Smoke:** always.
- **Regression (targeted):** <feature-folders/tags to run> — justified by R-# / blast radius.
- **Full regression?** <yes/no + why>
### 5.2 New cases needed (→ qa-test-case-generation)
| Area | Why (uncovered change) | Priority |
|------|------------------------|----------|
| <area> | <no existing coverage> | <P?> |

## 6. Recommendation
- [REC] <exact tags/folders to run + new cases to add; do not under-scope high-risk changes.>

## 7. Confidence Report
- **Confidence:** High / Medium / Low
- **Evidence used:** <diff/PR access, module map, coverage data>
- **Missing evidence:** <no module map → path-based inference>
- **Assumptions:** <[ASM] file→feature mapping inferred>
- **Blockers:** <no diff/PR access → blocker>
- **Recommended next actions:** <run scope X; confirm mapping for file Y>

## 8. Traceability
PR/SHA ↔ JIRA-KEY ↔ affected areas ↔ cases/automation ↔ (later) defects.

## 9. Open questions / Unknowns
- [UNK] <unmapped changed file / unclear intent> — needs confirmation.
