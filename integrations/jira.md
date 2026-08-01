# Adapter: Jira

- **Capability:** `requirements`, `defects`, `traceability` (system of record for requirements & defects)
- **Vendor(s):** Jira (swappable: Linear, Azure DevOps, Shortcut — same capability, different adapter)
- **Used by:** Requirement Analysis, Bug Reporting, Release Quality, Git Impact (link), Test Case Generation (link)

## Operations
| op | kind | governed | inputs → returns |
|----|------|----------|------------------|
| `requirements.get` | read | no | issue key(s) → issue(s): summary, description, acceptance criteria, status, links |
| `requirements.search` | read | no | JQL/filter → issues |
| `requirements.getEpic` | read | no | epic key → epic + child issues |
| `defects.search` | read | no | JQL (dedupe) → matching defects |
| `defects.create` | **write** | **yes** | defect fields + attachments + links → new key |
| `defects.update` | **write** | **yes** | key + fields → updated |
| `defects.transition` | **write** | **yes** | key + target state → transitioned |
| `traceability.link` | **write** | **yes** | source ↔ target (requirement/case/defect) → link |

## Client config (`clients/<name>/config/`)
`base_url` · `project_key(s)` · `auth_ref` (secrets-manager/env key — never a value) · issue-type + field
mapping (acceptance-criteria field, severity/priority fields, components, labels).

## Health check
`requirements.search` with a trivial bounded JQL (e.g. 1 recent issue) → confirms connectivity + auth + project access.

## Degradation (unavailable)
Reads: proceed on provided text; mark tracker traceability **Unknown**. Writes: **queue as pending-tracker**
in the local defect artifact; **never invent a key** or claim a filing occurred.

## Governance & redaction
All create/update/transition/link ops are **governed** — proposed, human-approved before execution. Redact
tokens/PII from anything read into reports/KB. Least-privilege project scope.

## Vendor swap
A different tracker implements the same eight ops → agents unchanged; only `clients/<name>/config` +
`source_code/adapters/<vendor>/` change.
