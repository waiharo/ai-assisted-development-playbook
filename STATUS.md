# Repository status

**As of:** 2026-12-31 (Africa/Nairobi)

- **Canonical document in this tree:** `PLAYBOOK.md` on the default branch, holding the approved v1.4 source edition dated December 31, 2026, prepared through [PR #21](https://github.com/waiharo/ai-assisted-development-playbook/pull/21). The authoritative approved source is the default branch.
- **Latest verified published edition:** [v1.4](https://github.com/waiharo/ai-assisted-development-playbook/releases/tag/v1.4), published December 31, 2026 at 21:54:15 Africa/Nairobi as the latest stable release in the private repository. v1.1, v1.2, v1.3 and historical tags remain intact.
- **Release source:** annotated tag `v1.4` (object `2a0bd2ed1a1e6d60f98b1daf9d0ee2414bd981e7`) resolves to approved commit `00aca45c7174d33b8af3d82ddf8e5975a1827355`.
- **Release assets:** the three owner-approved Markdown, Word and PDF files were uploaded without regeneration. Fresh downloads before and after publication matched the approved SHA-256 manifest; see [publication evidence](docs/release-notes/v1.4.md).
- **Publication records:** v1.2 was reconciled through [PR #5](https://github.com/waiharo/ai-assisted-development-playbook/pull/5), v1.3 through [PR #13](https://github.com/waiharo/ai-assisted-development-playbook/pull/13) and v1.4 through the open publication reconciliation PR.
- **Unreleased changes:** none yet. Source changes merged after v1.4 are listed under *Unreleased* in [CHANGELOG.md](CHANGELOG.md); merging does not publish them.
- **Licence:** CC BY 4.0 for documentation and MIT for code, per [ADR 0002](docs/decisions/0002-license-pending.md).
- **Harness maintenance:** cadence and owner are recorded in [AGENTS.md](AGENTS.md#maintenance). Last harness review: none recorded. First review proposed for January 2027, filed at `docs/reviews/2027-01.md`.

## Next actions

1. Review the v1.4 publication reconciliation PR and its current-head checks; merge requires explicit owner approval.
2. Owner: make the repository public, then turn on a branch rule for `main` requiring the `validate` check, plus secret scanning and push protection.
3. After that, verify the live settings and update the branch-protection note below and in the release notes.
4. Run the first monthly harness review (Template N) and record its date here.

GitHub returned HTTP 403 for ruleset and branch-protection inspection because these controls require a plan upgrade for this private repository. Explicit approval and current-head review remain the manual policy; remote enforcement was not verified.

Public visibility is a separate owner decision. Automatic publication and standalone generated templates remain future candidates. See [the roadmap](docs/roadmap.md) and [publishing guide](docs/PUBLISHING.md).
