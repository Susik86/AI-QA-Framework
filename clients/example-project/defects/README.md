# defects/ — populated at runtime

Local defect records + `defect-log.md`, produced by **qa-bug-reporting** (per `templates/bug-report.md`),
mirroring/linking the Jira system of record (project NOTE, label `qa-found`). Empty until defects are found.

Rules in effect: dedupe before filing · one bug per report · severity ⟂ confidence · **file to Jira only on
human approval** · recurring/incident defects promoted to `knowledge/failure-patterns` + a regression case
(e.g. the sync duplication pattern already promoted from `knowledge/known-issues/ki-offline-sync-duplicate`).
