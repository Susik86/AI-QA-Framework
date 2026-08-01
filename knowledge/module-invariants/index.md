# knowledge/module-invariants/

**Purpose:** rules that must **always** hold for a module (contracts/guarantees) — checked on every run and
whenever a change touches the module. **Scope:** **client** (occasionally a generic invariant is a framework
standard instead). **Retrieval tags:** invariant, contract, guarantee, <module>. Used by Git Impact, Test
Case Generation, and the analysis agents.

## How this accrues
Ingested (`type: invariant`) when an invariant is discovered — often the moment one is violated (a defect
reveals the rule). Promoted **immediately** on discovery (`promotion-rules.md`: invariant trigger) and paired
with a regression check. Git Impact flags any change touching an invariant's module. Starts empty; each entry
is a hard rule the product must never break.
