<!--
TEMPLATE: Bug Report / Defect
Produced by: qa-bug-reporting   |   Save to: clients/<name>/defects/<id-or-slug>.md (+ Jira on approval)
Realizes the Standard Output Contract. Labels: [OBS] [EV] [REC] [ASM] [UNK].
Rules: reproducible or needs-verification · dedupe before filing · ONE bug per report · severity ⟂ confidence · never auto-file.
-->
# Bug — <area> — <symptom in one line>

## 1. Summary
- **Severity:** Blocker / High / Medium / Low   **Priority:** P1–P4   **Confidence:** confirmed / needs-verification
- **Type:** functional / UX / crash / data / security / performance
- **Dedupe status:** new / duplicate-of <KEY> / regression-of <KEY>
- <One-line statement of the defect.>

## 2. Context & Inputs
- **Source finding:** execution/proxy/crash report <link> or manual observation
- **Environment:** app + version/build · device/OS or browser · env/tenant · user/role
- **Inputs:** RCA/localization <link> · evidence bundle <path> · source case <TC-…> / requirement <JIRA-KEY>

## 3. Evidence  (redacted)
- **Steps to reproduce:**
  1. <deterministic step>
  2. <…>
  - **Frequency:** always / intermittent (<n/m>) / once
- **Expected:** <what should happen>
- **Actual:** [OBS] <what happens>
- **Attachments:** <screenshot / video / trace / HAR excerpt / stack trace> — <paths> (secrets/PII redacted)

## 4. Analysis
- **Localization:** [EV] frontend / backend / data / config / native-crash(frame) — from RCA <link>
- **Dedupe reasoning:** [EV] <searched tracker + KB; matched/likely-distinct because …>
- **Suspected change / owner:** <PR / component / team> (if known)
- **Severity rationale:** impact <…> × reach/frequency <…> (per config/severity-taxonomy.yaml)

## 5. Deliverables
### 5.1 Defect (ready-to-file)
- **Project / type / component:** <Jira project · Bug · component> · **Labels:** <…>
- **Title:** <area — symptom> · **Severity/Priority:** <…> · **Links:** requirement <KEY>, case <TC>, PR <#>
### 5.2 Dedupe verdict
- new / duplicate-of <KEY> (link, add evidence) / regression-of <KEY> (flag returned)
### 5.3 KB promotion proposal (→ knowledge, human-approved)
- Promote to `failure-patterns`? <yes/no> (recurrence / incident-class) + regression-test request <TC to add>

## 6. Recommendation
- [REC] **File to tracker? PROPOSED — requires human approval** (never auto-filed). On approval: create with
  fields+attachments+links above; report back the created **ID/link**.
- [REC] <add regression case; watch related area.>

## 7. Confidence Report
- **Confidence:** High (reproduced + evidence + localized) / Medium (intermittent / KB-only dedupe) / Low (anecdotal)
- **Evidence used:** <steps result, artifacts, RCA>
- **Missing evidence:** <no reliable repro; tracker unavailable for dedupe>
- **Assumptions:** <[ASM] …>
- **Blockers:** <tracker down → pending-file; approval not granted>
- **Recommended next actions:** <reproduce X; get approval to file; add regression>

## 8. Traceability
Defect ↔ case (TC/Zephyr) ↔ requirement (AC/JIRA-KEY) ↔ change (PR) ↔ run.

## 9. Open questions / Unknowns
- [UNK] <root cause unconfirmed / repro conditions unclear> → filed as needs-verification.
