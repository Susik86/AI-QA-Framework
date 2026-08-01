# Contributing to AI-QA-Framework

Thank you for your interest. This framework is designed to be extended **without modifying the core** — most
contributions are additive (a new skill, adapter, template, or knowledge entry) via a defined extension point.

## Ground rules (from the framework's own governance)
- **Client-agnostic core.** Never add client, domain, or regulated logic to the framework core. Anything
  client-specific belongs in `clients/<name>/`. If something seems to require a core change, generalize it
  through an extension point instead (see `docs/EXTENDING.md`).
- **Evidence-driven & human-governed.** Contributions must honor `CLAUDE.md`: classify claims
  (Observed/Evidence/Recommendation/Assumption/Unknown), report confidence, never fabricate, never
  auto-approve releases, gate outward/destructive actions behind human approval.
- **Consistency.** New skills follow `skills/_SKILL_TEMPLATE.md`; new templates realize the Standard Output
  Contract; new adapters implement `integrations/adapter-contract.md`.

## How to contribute
1. **Open an issue first** (Bug / Feature / Question — see `.github/ISSUE_TEMPLATE/`) to align on scope.
2. **Fork & branch** — `feature/<short-name>` or `fix/<short-name>`. Never commit to `main` directly.
3. **Make the change** additively:
   - New agent → `.claude/skills/qa-<name>/SKILL.md` (canonical contract) + prompt + optional
     `source_code/plugins/<name>/` + optional template + a workflow hook. Add a catalog row.
   - New adapter/vendor → `integrations/<system>.md` + `source_code/adapters/<system>/` + routing entry.
   - New template → `templates/<artifact>.md` (9-section contract) + reference it from the producing skill.
   - New knowledge category/entry → follow `knowledge/entry-schema.md`; register in `retrieval-rules.md`.
4. **Keep it versioned** — bump the artifact's semver + Change Notes. MAJOR = breaking output/interface change.
5. **Update docs** — catalog/README/routing as applicable; ensure no dangling references.
6. **Open a Pull Request** using the PR template; describe scope, governance impact, and how you verified it.

## Quality checklist (self-verify before a PR)
- [ ] Additive via a defined extension point; core untouched.
- [ ] Client-agnostic; no client/vendor logic in the core.
- [ ] Honors governance (evidence classes, confidence, gates, never-approve/never-fabricate).
- [ ] Follows the canonical skill/template/adapter contract; versioned with Change Notes.
- [ ] No dangling references; catalog/routing/registration updated.
- [ ] Example/illustrative data only — no real client or secret data.

## Commit style
Clear, imperative messages (e.g. `Add Accessibility plugin agent`). Reference the issue. Keep PRs focused.

## Code of Conduct
Participation is governed by [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md).

## Security
Do not open public issues for vulnerabilities — see [`SECURITY.md`](SECURITY.md).
