# ADR 0001 — Markdown is the canonical source

**Status:** Accepted for the initial repository

## Context

The playbook is available in Markdown, Word and PDF. Updating all three manually would create competing source versions and difficult-to-review changes.

## Decision

Maintain a single editable master, `PLAYBOOK.md`. Track approved changes in Git. Publish Word and PDF as reviewed GitHub Release assets. Never manually edit a binary format to change the authoritative content.

## Alternatives considered

- Word as source: accessible to many readers, but poor semantic diffing and automated validation.
- Split every section/template into separate files immediately: more reusable, but adds navigation and sync burden before it provides value.

## Consequences

Review happens against Markdown diffs. Word/PDF generation remains a controlled publishing step; automation can be introduced in a later milestone after visual QA is established.
