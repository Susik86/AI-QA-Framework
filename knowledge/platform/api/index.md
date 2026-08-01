# knowledge/platform/api/

**Purpose:** API/service QA norms. `scope: framework`. **Retrieval tags:** api, rest, graphql, contract,
status, idempotency, pagination, auth. **Status:** seeded.

## Seed norms
- **pat-status-semantics** — correct status usage: 2xx success, 4xx client/validation/permission, 5xx server;
  a 200 with a wrong/empty body is a defect wearing a success costume — validate the payload, not just status.
- **pat-contract-conformance** — responses match the contract/OpenAPI: required fields, types, no leaked/extra
  fields; version/deprecation respected.
- **pat-negative-payloads** — test invalid/missing/oversized/malformed inputs; expect correct 4xx + safe
  error messages (no stack/secret leakage).
- **pat-idempotency-and-retries** — idempotent methods behave idempotently; retries/timeouts don't double-act;
  rate-limits enforced.
- **pat-pagination-and-filtering** — pagination, sorting, and filtering are correct and consistent at
  boundaries (empty, single, large sets).
- **pat-authz-server-side** — authorization enforced server-side per role; UI hiding is not access control.
