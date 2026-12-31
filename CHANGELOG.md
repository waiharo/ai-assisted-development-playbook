# Changelog

This file records approved **document editions**, not every repository maintenance commit. Historical document dates are preserved from the supplied playbooks; Git commit timestamps reflect the later import.

## [Unreleased]

No changes yet.

## [1.4] - 2026-12-31

Approved source edition dated 2026-12-31. Published privately on 2026-12-31 (Africa/Nairobi) with verified Markdown, Word and PDF assets; see the [publication evidence](docs/release-notes/v1.4.md). Classification: minor (expanded sections and Templates I and N; no rule removed).

- The edition label becomes v1.4, dated December 31, 2026, with a "What changed in v1.4" summary and a version history row. The validator now accepts only the v1.4 label; the structural checks are unchanged.

- Punctuation pass (unslop option A), with no rule changes: prose em dashes, en-dash ranges, prose arrows, curly quotes, mid-sentence colons and asides in parentheses rewritten as plain sentences; prose bold labels end in a period. Section 6 is retitled "Turning example maps into executable specifications". Validator-checked headings and rows, diagrams, glossary entries and template field labels are unchanged.
- Licensing: the playbook and documentation are licensed under CC BY 4.0 and the scripts and tests under the MIT License (© 2026 Kamau Waiharo), per ADR 0002. The playbook front matter states the licence.
- Sources and attribution: the two interview transcripts are replaced by plain attribution to Dave Farley's talks and interviews and an EXACT Coding interview; the private project references are replaced by a note that the worked examples are illustrative composites.
- Appendix C's worked example becomes a generic tracked product handoff (a planned learning app), keeping the same decisions and evidence levels. The validator and its test require the new heading.
- Section 5 clarifies what test-first means here: acceptance tests from approved examples at the level of observable behavior, scaled to risk; interfaces shaped around real callers and tested through public boundaries, without indirection added only for testability.
- Section 8's release sequence adds that rollback must stay possible: keep the previous version deployable, and its data compatible, until the new one is proven.
- Section 9's maintenance cadence extends the after-incident check to hard-to-find bugs.
- Non-negotiables: the three rules about false sources of permission (instructions, checks, scores and labels) are merged into one rule, "Only an explicit decision by the right person grants authority", with each case kept as a sub-point. The box now has four rules; no rule is removed. Section 8's reference is renumbered.
- Section 9 adds "Keep an index of lessons, not a second copy": link each promoted lesson to its cause, list it in the harness review, and label lesson PRs where a tracker is used.
- Template N gains a "Lessons promoted since last review" table.
- Section 9's maintenance text replaces a stale reference to adoption stages with the Scale it add-on 4a.
- Section 9 adds refactoring recommendations to the monthly review: at most three candidates chosen by evidence of pain, each becoming its own planned change, with characterization tests first where tests are missing. Template N gains a "Refactoring candidates" table.
- Section 12 adds the failure mode "Refactor bundled with a behavior change", with its fix.
- Template I (Definition of Done) adds two refactoring checks: stay within the slice and change no behavior, and keep refactor commits separate from behavior changes (separate commits in the same PR is fine), with larger or preparatory restructuring in its own planned PR.

## [1.3] - 2026-12-30

Approved source edition dated 2026-12-30. Published privately on 2026-12-30 (Africa/Nairobi) with verified Markdown, Word and PDF assets; see the [publication evidence](docs/release-notes/v1.3.md). Classification: minor, per [ADR 0004](docs/decisions/0004-plain-language-operating-models.md) (no rule removed; content only moves or is renamed).

- Section 9 now says to record the maintenance cadence, owner, review location, last review and next due date in the repository rather than relying on memory.
- Template B (`AGENTS.md`) gains a Maintenance section; Template C (`STATUS.md`) records the last and next harness review; Template N records where it is filed and when the next review is due.

Simplification, P3 ([plan](docs/plans/simplification-proposal.md)):

- Section 2 adds a **Non-negotiables** box that states six rules once; three restatements elsewhere now point to it.
- The one-page model's operating loop uses the nine phase names from Section 5; the six capabilities are framed as a gap checklist.
- The five mental models are folded into "Two reinforcing loops", keeping each idea.
- Section 4 merges the two context tables into one; the permission progression moves to Section 8's default safeguards.
- Section 7's merge-control verification and Section 8's delegation table are condensed without dropping a requirement.
- The four-week sprint becomes the adoption plan's proof checklist.
- Template B is trimmed; every safeguard and section is kept.

Restructure, P4:

- The edition label becomes v1.3. The document is now Part I (operating framework), Part II (adoption guide), Appendix A (scaling to parallel work), Appendix B (templates A–R, with a starter set and add-later triggers) and Appendix C (worked examples).
- The four operating models are renamed Try it, Keep it, Grow it and Scale it, keeping their numbers and old names in brackets. The six-stage development roadmap is folded in: stages 1–3 become each model's set-up, and stages 4–6 become the Scale it add-ons 4a–4c. Each model has "move up when" and "stay here if" columns; the old trade-offs are kept in the text below the table.
- Appendix A receives the information-ownership table, the work-management scaling table, the issue lifecycle and claim rules, tracker outage and reconciliation (now its own heading), workflow acceptance scenarios and the coordination readiness questions. The core keeps short pointers and the "resume your own work first" rule.
- The readiness scorecard gains a Coordination row, scored separately from the 20 points. GitLab's working styles move to Sources. Template O's adoption roadmap becomes an operating model plan.
- The validator retires the transitional v1.2 contract and checks v1.3 only.

## [1.2] - 2026-12-23

Approved source edition dated 2026-12-19. Published privately on 2026-12-23 (Africa/Nairobi) with verified Markdown, Word and PDF assets; see the [publication evidence](docs/release-notes/v1.2.md).

- Added a sixth coordination capability, four proportionate development operating models and explicit information ownership.
- Expanded issue lifecycle, dependency and claim handling, session continuity and remote recovery, merge/release controls and workflow acceptance evidence.
- Added a separate six-stage development process roadmap, coordination-readiness questions and a worked Speaking Coach handoff design case.
- Retained the v1.1 foundations, nine phases, four maturity dimensions and Templates A–N; extended selected templates and added O–R.
- Reconciled the verified v1.1 release pointers and updated the repository's structural validation for the edition.

## [1.1] - 2026-12-01

- Added an agent harness framework: context, enforceable constraints and maintenance.
- Expanded context management, characterization tests, golden fixtures and minimum CI gates.
- Added independent adversarial review, maturity assessment, agent roles and maintenance practices.
- Added copy-ready templates K–N; retained templates A–J.
- Preserved example mapping, acceptance-test-first development and risk-based autonomy.

## [1.0] - 2026-11 (source document states month only)

- Initial playbook covering operating principles, repository architecture, nine-phase workflow, verification, autonomy, handoffs, runbooks and templates A–J.

[1.4]: https://github.com/waiharo/ai-assisted-development-playbook/releases/tag/v1.4
[1.3]: https://github.com/waiharo/ai-assisted-development-playbook/releases/tag/v1.3
[1.2]: https://github.com/waiharo/ai-assisted-development-playbook/releases/tag/v1.2
[1.1]: https://github.com/waiharo/ai-assisted-development-playbook/compare/v1.0...v1.1
[1.0]: https://github.com/waiharo/ai-assisted-development-playbook/tree/v1.0
