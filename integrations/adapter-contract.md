# MCP Adapter Contract

The interface **every** integration adapter implements. It is the vendor-independent boundary (Layer 2):
agents call a **capability**, never a vendor. Swapping Jira→another tracker, or Crashlytics→another crash
tool, changes one adapter — never an agent, prompt, template, or the workflow.

> Declarative contracts live here (`integrations/`); executable adapters live in `source_code/adapters/`.
> Agents consume the **capability**; only the adapter knows the vendor.

## Every adapter MUST declare
| Element | Meaning |
|---------|---------|
| **Capability** | The framework capability it provides (e.g. `requirements`, `crash-analysis`) — the name agents use |
| **Vendor(s)** | The concrete system(s) it wraps (e.g. Jira, TestRail) — invisible to agents |
| **Operations** | Named ops with typed inputs/outputs, each classified **read** or **write** |
| **Config schema** | What the client supplies in `clients/<name>/config/`: endpoint(s), auth **reference**, scope/keys |
| **Auth model** | How credentials are resolved (secrets manager / env var) — **references only, never values** |
| **Health check** | A cheap read op to verify connectivity + auth (used by bootstrap/validation) |
| **Degradation** | Behavior when unavailable: return `unavailable`, agents record **Unknown**, never fabricate |
| **Error mapping** | Vendor errors → normalized framework errors (`not-found`, `unauthorized`, `rate-limited`, `conflict`, `unavailable`) |
| **Redaction** | Fields stripped/redacted on the way out (secrets, tokens, PII) |
| **Rate-limit policy** | Backoff/retry for reads; writes never auto-retry blindly |
| **Used by** | Which agents/capabilities depend on it |

## Operation classification & governance
- **read** — safe to call without approval (fetch a requirement, a diff, a crash issue, a capture).
- **write** — outward/destructive (create/transition a Jira issue, push/PR, author a Zephyr case, run a
  live write-flow). **Every write is a governed action**: the agent *proposes* it; a **human approves**
  before the adapter executes (CLAUDE.md §8). Adapters must expose writes as explicit, approvable operations
  — never as silent side effects of a read.

## Standard operation shape
```
op: <capability>.<verb>            # e.g. requirements.get, defects.create
kind: read | write
inputs: { … typed … }              # ids/keys/queries; client scope from config
returns: { … typed … } | unavailable | error:<normalized>
governed: false | true             # true ⇒ human approval required before execution
idempotent: true | false
```

## Invariants (all adapters)
- **Capability, not vendor** — no vendor name leaks past the adapter into agents/prompts/workflow/templates.
- **Secrets by reference** — resolve from a secrets manager/env; never store, log, or return raw credentials.
- **Least privilege** — request the minimum scope the capability needs.
- **Unavailable ⇒ Unknown** — never fabricate the data a down/absent system would have returned.
- **Deterministic reads** — same inputs + same remote state → same result; record what was fetched for audit.
- **Vendor-swap safe** — two vendors for one capability = two adapters exposing the *same* operations; the
  client config selects which. Agents are unchanged.
- **Contract-tested** — each adapter has contract tests (`source_code/adapters/<name>/tests/`) proving it
  honors this interface.

## Adding an adapter (extension point)
1. Create `integrations/<system>.md` declaring the elements above.
2. Implement `source_code/adapters/<system>/` to the interface, with contract tests.
3. Register its capability + routing in `routing-rules.md`.
4. Document required client config in the adapter doc; bootstrap's MCP checklist picks it up.
No agent/skill/template/workflow change is required.
