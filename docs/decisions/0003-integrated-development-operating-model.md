# ADR 0003 — Integrated development operating model

**Status:** Accepted in approved v1.2 source, merged through [PR #4](https://github.com/waiharo/ai-assisted-development-playbook/pull/4) on December 19, 2026

**Date:** 2026-12-19

**Amended by:** [ADR 0004](0004-plain-language-operating-models.md) (proposed). It renames the models and folds the adoption stages into them. Proportionate operating models remain the decision.

## Context

The playbook already establishes an AI-ready harness, example mapping, small-change discipline, independent evidence, risk-based autonomy and continuity. The Speaking Coach handoff design adds a need for persistent work ownership, multi-release scope, dependency tracking, resumable agent actions and recoverable project state. The current playbook repository's stale v1.1 publication pointers also illustrate the cost of duplicate or unreconciled state.

## Options considered

- Keep a repository-only workflow for every project. Minimal setup; manual task/status reconstruction grows as work and dependencies increase.
- Require GitHub Issues and Projects for every project. Consistent visibility; disproportionate administration for experiments and less portability.
- Offer proportionate operating models with an integrated hybrid reference. Versioned specifications and evidence remain portable; a chosen tracker owns execution coordination when justified.

## Decision

Adopt the third option. Add Coordinate to the existing operating capabilities, preserve the nine phases and four maturity dimensions, and define a separate process adoption roadmap. Treat GitHub as a reference, not a mandatory platform. Use one work record and an explicit recorded authority policy. Start with one active operator, current-head verification and independent review; increase automation or parallelism only when measured benefit, maturity and recovery justify it.

## Consequences

A mature product gains clearer task continuity, ownership and release traceability with modest tracking effort. Small projects can retain local status. Multiple tools require permissions and safe reconciliation; keep publication and production authorization separate. The new guidance is a design synthesis and needs live pilot evidence. Canonical Markdown and existing publication/visibility decisions remain unchanged.

## Revisit when

Compare tracking overhead, recovery and handoff outcomes, duplicate effort and actual release verification in real projects. Reassess the minimum controls and adoption stage as project risk or workload changes.
