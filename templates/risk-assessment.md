<!--
TEMPLATE: Risk Assessment (Risk Register)
Produced by: qa-test-strategy (seeded by qa-requirement-analysis / qa-git-impact-analysis)
Save to: clients/<name>/reports/strategy/<feature-or-release>-risk.md
Realizes the Standard Output Contract. Labels: [OBS] [EV] [REC] [ASM] [UNK].
Impact & Likelihood scales: 1 Low · 2 Medium · 3 High (× → Risk score 1–9). Impact language ← config/severity-taxonomy.yaml.
-->
# Risk Assessment — <feature / release / change>

## 1. Summary
<1–3 lines: the top risks and the overall risk posture (e.g. "2 High risks concentrated in auth + data migration").>

## 2. Context & Inputs
- **Scope assessed:** <feature / epic / release / PR>
- **Inputs:** requirement review <link> · change-impact <link> · design review <link>
- **Knowledge retrieved:** <failure-patterns, regression-lessons, prior incidents> — <ids>

## 3. Evidence
- [EV] <historical failure/regression in this area> — <KB id / defect key>
- [OBS] <change blast radius touching a shared/critical module> — <PR / module>

## 4. Analysis — Risk Register
| ID | Risk (what could fail) | Area/Module | Impact (1–3) | Likelihood (1–3) | Score | Basis (evidence/history/change) | Class |
|----|------------------------|-------------|--------------|------------------|-------|---------------------------------|-------|
| R-1 | <failure mode> | <area> | 3 | 2 | 6 | [EV] <prior regression> | [EV] |
| R-2 | <…> | <…> | 2 | 1 | 2 | [REC] <inference> | [REC] |

**Ranking:** <R-1 > R-… ; note any risks that are severe-if-true but low-likelihood.>

### 4.1 Likelihood drivers
<History (failure-patterns), change blast radius, complexity, external dependencies, first-time features.>

### 4.2 Impact drivers
<User reach, criticality of flow, data integrity, revenue/compliance, reversibility.>

## 5. Deliverables
- **Prioritized risk list** (above), to drive scope/depth in the Test Strategy.
- **Coverage implication per risk:** <R-1 → deep functional + security; R-2 → smoke only>.

## 6. Recommendation
- [REC] <where to concentrate testing; what to explicitly deprioritize; risks to accept with sign-off.>

## 7. Confidence Report
- **Confidence:** High / Medium / Low
- **Evidence used:** <history/change/design available>
- **Missing evidence:** <no history for area X, etc.>
- **Assumptions:** <[ASM] likelihood inferred where history absent>
- **Blockers:** <…>
- **Recommended next actions:** <proceed to strategy; gather history for X>

## 8. Traceability
Risk ↔ requirement (AC/JIRA-KEY) ↔ change (PR) ↔ planned coverage (strategy) ↔ (later) cases/defects.

## 9. Open questions / Unknowns
- [UNK] <unrated risk pending data> — why it matters.
