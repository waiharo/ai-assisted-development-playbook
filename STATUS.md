# Repository status

**As of:** 2026-12-31 (Africa/Nairobi)

- **Canonical document in this tree:** `PLAYBOOK.md` on the default branch, holding the approved v1.3 source edition dated December 30, 2026 (a minor edition per [ADR 0004](docs/decisions/0004-plain-language-operating-models.md)). The authoritative approved source is the default branch.
- **Latest verified published edition:** [v1.3](https://github.com/waiharo/ai-assisted-development-playbook/releases/tag/v1.3), published December 30, 2026 at 21:13:37 Africa/Nairobi as the latest stable release in the private repository. v1.1, v1.2 and historical tags remain intact.
- **Release source:** annotated tag `v1.3` (object `f93fd1928edf91e808cc0c9f19daad14f00e947e`) resolves to approved commit `49b4d8c7630d117e5ebae03b7b9cdd235353b0bd`. The [simplification plan](docs/plans/simplification-proposal.md) records the approved scope and acceptance criteria.
- **Release assets:** the three owner-approved Markdown, Word and PDF files were uploaded without regeneration. Fresh downloads before and after publication matched the approved SHA-256 manifest; see [publication evidence](docs/release-notes/v1.3.md).
- **Publication records:** v1.2 was reconciled through [PR #5](https://github.com/waiharo/ai-assisted-development-playbook/pull/5) and v1.3 through [PR #13](https://github.com/waiharo/ai-assisted-development-playbook/pull/13).
- **Unreleased changes:** source changes merged since v1.3 are listed under *Unreleased* in [CHANGELOG.md](CHANGELOG.md); merging does not publish them.
- **Licence:** CC BY 4.0 for documentation and MIT for code, per [ADR 0002](docs/decisions/0002-license-pending.md).
- **Harness maintenance:** cadence and owner are recorded in [AGENTS.md](AGENTS.md#maintenance). Last harness review: none recorded. First review proposed for January 2027, filed at `docs/reviews/2027-01.md`.

## Next actions

1. Owner: make the repository public, then turn on a branch rule for `main` requiring the `validate` check, plus secret scanning and push protection.
2. After that, verify the live settings and update the branch-protection note below and in the release notes.
3. Run the first monthly harness review (Template N) and record its date here.

GitHub returned HTTP 403 for ruleset and branch-protection inspection because these controls require a plan upgrade for this private repository. Explicit approval and current-head review remain the manual policy; remote enforcement was not verified.

Public visibility is a separate owner decision. Automatic publication and standalone generated templates remain future candidates. See [the roadmap](docs/roadmap.md) and [publishing guide](docs/PUBLISHING.md).
