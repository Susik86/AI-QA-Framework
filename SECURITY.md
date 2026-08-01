# Security Policy

## Supported versions
| Version | Supported |
|---------|-----------|
| 1.0.x   | ✅ |
| < 1.0   | ❌ |

## Reporting a vulnerability
**Do not open a public issue for security vulnerabilities.** Instead, report privately via GitHub
Security Advisories ("Report a vulnerability") on the repository, or by contacting the maintainer directly.
Please include: affected component, reproduction steps, impact, and any suggested remediation. You can expect
an acknowledgement within a reasonable timeframe and coordinated disclosure once a fix is available.

## Secrets & data handling (framework principles)
This framework is built to be safe with credentials and data by design:
- **No secrets in the repository.** Credentials are referenced (secrets-manager / environment keys), never
  stored as values. Client configuration uses references only (see `clients/example-project/config/`).
- **Redaction.** Agents redact secrets/tokens/PII from reports, evidence, and the knowledge base
  (`CLAUDE.md` §16; adapter contracts in `integrations/`).
- **Least privilege & authorized scope.** Integrations request minimum access; security/performance testing
  is confined to the client's explicitly authorized scope — no destructive, DoS, or out-of-scope actions.
- **No production writes without approval.** Outward/destructive actions are human-gated.

## For users of this framework
- Never commit real credentials. Keep client folders private if they contain sensitive context.
- Rotate any secret that is accidentally exposed.
- Review `docs/GOVERNANCE.md` for the full human-approval and security model.
