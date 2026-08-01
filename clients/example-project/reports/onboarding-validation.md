<!-- Sample output of /qa-project-bootstrap for Notely. Standard Output Contract. Labels: [OBS][EV][REC][ASM][UNK]. -->
# Onboarding Validation — Notely (example-project)

## 1. Summary
**Readiness: CONDITIONAL — READY for functional/automation QA on dev+staging.** One capability gap (Zephyr
not connected) and one Unknown (prod performance budgets) constrain scope but do not block QA. Framework
inherited unmodified.

## 2. Context & Inputs
- **Client:** example-project (Notely) · **Scaffolded from:** `clients/_TEMPLATE/`
- **Loaded:** `project_context/project-context.md`, `technology-stack.md`, `config/config.yaml`,
  `config/mcp-status.md`, `config/pipelines.md`
- **Knowledge retrieved:** `architecture/mod-overview`, `known-issues/ki-offline-sync-duplicate`,
  `release-history/rel-2026-06`; inherited framework standards (testing/automation/platform).

## 3. Evidence
- [OBS] Eight required inputs present in project context (roles model, critical flows, environments,
  authorized scope all filled).
- [OBS] MCP status: 8/9 capabilities connected; **Zephyr = gap** (`config/mcp-status.md`).
- [EV] Framework skills discoverable (13 agents incl. orchestrator + bootstrap) — inherited from
  `.claude/skills/`.
- [EV] Highest-risk area = **Sync** (foundational + recurring defect promoted to failure-pattern).

## 4. Analysis
- **Structure/inheritance:** ✅ no framework files created/edited; client folder is config+context only.
- **Required inputs:** ✅ all present; 1 Unknown (prod perf budgets).
- **MCP connectivity:** ⚠️ Zephyr not connected → test cases local/draft, pending-sync; coverage computed
  vs acceptance criteria (not a hard blocker for functional QA).
- **Governance/security:** ✅ authorized scope = dev+staging; prod excluded from write/perf/security; secrets
  by reference only; scan clean.
- **Knowledge:** ✅ seeded (architecture, known-issue, release-history); sync invariant + failure-pattern in place.

## 5. Deliverables
- Validated client scaffold + context + config + seeded knowledge (this onboarding).
- **Seed risk view:** Sync (High), Sharing/permissions (High), Auth (foundational). → feeds Test Strategy.
- **Recommended first QA action:** `/qa-orchestrator` objective "feature-full QA for the Share-note feature"
  — exercises sharing roles + sync; or `/qa-requirement-analysis` on the next NOTE story.

## 6. Recommendation
- [REC] Proceed with functional + automation QA on **staging**. Connect **Zephyr** to enable central
  traceability/coverage (currently local/draft). Define **prod performance budgets** before any prod perf work.

## 7. Confidence Report
- **Confidence:** High (readiness assessment)
- **Evidence used:** context files, MCP status, skill discovery, seeded knowledge
- **Missing evidence:** Zephyr coverage data (not connected); prod performance budgets [UNK]
- **Assumptions:** [ASM] credential references resolve at run time (secrets manager reachable)
- **Blockers:** none blocking functional QA; Zephyr gap limits central coverage traceability
- **Recommended next actions:** connect Zephyr; define perf budgets; run feature-full on Share-note

## 8. Traceability
Context ↔ Jira (NOTE/NQA) ↔ repos (mobile/web/api) ↔ Figma (web/mobile/Ink) ↔ knowledge (sync invariant).

## 9. Open questions / Unknowns
- [UNK] Prod performance budgets undefined → prod perf assessment out of scope this cycle.
- [UNK] Zephyr connection pending → coverage traceability incomplete until resolved.
