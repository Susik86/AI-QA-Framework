# Adapter: Zephyr

- **Capability:** `test-management` (test cases, traceability, coverage) — system of record for cases & coverage
- **Vendor(s):** Zephyr (swappable: TestRail, Xray, qTest, Azure Test Plans)
- **Used by:** Test Case Generation (primary), Execution Analysis (update executions), Git Impact & Release Quality (coverage)

## Operations
| op | kind | governed | inputs → returns |
|----|------|----------|------------------|
| `test-management.search` | read | no | folder/label/query → existing cases (dedupe/extend) |
| `test-management.getCoverage` | read | no | requirement/release → coverage view |
| `test-management.createCase` | **write** | **yes** | case (per `templates/zephyr-test-case.md`) → new key |
| `test-management.updateCase` | **write** | **yes** | key + fields → updated |
| `test-management.linkRequirement` | **write** | **yes** | case ↔ Jira key → traceability link |
| `test-management.recordExecution` | **write** | **yes** | case + run result + evidence → execution |

## Client config
`base_url`/`project` · `auth_ref` · folder/label taxonomy · field mapping (priority, tags, components).

## Health check
`test-management.search` on a known folder → confirms access + auth.

## Degradation (unavailable)
Generate/keep cases **local & draft, pending-sync** (in `clients/<name>/test_cases/`); coverage computed
against local suite + acceptance criteria. **Never invent existing case ids** or fabricate coverage numbers.

## Governance & redaction
All create/update/link/record ops are **governed** (human-approved). Coverage always reconciles to this SoR
(routing-rules), not to an ad-hoc run tally.

## Vendor swap
TestRail/Xray implement the same ops → Test Case Generation & coverage reporting unchanged.
