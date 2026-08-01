# source_code/plugins/ — Plugin Host

## Purpose
The extension surface for future AI agents and capabilities. New agents plug in here **without modifying the
core** — this is how the framework grows for years without regressing existing behavior.

## Responsibilities
- Host drop-in agent modules that satisfy the framework's **agent contract** (see `skills/README.md`) and,
  where they touch external systems, the **adapter contract** (see `integrations/README.md`).
- Register plugin **workflow hooks** (pre/post-stage, on-gate, on-artifact) with the engine so a plugin can
  add or augment a workflow stage.
- Declare plugin **manifests** (id, provided capability, required MCPs, required project-context fields,
  config schema) validated at load time.

## Anatomy of a plugin
```
plugins/<agent>/
  manifest.(yaml|json)   # id, capability, required MCPs, context needs, config schema, hooks
  SKILL.md               # the agent (mirrors skills/ contract)  — or references skills/<agent>/
  prompt.md              # reasoning prompt (mirrors prompts/ contract)
  module/                # executable code (optional)
  template.md            # output template (optional)
  tests/                 # unit + contract tests
```

## Planned plugin agents (architecture already supports these)
Visual Testing · Accessibility · Security Testing · Performance Testing · API Contract · Test Data ·
Regression Optimization · Self-Healing · Release Prediction · Root-Cause Prediction.

## Extension points
Plugins compose with core agents via artifacts and hooks only — no core edits. A plugin can be enabled per
client in `clients/<name>/config/` without affecting other clients.

## Conventions
A plugin is inert until enabled in config. It obeys the same governance (evidence classing, confidence,
human gates) and never bypasses approval boundaries.
