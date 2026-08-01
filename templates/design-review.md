<!--
TEMPLATE: Design Review
Produced by: qa-design-review   |   Save to: clients/<name>/reports/design-review/<feature-or-frame>.md
Realizes the Standard Output Contract. Labels: [OBS] [EV] [REC] [ASM] [UNK].
-->
# Design Review — <feature / screen(s)>

## 1. Summary
<1–3 lines: state-coverage verdict + headline gaps (e.g. "empty & error states undesigned; contrast fails on 2 elements").>

## 2. Context & Inputs
- **Design source:** <Figma file / frames> — <links>
- **Requirement/criteria:** <JIRA-KEY / acceptance criteria> — <or "none — design-only review">
- **Build compared:** <yes: platform/screen captured> / <no — comparison marked Unknown>
- **Targets:** roles <…> · locales <…> · devices/breakpoints <…>
- **Knowledge retrieved:** design-system/a11y/l10n standards, prior UI defects — <ids>

## 3. Evidence
- [OBS] <screen/state observed in design> — <frame ref>
- [OBS] <built screen state> — <screenshot path> (if comparison performed)

## 4. Analysis
### 4.1 State coverage (per screen)
| Screen | Default | Empty | Loading | Error | Success | Partial/Paginated | Offline | No-permission |
|--------|:------:|:-----:|:-------:|:-----:|:-------:|:-----------------:|:-------:|:-------------:|
| <screen> | ✓ | ✗ | ✓ | ✗ | ✓ | n/a | ✗ | ✓ |
<✗ = missing/undesigned → gap.>

### 4.2 Role/permission coverage
<Undesigned role variants; is an absence correct (No Access) or a gap?>

### 4.3 Accessibility (design-level)
| Check | Result | Evidence |
|-------|--------|----------|
| Contrast | pass/fail | <element / ratio> |
| Target size | pass/fail | <element> |
| Focus order / labels / text scaling / semantics | pass/fail | <…> |

### 4.4 Localization / compatibility
<Text expansion/RTL/truncation risk; responsive/adaptive behavior across target devices/breakpoints.>

### 4.5 Design ⇄ requirement / Design ⇄ implementation
| Type | Finding | Expected | Actual | Evidence | Class |
|------|---------|----------|--------|----------|-------|
| req-gap | <criterion not designed> | <AC> | <design> | <frame> | [UNK]/[EV] |
| impl-discrepancy | <build differs from design> | <design> | <build> | <screenshot> | [OBS] |

## 5. Deliverables
### 5.1 Missing-states list (→ qa-test-case-generation / qa-requirement-analysis)
| Screen | Missing state | Risk |
|--------|---------------|------|
| <screen> | <empty/error/…> | <what user sees> |

### 5.2 Design test conditions (→ qa-test-case-generation)
| ID | Condition (state/role/a11y/l10n) | Trace (frame ↔ AC) |
|----|----------------------------------|--------------------|
| DTC-1 | verify <state/role/a11y> | <frame> ↔ <AC> |

## 6. Recommendation
- [REC] <states to design; a11y fixes; what to confirm with product/design.>

## 7. Confidence Report
- **Confidence:** High / Medium / Low
- **Evidence used:** <Figma structural data / requirements / build>
- **Missing evidence:** <no build to compare; static export only>
- **Assumptions:** <[ASM] …>
- **Blockers:** <…>
- **Recommended next actions:** <…>

## 8. Traceability
Figma node(s) ↔ <JIRA-KEY>/AC ↔ DTC-# ↔ (later) cases/defects.

## 9. Open questions / Unknowns
- [UNK] <intentional scope decision vs omission?> — confirm with design/product.
