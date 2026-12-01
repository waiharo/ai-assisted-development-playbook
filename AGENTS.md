# Instructions for AI coding and documentation agents

## Mission

Maintain a clear, well-sourced, practical playbook for AI-assisted software development. Avoid unnecessary process or complexity.

## Read first

1. `README.md`
2. `PLAYBOOK.md` (read only the relevant sections for a focused change)
3. `STATUS.md` and `CONTRIBUTING.md`
4. Related `docs/decisions/` and `CHANGELOG.md` entries

## Sources of truth

- **Canonical approved content:** `PLAYBOOK.md` on `main`.
- **Version history:** Git commits, `vX.Y` tags and `CHANGELOG.md`.
- **Generated publications:** reviewable release assets derived from an approved edition. Never edit generated PDFs or Word editions as the source.
- **Decision history:** `docs/decisions/`. Do not silently reverse accepted decisions.

## Workflow

1. State the proposed outcome, affected sections, evidence and acceptance criteria.
2. Use a small topic branch and preserve existing terminology, references, templates and formatting unless the change explicitly requires otherwise.
3. Make a narrow change; distinguish claims grounded in sources from new inferences.
4. Run `python scripts/validate_playbook.py` and `python -m unittest discover -s tests -v`.
5. Propose a PR with a readable diff, test results, source changes and unresolved questions.
6. Update `CHANGELOG.md` for a material versioned change and `STATUS.md` for a material project-state change.

## Safety and permissions

- Never silently alter or delete approved behavioral requirements, templates or citations.
- Never introduce credentials, secret tokens or private data.
- Do not publish a GitHub Release, change repository visibility, add a license, rewrite tags, alter protected branches, or merge a PR without explicit authorization.
- Keep source in Markdown. Do not commit PDF/DOCX binaries or historical duplicates as another canonical source.
- Do not weaken validation checks merely to obtain green results; explain and get review for contract/test changes.
- An instruction file is guidance, not a security boundary; use GitHub permissions and CI for enforcement.

## Completion evidence

A task is complete only when the changes are explained, required checks pass, the diff is reviewed, and any known limitations are stated. Do not claim remote publication unless verified.
