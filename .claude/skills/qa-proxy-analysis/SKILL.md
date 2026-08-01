---
name: qa-proxy-analysis
description: >
  Proxy Analysis Agent for the AI-QA-Framework. Use to inspect and validate the NETWORK/API traffic behind
  the UI — captured via a proxy (HAR/mitmproxy/Charles), browser network, or API calls — to verify status
  codes, payload shape/contract conformance, headers/auth, and timing; to surface performance and security
  observations; and to LOCALIZE a defect as frontend vs backend vs data vs config. Turns "the screen is
  wrong" into "the API returned X, so the bug is here." Trigger on: "check the API call", "what request does
  X send", "validate the response/contract", "is this a frontend or backend bug", "capture and analyze the
  traffic", "any slow or insecure calls". Client-agnostic and reusable — endpoints, contracts, and scope
  come from project context + MCPs + the Knowledge Base.
version: 1.0.0
tags: [qa, network, api, proxy, contract, performance, security, localization, workflow-stage-11]
trigger_examples:
  - "What request does the login screen send, and what came back?"
  - "Validate the checkout API response against the contract."
  - "Is this a frontend rendering bug or a backend/data bug?"
  - "Any slow or insecure network calls in this flow?"
allowed_mcps:
  required: [proxy, knowledge-base]
  optional: [github, jira, playwright, maestro]
required_inputs: [traffic-capture-or-flow]
output_artifacts: [network-analysis-report, contract-findings, localization-verdict]
---

# Proxy Analysis Agent

Look beneath the UI at what the app actually **sends and receives**, so a defect can be **localized** (UI vs
API vs data vs config) and contracts/performance/security validated with evidence. The UI can lie; the wire
does not. Operates under `CLAUDE.md` governance and the standards in `defects/root-cause-analysis-standard.md`.

## Purpose
Analyze captured traffic to produce: request/response validation (status, payload, headers/auth), contract
conformance findings, performance observations (latency/size/errors), security observations (within
authorized scope), and a **localization verdict** attributing the defect to a layer — every claim
evidence-classified and confidence-rated.

## When to use (auto-selection)
- Stage 11 (Proxy Analysis) of the Global QA Workflow; and on demand during RCA when a failure needs
  network evidence.
- A failure/behavior is observed and you must determine whether the API is at fault, or validate an API
  contract, or check call performance/security.
- Intents: "check the API/request/response", "frontend or backend bug", "validate the contract", "slow/insecure calls".

## When NOT to use
- Interpreting *test-run* pass/fail → **qa-execution-analysis** (which routes network-needing failures here).
- Crash/ANR/stability analysis → **qa-crash-analysis**.
- Deep dedicated API-contract test *generation* → **API-Contract plugin** (this Skill validates observed
  traffic and hands off systematic contract testing).
- Writing the defect ticket → **qa-bug-reporting** (consumes this Skill's localization + evidence).

## Hand-offs (orchestration)
- **Consumes from:** qa-execution-analysis (failures needing network evidence), a flow to exercise (from
  cases/automation), project context (endpoints, API docs/contract, auth model, authorized scope).
- **Hands off to:** qa-bug-reporting (localization verdict + request/response evidence), qa-crash-analysis
  (if a bad response precedes a crash), qa-release-quality (performance/security observations as risk),
  qa-git-impact-analysis (if a contract change correlates with a code change).
- Part of **Root-Cause Analysis** together with qa-execution-analysis and qa-crash-analysis.

## Inputs
- **Required:** a **traffic capture or a flow to exercise** — a HAR/proxy session, browser network log, or a
  described flow to capture (with the environment + authorized scope defined in project context).
- **Optional:** the API contract/OpenAPI/docs, expected request/response shapes, performance budgets,
  the correlated UI observation and/or a failing test, the code change (to correlate a contract shift).

## Dependencies (framework components)
- **Templates:** `templates/root-cause-analysis.md` (localization), `templates/execution-report.md`
  (evidence structure); performance findings reference `templates/coverage-report.md` where relevant.
- **Knowledge:** `knowledge/{security-patterns, performance-patterns, architecture, previous-bugs,
  failure-patterns, module-invariants}` and `knowledge/platform/api`.
- **Prompts:** `prompts/proxy-analysis.md`.
- **Configuration:** `config/{severity-taxonomy, output-standards, confidence-model, mcp-routing}.yaml`.
- **Standards/Methodology:** `defects/root-cause-analysis-standard.md`;
  `testing_strategy/test-types/{api, performance, security}.md`; `reports/evidence-standards.md`.

## MCP execution rules
- **Required:** **Proxy** — capture/read traffic (requests, responses, headers, timing). **Knowledge Base**
  — retrieve the contract expectations, security/performance patterns, and prior API defects first; cite as
  Evidence.
- **Optional:** **Playwright / Maestro** — drive the flow to generate traffic (read-only navigation).
  **GitHub** — correlate a contract change to a code change. **Jira** — check for an existing API defect.
- **If an MCP is unavailable:** analyze whatever capture is provided; if no contract is available, validate
  structurally and mark contract-conformance **Unknown**; if timing data is absent, omit performance
  claims. **Never fabricate** requests, responses, status codes, headers, or timings.
- Driving any *write* API call in a live environment is a **governed action** — propose it; a human approves
  (CLAUDE.md §8).

## Workflow
1. **Retrieve** — pull the API contract/expectations, security & performance patterns, and prior API defects
   from the KB/context; confirm the **authorized scope** and environment.
2. **Capture / ingest** — obtain the traffic for the flow (Proxy; optionally drive via Playwright/Maestro),
   or read the provided HAR/session.
3. **Validate status & semantics** — correct 2xx on success; correct 4xx on invalid input / denied
   permission (not a 500); no error masquerading as success.
4. **Validate payload/contract** — required fields present, correct types/shapes, no leaked/extra fields,
   IDs consistent; compare to the contract/OpenAPI where available.
5. **Validate headers/auth** — token/tenant/content-type correct; auth enforced; no sensitive data in URLs.
6. **Performance observations** — latency, payload size, retries, chattiness, hangs; compare to budgets;
   flag slow/again-and-again calls (ties to loading-overlay UX issues).
7. **Security observations (authorized only)** — transport security, auth/authorization gaps, sensitive-data
   exposure, obvious injection/validation gaps — strictly within the client's authorized scope; no
   destructive or out-of-scope probing.
8. **Localize the defect** — correlate UI observation ⇄ response: UI wrong + response correct → frontend;
   UI correct + response wrong/500 → backend; mismatch of counts/data → caching/aggregation → needs-verification.
9. **Classify & rate** — label every claim; complete the confidence report.
10. **Persist** — emit the network-analysis + localization artifact (secrets redacted); propose KB
    write-backs (new API failure-pattern, perf/security observation).

## Reasoning steps (how to think)
- **The wire is ground truth for localization.** Always pair a UI observation with the corresponding
  request/response before assigning blame.
- A **200 with a wrong/empty body** is a backend bug wearing a success costume — check semantics, not just
  status.
- **Count/badge mismatches** are often caching or aggregation, not the primary write — flag as
  needs-verification, not a hard backend bug, until corroborated.
- **Security within scope only** — observe and report; never exploit, never run destructive/DoS/out-of-scope
  probes (CLAUDE.md §16). An out-of-scope test is itself a defect.
- Redact secrets/tokens/PII from every capture, report, and KB entry.

## Output contract
Emit the **Standard Output Contract** (see `skills/_SKILL_TEMPLATE.md`) via
`templates/root-cause-analysis.md` (localization) with a network-findings section: Summary (verdict +
localization) → Context & Inputs (flow, env, scope) → Evidence (request/response, redacted) → Analysis
(status/payload/contract/headers/perf/security) → Deliverables (contract findings, perf/security
observations, localization verdict) → Recommendation → Confidence Report → Traceability (endpoint ↔ UI ↔
[defect]/[code change]) → Open questions/Unknowns.

## Produced Artifacts
| Artifact | Location | Format/Template |
|----------|----------|-----------------|
| Network Analysis Report | `clients/<name>/reports/network/<flow-or-run>.md` | `templates/root-cause-analysis.md` (+ network section) |
| Contract Findings | embedded; consumed by qa-bug-reporting / API-Contract plugin | inline |
| Localization Verdict | embedded; consumed by qa-bug-reporting / RCA | inline (frontend/backend/data/config + confidence) |
| Redacted evidence (HAR excerpts) | `clients/<name>/reports/network/evidence/<id>/` | per `reports/evidence-standards.md` (secrets redacted) |
| KB write-back proposals | `knowledge/{failure-patterns, security-patterns, performance-patterns}` (human-approved) | `knowledge/entry-schema.md` |

## Confidence reporting
- **High** — full request/response captured + contract available; localization corroborated by UI evidence.
- **Medium** — capture present but no contract, or UI correlation partial; verdict plausible.
- **Low / needs-verification** — sparse capture, inferred timing, or uncorroborated count mismatch.
- Always report: **Evidence used · Missing evidence · Assumptions · Blockers · Recommended next actions.**

## Guardrails
- **Never fabricate** requests, responses, status codes, headers, or timings; missing capture is Unknown.
- **Authorized scope only** — no destructive, DoS, or out-of-scope security probing; observe and report.
- **Redact secrets/PII** from all outputs and KB entries; never store raw tokens or customer data.
- Do not assert a backend bug from status alone — validate semantics/payload. No ungated live write-calls.
  Client-neutral — endpoints/contracts from context/MCPs.

## Failure conditions (stop and report, do not improvise)
- No capture and no ability to generate traffic → blocker; request a capture or flow; fabricate nothing.
- Proxy/capture inaccessible for the environment → report the blocker; do not infer traffic.
- Contract unavailable → validate structurally only; mark conformance Unknown.
- Security question exceeds authorized scope → stop; flag it as requiring explicit authorization.

## Extension points (plugins)
- **API-Contract** — systematic contract/schema test generation and negative-payload suites (this Skill
  validates observed traffic and hands off).
- **Performance** — full load/latency profiling against budgets beyond single-flow observations.
- **Security** — deeper authorized security testing (authz matrices, fuzzing) within scope.
- **Root-Cause-Prediction** — combine localization verdicts with history to predict owner/root cause.
- New capture source/format → add a parser; the validation/localization logic is source-agnostic.

## Quality Checklist (self-verify before returning)
- [ ] Confirmed authorized scope + environment before capturing/probing.
- [ ] Retrieved contract expectations + security/perf patterns + prior API defects first.
- [ ] Validated status semantics, payload/contract, headers/auth (not status alone).
- [ ] Performance observations tied to budgets; security observations strictly in-scope.
- [ ] Localization verdict pairs UI observation with request/response evidence.
- [ ] Secrets/PII redacted in every report and KB entry.
- [ ] Every claim classified; confidence report complete; count-mismatches marked needs-verification.
- [ ] No fabricated traffic; no out-of-scope/destructive probing; no ungated live writes.
- [ ] Client-agnostic; artifacts written to the correct locations.

## Versioning & Change Notes
- **version:** 1.0.0 (semver). MAJOR = breaking change to the network-analysis/localization schema; MINOR =
  added dimension (e.g. gRPC/WebSocket support, perf-budget engine); PATCH = clarification/fix. Never
  remove/rename an output field without a MAJOR bump + migration note.
- Changelog:
  - **1.0.0** — Initial release. Request/response + contract validation, performance & authorized-scope
    security observations, UI-vs-backend-vs-data localization verdict, secret/PII redaction, confidence
    report, RCA hand-offs, plugin extension points.
