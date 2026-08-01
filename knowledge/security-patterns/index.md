# knowledge/security-patterns/

**Purpose:** reusable security-testing patterns and checks (OWASP-aligned, generic), used by Proxy Analysis,
Test Strategy, and a future Security plugin. `scope: framework`. **Retrieval tags:** security, authz, authn,
injection, transport, exposure, owasp. **Status:** seeded. **Authorized-scope only** — observe/report; never
run destructive/DoS/out-of-scope probes (CLAUDE.md §16).

## Seed patterns
- **pat-authorization-per-role** — verify server-side authorization for every role, not just UI hiding; a hidden control must also be denied at the API. (Broken-access-control class.)
- **pat-transport-security** — all traffic over TLS; no sensitive data in URLs/query strings; secure cookie flags.
- **pat-input-validation** — server validates/normalizes all input; injection (SQL/NoSQL/command/XSS) guarded; negative-payload tests for APIs.
- **pat-sensitive-data-exposure** — no secrets/PII in responses, logs, or error messages; correct error semantics (no stack leaks).
- **pat-auth-session** — token expiry/refresh/rotation correct; logout invalidates session; no auth bypass on deep links.
- **pat-rate-limiting** — abuse-prone endpoints rate-limited; verify within authorized scope only.
