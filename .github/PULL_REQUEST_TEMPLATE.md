# Pull Request

## What & why
<Describe the change and the problem it solves. Link the issue: Closes #___>

## Type
- [ ] New skill/agent
- [ ] New MCP adapter/vendor
- [ ] New/updated template
- [ ] Knowledge entry/category
- [ ] Documentation
- [ ] Fix (bug / dangling reference / inconsistency)
- [ ] Other:

## Scope & extension point
<Which extension point (docs/EXTENDING.md) does this use? Confirm the framework core is untouched, or explain
why a core change is unavoidable.>

## Governance & principles checklist
- [ ] **Client-agnostic** — no client/domain/regulated logic in the core.
- [ ] **Governance honored** — evidence classes, confidence reporting, human-approval gates,
      never-approve-releases, never-fabricate.
- [ ] Follows the canonical **skill / template / adapter** contract.
- [ ] **Versioned** — artifact semver + Change Notes updated (MAJOR = breaking).
- [ ] **No dangling references** — catalog / routing / registration / docs updated.
- [ ] **No secrets or real client data** — examples are fictional; references only.

## How verified
<How did you check this works / is consistent? (e.g. link-check, reviewed against CLAUDE.md, dry-run a skill.)>

## Additional notes
<Screenshots, trade-offs, follow-ups, roadmap impact.>
