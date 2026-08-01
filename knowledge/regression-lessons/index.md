# knowledge/regression-lessons/

**Purpose:** specifically, **bugs that came back** and why — the highest-signal input for targeted
regression. **Scope:** **client**. **Retrieval tags:** regression, recurrence, <feature/module>, root-cause.
Used by Test Strategy (raise likelihood), Test Case Generation (regression cases), Git Impact (blast radius).

## How this accrues
Ingested when a defect recurs or a regression is caught. Each entry records the pattern, why it recurred
(fix incomplete / missing coverage / adjacent change), and the regression test that now guards it. Recurrence
(`sightings ≥ 2`) triggers **promotion** to `failure-patterns` + a permanent regression case
(`promotion-rules.md`). Starts empty.
