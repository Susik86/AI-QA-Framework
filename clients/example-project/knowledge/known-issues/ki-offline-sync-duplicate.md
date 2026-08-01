---
id: known-issues/ki-offline-sync-duplicate
title: Offline edits to the same note can duplicate on reconnect (conflict path)
category: known-issues
type: bug
scope: client:example-project
tags: [sync, offline, conflict, duplication, mobile, known-issue]
status: active
confidence: high
source: NOTE-1187 (fixed 2026-05) — recurred once as NOTE-1402
sightings: 2
links: [architecture/mod-overview, module-invariants/inv-sync-no-data-loss, failure-patterns/pat-sync-conflict-duplication]
---
## Fact
When two clients edit the **same** note offline and reconnect near-simultaneously, the conflict path can
create a duplicate note instead of flagging a single conflict. Observed in NOTE-1187 (fixed), recurred as
NOTE-1402.

## Why it matters (QA impact)
Sync conflict handling is Notely's highest-risk area and this pattern has recurred (`sightings: 2`) →
**promoted** to a failure-pattern with a permanent regression test. Any Sync change must exercise it.

## How to apply
Include the two-client concurrent-offline-edit regression case in every Sync-touching run. Verify the
outcome is a single note with a conflict flag — never a duplicate. Check `module-invariants/inv-sync-no-data-loss`.

## Evidence
Jira NOTE-1187, NOTE-1402; RCA in those tickets. This entry seeded at onboarding; recurrence triggered
promotion per `knowledge/promotion-rules.md`.
