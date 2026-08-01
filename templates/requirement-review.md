<!--
TEMPLATE: Requirement Review
Produced by: qa-requirement-analysis   |   Save to: clients/<name>/requirements/<jira-key>-review.md
Realizes the Standard Output Contract (skills/_SKILL_TEMPLATE.md). Fill every <…>; delete comments.
Label claims: [OBS] Observed · [EV] Evidence · [REC] Recommendation · [ASM] Assumption · [UNK] Unknown.
-->
# Requirement Review — <requirement title> (<JIRA-KEY>)

## 1. Summary
<1–3 lines: what this requirement is and the headline verdict — testable / gaps found / blocked.>

## 2. Context & Inputs
- **Requirement source:** <Jira key(s) / spec / PRD> — <link>
- **Design source:** <Figma frame(s) / link> — <or "none">
- **Project context used:** <roles model, business rules, environments> — `clients/<name>/project_context/…`
- **Knowledge retrieved:** <KB entries: prior gaps, known issues, invariants> — <ids/links>

## 3. Evidence
<Quote/cite the actual requirement text and design states observed. Label each item [OBS]/[EV].>
- [EV] <criterion/behavior as stated in the source> — <link>
- [OBS] <state observed in the design> — <frame ref>

## 4. Analysis
### 4.1 Acceptance criteria (verifiable)
| # | Given / When / Then | Verifiable? | Source |
|---|---------------------|-------------|--------|
| AC-1 | Given <…> When <…> Then <observable result> | Yes / No→flag | <JIRA-KEY> |

### 4.2 Testability verdict
<Which criteria are observable/verifiable; list any that are NOT and why.>

### 4.3 Gap analysis
| Gap | Type (state/edge/permission/error/empty/offline/non-functional) | Impact | Class |
|-----|------------------------------------------------------------------|--------|-------|
| <missing empty-state behavior> | state | <user sees blank> | [UNK] open question |

### 4.4 Roles & permissions impact
<What differs per role; note where an absence is correct (No Access) vs a defect.>

## 5. Deliverables
### 5.1 Test conditions (→ qa-test-case-generation)
| ID | Condition | Type (positive/negative/edge/permission/data/non-functional) | Trace |
|----|-----------|--------------------------------------------------------------|-------|
| TC-COND-1 | <what to verify> | <type> | AC-1 / <JIRA-KEY> |

### 5.2 Seed risk areas (→ qa-test-strategy)
| Risk area | Why (impact × likelihood) | Class |
|-----------|---------------------------|-------|
| <area> | <rationale + any history> | [REC] |

## 6. Recommendation
- [REC] <what to clarify with product/dev; how to test; what to prioritize.>

## 7. Confidence Report
- **Confidence:** High / Medium / Low
- **Evidence used:** <sources actually read>
- **Missing evidence:** <e.g. no design, thin criteria>
- **Assumptions:** <[ASM] …>
- **Blockers:** <what prevents completion>
- **Recommended next actions:** <clarify X; proceed to strategy; etc.>

## 8. Traceability
<JIRA-KEY> ↔ AC-# ↔ TC-COND-# ↔ (future) case ↔ defect. Design: <Figma node(s)>.

## 9. Open questions / Unknowns
- [UNK] <question to confirm before testing> — impact on coverage: <…>
