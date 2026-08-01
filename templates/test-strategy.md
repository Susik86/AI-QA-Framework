<!--
TEMPLATE: Test Strategy
Produced by: qa-test-strategy   |   Save to: clients/<name>/reports/strategy/<feature-or-release>-strategy.md
Realizes the Standard Output Contract. Pairs with risk-assessment.md. Labels: [OBS] [EV] [REC] [ASM] [UNK].
-->
# Test Strategy — <feature / release / change>

## 1. Summary
<1–3 lines: the approach and where effort is concentrated (e.g. "deep functional + security on auth; smoke elsewhere").>

## 2. Context & Inputs
- **Scope subject:** <feature / epic / release / PR>
- **Inputs:** requirement review <link> · change-impact <link> · design review <link> · risk register <link>
- **Constraints:** <timeline, environments, resources, compliance>
- **Knowledge retrieved:** standards, failure/regression history, prior strategies — <ids>

## 3. Evidence
- [EV] <risk item / history driving the plan> — <risk id / KB id>

## 4. Analysis
- **Risk basis:** summary of the risk register (see `…-risk.md`); top risks R-1…R-n.
- **Allocation rationale:** how depth maps to risk (deep where score high; smoke where low).

## 5. Deliverables
### 5.1 Scope
- **In scope:** <areas/flows>
- **Out of scope (explicit):** <areas deliberately excluded + why>

### 5.2 Test types & depth (by area, justified by risk)
| Area | Types (functional/API/mobile/web/perf/security/a11y/l10n/compat/exploratory) | Depth (smoke/targeted/exhaustive) | Justification (risk) |
|------|------------------------------------------------------------------------------|-----------------------------------|----------------------|
| <area> | <types> | <depth> | R-# <why> |
- **Excluded types + why:** <e.g. no perf pass — low-risk static screen.>

### 5.3 Environments, devices, data
- **Environments/tenants:** <…> · **Devices/browsers/locales:** <…>
- **Test-data needs:** <data classes/fixtures — hand to Test-Data plugin if present>

### 5.4 Entry criteria (must be true to start)
- <build available in env X; feature flag on; test data ready; design finalized>

### 5.5 Exit criteria (measurable definition of done)
- <All Blocker/High resolved; smoke + impact-regression green; coverage of AC ≥ target; crash-free ≥ threshold>

### 5.6 Dependencies & assumptions
- <blockers, environment/data dependencies> · [ASM] <assumptions taken to proceed>

## 6. Recommendation
- [REC] <recommended execution order; what to automate first; risks to accept with sign-off.>

## 7. Confidence Report
- **Confidence:** High / Medium / Low
- **Evidence used:** <inputs present>
- **Missing evidence:** <no change-impact / thin history>
- **Assumptions:** <[ASM] …>
- **Blockers:** <…>
- **Recommended next actions:** <proceed to case generation; resolve dependency X>

## 8. Traceability
Risks (R-#) ↔ requirements (AC/JIRA-KEY) ↔ planned coverage areas ↔ (later) cases/automation/defects.

## 9. Open questions / Unknowns
- [UNK] <scope/criticality/compliance item to confirm> — impact on the plan.
