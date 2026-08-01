# knowledge/decision-history/

**Purpose:** record of significant QA/release **decisions and their outcomes** — for consistency and to power
release prediction. **Scope:** **client**. **Retrieval tags:** decision, release, go-no-go, risk-accepted,
outcome. Used by Release Quality and a future Release-Prediction plugin.

## How this accrues
Release Quality proposes an entry (`type: decision`) at each go/no-go: the verdict, the evidence, risks
accepted, and — recorded **post-release** — the actual outcome (clean / defect-escape / rollback). This
closes the prediction loop: past decisions + outcomes inform future confidence. Starts empty.
