---
id: testing-standards/std-risk-based-prioritization
title: Allocate test depth by impact × likelihood, not uniformly
category: testing-standards
type: standard
scope: framework
tags: [strategy, risk, prioritization, coverage]
status: active
confidence: high
source: framework-standard
created: 2026-01-01
updated: 2026-01-01
sightings: 0
links: [testing-standards/std-negative-and-edge-first, testing-standards/std-coverage-vs-criteria]
---
## Fact
Test effort is allocated in proportion to risk (impact × likelihood). Uniform "test everything equally" is a
strategy failure.

## Why it matters (QA impact)
Finite QA effort must protect the highest-impact, most-likely-to-break areas. Flat plans simultaneously
under-test real risk and over-test the trivial, wasting effort and missing defects.

## How to apply
Build a risk register, rank items by score, and map depth (smoke → targeted → exhaustive) to rank. State
out-of-scope explicitly. Let history (failure-patterns) and change blast radius raise likelihood.

## Evidence
Framework methodology (`testing_strategy/risk-based-testing.md`); governance CLAUDE.md §4. This is the
canonical example entry referenced by `knowledge/entry-schema.md`.
