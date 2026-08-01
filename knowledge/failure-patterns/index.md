# knowledge/failure-patterns/

**Purpose:** recurring/known failure **signatures** — the enforced-knowledge tier that future runs test for
automatically. This is where promoted bugs and API/crash signatures live so the same class can't silently
return. **Scope:** **client** (a generic pattern may also exist as a framework standard). **Retrieval tags:**
failure-pattern, signature, recurrence, <symptom/module>. Used by Test Strategy, Test Case Generation,
Execution/Proxy/Crash analysis, Git Impact.

## How this accrues
Populated by **promotion** (`promotion-rules.md`): a defect seen `sightings ≥ 2`, or any incident-class/
security/data-integrity defect (first sighting), is promoted here from `previous-bugs`/`known-issues` and
paired with a **permanent regression case**. Once present, the pattern is retrieved by default for its area:
Test Strategy raises its likelihood, Test Case Generation always emits its regression case, and the analysis
agents watch for its signature. Starts empty; encodes the project's hardest-won lessons over time.
