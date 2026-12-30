# AI-Assisted Software Development Playbook

A practical operating framework for building reliable, scalable software with AI coding agents.

**Canonical source edition:** v1.3 (December 30, 2026), not yet published. **Canonical source:** [PLAYBOOK.md](PLAYBOOK.md).

**Latest verified published edition:** [v1.2 (December 23, 2026)](https://github.com/waiharo/ai-assisted-development-playbook/releases/tag/v1.2), with approved Markdown, Word and PDF assets. The source edition date remains December 19, 2026. Source edits on a topic branch or a merge do not publish a new release.

## Start here

1. Read [PLAYBOOK.md](PLAYBOOK.md), which contains the full framework, principles and non-negotiables, examples, checklists and Templates A–R.
2. Use Appendix B of the playbook for copy-ready templates (a starter set and an add-later set). They intentionally live in the master document until standalone templates have been reviewed for a future edition.
3. Review [CHANGELOG.md](CHANGELOG.md) for edition changes, [docs/roadmap.md](docs/roadmap.md) for candidate improvements and the [v1.3 simplification plan](docs/plans/simplification-proposal.md).
4. For changes, follow [CONTRIBUTING.md](CONTRIBUTING.md) and the guardrails in [AGENTS.md](AGENTS.md).

## Repository map

| Path | Purpose |
| --- | --- |
| `PLAYBOOK.md` | **Only authoritative, editable master** of the playbook |
| `CHANGELOG.md` | Human-readable version history |
| `AGENTS.md` | AI-agent editing instructions and safe boundaries |
| `CONTRIBUTING.md` | Small-change, review and release workflow |
| `STATUS.md` | Current publication state and immediate next actions |
| `docs/decisions/` | Why key editorial and repository decisions were taken |
| `docs/roadmap.md` | Future improvements, not promises |
| `docs/release-notes/` | Release summaries (draft until approved) |
| `docs/plans/` | Scoped change plans and acceptance criteria; active progress lives in the linked PR or issue |
| `scripts/` | Offline validation and release helpers |
| `tests/` | Structural checks against the approved content |
| `.github/workflows/` | Continuous integration validation |
| `release-assets/` | **Local-only, Git-ignored** PDF, Word and Markdown release attachments |

## Version control and releases

- `main` contains the approved current edition. Proposed changes should use a topic branch and pull request.
- The history includes distinct import commits for v1.0 and v1.1. The v1.2 GitHub Release is published with verified Markdown, Word and PDF assets; v1.1 remains intact. See the [v1.2 publication evidence](docs/release-notes/v1.2.md). Verify future tags and releases directly before updating pointers.
- Only `PLAYBOOK.md` is edited. PDF and Word are release artifacts and should not be committed as competing sources.
- A GitHub Release should link to its matching tag and attach reviewed Markdown, PDF and Word editions.
- Run `python scripts/validate_playbook.py` and `python -m unittest discover -s tests -v` before opening a PR.
- See [docs/PUBLISHING.md](docs/PUBLISHING.md) for creation, tagging and release publication instructions.

## Licensing and attribution

**No public reuse license has been selected.** Until a license is approved, no permission to reuse beyond applicable law should be assumed. See [docs/decisions/0002-license-pending.md](docs/decisions/0002-license-pending.md).

The playbook includes attributions to GitLab's AI-assisted development handbook, the Dave Farley and EXACT Coding interviews supplied for the research, the `n8n-job-monitor` case study and the Speaking Coach handoff design case. This is an independent synthesis, not an official GitLab publication.
