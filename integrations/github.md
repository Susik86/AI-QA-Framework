# Adapter: GitHub

- **Capability:** `code` (repository, pull requests, review, change-impact) — system of record for code & change
- **Vendor(s):** GitHub (swappable: GitLab, Bitbucket, Azure Repos)
- **Used by:** Git Impact Analysis (primary), Automation Engineer (commit flows), Bug Reporting (link change/owner), Crash/Proxy (correlate to change)

## Operations
| op | kind | governed | inputs → returns |
|----|------|----------|------------------|
| `code.getDiff` | read | no | PR#/SHA range → changed files + hunks |
| `code.getPR` | read | no | PR# → title, description, files, checks, reviews |
| `code.listCommits` | read | no | range/branch → commits |
| `code.blame` | read | no | path + line → last-change/owner (for crash frame attribution) |
| `code.getFile` | read | no | path@ref → file contents (verify a symbol still exists) |
| `code.comment` | **write** | **yes** | PR# + body → comment |
| `code.setStatus` | **write** | **yes** | SHA + check state → status |
| `code.commit` / `code.openPR` | **write** | **yes** | branch + changes → commit/PR (e.g. automation suite) |

## Client config
`repo(s)` (org/repo) · `default_branch` · `auth_ref` · PR/branch conventions · optional path→module/owner map.

## Health check
`code.getPR` on a recent PR (or `listCommits` bounded) → confirms repo access + auth.

## Degradation (unavailable)
If GitHub is down, analyze a **provided raw diff**; if none is provided, change-impact is a **blocker** —
report it, never invent the change. Missing module/owner map → path-based inference at **Low confidence**.

## Governance & redaction
Comments, checks, commits, PRs, merges/pushes are **governed** (human-approved). Never push to a default
branch without approval; branch first. Redact any secrets found in diffs from reports.

## Vendor swap
GitLab/Bitbucket implement the same ops → Git Impact & Automation unchanged.
