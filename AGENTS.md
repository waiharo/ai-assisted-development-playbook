# Instructions for AI coding and documentation agents

## Mission

Maintain a clear, well-sourced, practical playbook for AI-assisted software development. Avoid unnecessary process or complexity.

## Read first

1. `README.md`
2. `PLAYBOOK.md` (read only the relevant sections for a focused change)
3. `STATUS.md` and `CONTRIBUTING.md`
4. Related `docs/decisions/`, `docs/plans/`, `CHANGELOG.md` entries and the current issue or PR if one exists

## Sources of truth

- **Canonical approved content:** `PLAYBOOK.md` on `main`.
- **Version history:** Git commits, `vX.Y` tags and `CHANGELOG.md`.
- **Generated publications:** reviewable release assets derived from an approved edition. Never edit generated PDFs or Word editions as the source.
- **Decision history:** `docs/decisions/`. Do not silently reverse accepted decisions.
- **Work records:** linked GitHub Issues/PRs where used. Keep scope in the approved plan and current work status in its issue/PR; do not duplicate a live backlog in STATUS.md. Use a temporary ignored note for unresolved remote actions during outages.

## Workflow

1. Inspect current branch, uncommitted changes, relevant issue/PR, ownership, scope and recent evidence. Resume any actionable owned work and preserve existing edits. State the proposed outcome, affected sections, evidence and acceptance criteria.
2. Use a small topic branch and preserve existing terminology, references, templates and formatting unless the change explicitly requires otherwise.
3. Make a narrow change; distinguish claims grounded in sources from new inferences.
4. Run `python scripts/validate_playbook.py` and `python -m unittest discover -s tests -v`.
5. Open or update the linked PR with a readable diff, current-head test results, source changes and unresolved questions. Routine authorized documentation, test and issue updates can proceed without a new product decision.
6. Update `CHANGELOG.md` for a material versioned change and `STATUS.md` for a material pointer or publication-state change. Checkpoint next actions in the existing issue/PR. Reconcile live records on access recovery; do not retry an uncertain write before reading its outcome.

## Safety and permissions

- Never silently alter or delete approved behavioral requirements, templates or citations.
- Never introduce credentials, secret tokens or private data.
- Do not publish a GitHub Release, change repository visibility, add a license, rewrite tags, alter protected branches, or merge a PR without explicit authorization.
- Keep source in Markdown. Do not commit PDF/DOCX binaries or historical duplicates as another canonical source.
- Do not weaken validation checks merely to obtain green results; explain and get review for contract/test changes. Do not treat an AI review or old check as approval of a new head.
- An instruction file is guidance, not a security boundary; use GitHub permissions and CI for enforcement.

## Completion evidence

A task is complete only when the changes are explained, required checks pass, the diff is reviewed, and any known limitations are stated. Do not claim remote publication unless verified.
