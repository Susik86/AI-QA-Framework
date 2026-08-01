# Knowledge Promotion Rules

How a **recurring or high-impact issue becomes permanent, enforced knowledge** — so the framework stops
re-shipping the same class of bug. Promotion is the mechanism that turns memory into automatic future
coverage. Referenced by CLAUDE.md §12 and the Bug/Execution/Crash/Proxy skills.

## The promotion trigger
An entry is promoted when **any** of these holds:
- **Recurrence:** `sightings ≥ 2` (the same signature/pattern observed on ≥ 2 occasions), **or**
- **Incident-class:** any Blocker/High defect, a production incident, a security defect, or a data-integrity
  defect — promoted on the **first** sighting (severity overrides the count), **or**
- **Invariant discovered:** a rule that must always hold for a module (promote immediately as an invariant).

## What promotion does
1. **Reclassify** the entry into an *enforced* category:
   - recurring defect signature → `failure-patterns`
   - always-true module rule → `module-invariants`
   - (keep the originating `previous-bugs`/`known-issues` entry, linked, for history)
2. **Create a regression case** — Bug Reporting / Test Case Generation add a permanent regression test that
   reproduces the pattern, tagged `regression` (and `smoke` if on a critical path).
3. **Wire it into future runs** — the pattern/invariant is now retrieved by default for its area, so:
   - Test Strategy raises likelihood for that area,
   - Test Case Generation always emits its regression case,
   - Execution/Proxy/Crash analysis check for the signature,
   - Git Impact flags changes touching the invariant's module.
4. **Raise confidence/visibility** — promoted entries rank higher in retrieval (retrieval-rules §Ranking).

## Governance
- Promotion is a **human-approved** step (it changes enforced coverage). The agent proposes; a human
  confirms. This preserves human-governance while letting the system compound learning.
- Scope is preserved: a client-specific pattern promotes within `clients/<name>/knowledge/`; only a
  genuinely generic pattern is proposed for `scope: framework` (rare, via framework maintenance).

## De-promotion / retirement
- If a pattern is fixed at the root and cannot recur (e.g. the class is eliminated by an architectural
  change), mark the failure-pattern `status: deprecated` with a note — but **keep the regression test** as a
  guard unless there's strong reason to remove it.
- Invariants are retired only when the module contract genuinely changes; record `superseded-by`.

## Why this matters
This is the compounding loop of the framework: every confirmed, recurring, or severe issue becomes a
permanent test and a retrieval-default. Over time a client's KB encodes its hardest-won lessons, and QA gets
strictly better at catching what has hurt before — without any framework change.

## Audit trail
Every promotion records: trigger (recurrence count / severity / invariant), the linked source entries, the
regression case id created, the approver, and the date. Promotions are traceable end to end.
