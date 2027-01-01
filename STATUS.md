# Repository status

**As of:** 2027-01-01 (Africa/Nairobi)

- **Canonical document in this tree:** `PLAYBOOK.md` on the default branch, holding the approved v1.4 source edition dated December 31, 2026, prepared through [PR #21](https://github.com/waiharo/ai-assisted-development-playbook/pull/21). The authoritative approved source is the default branch.
- **Latest verified published edition:** [v1.4](https://github.com/waiharo/ai-assisted-development-playbook/releases/tag/v1.4), published December 31, 2026 at 21:54:15 Africa/Nairobi as the latest stable release. v1.1, v1.2, v1.3 and historical tags remain intact.
- **Release source:** annotated tag `v1.4` (object `2a0bd2ed1a1e6d60f98b1daf9d0ee2414bd981e7`) resolves to approved commit `00aca45c7174d33b8af3d82ddf8e5975a1827355`.
- **Release assets:** the three owner-approved Markdown, Word and PDF files were uploaded without regeneration. Fresh downloads before and after publication matched the approved SHA-256 manifest; see [publication evidence](docs/release-notes/v1.4.md).
- **Publication records:** v1.2 was reconciled through [PR #5](https://github.com/waiharo/ai-assisted-development-playbook/pull/5), v1.3 through [PR #13](https://github.com/waiharo/ai-assisted-development-playbook/pull/13) and v1.4 through [PR #22](https://github.com/waiharo/ai-assisted-development-playbook/pull/22).
- **Unreleased changes:** none yet. Source changes merged after v1.4 are listed under *Unreleased* in [CHANGELOG.md](CHANGELOG.md); merging does not publish them.
- **Licence:** CC BY 4.0 for documentation and MIT for code, per [ADR 0002](docs/decisions/0002-license-pending.md). GitHub detects the CC BY 4.0 licence from `LICENSE`.
- **Visibility:** public. The release pages and downloads are readable without signing in.
- **Harness maintenance:** cadence and owner are recorded in [AGENTS.md](AGENTS.md#maintenance). Last harness review: none recorded. First review proposed for January 2027, filed at `docs/reviews/2027-01.md`.

## Repository controls

Verified from the live settings on January 1, 2027:

- **Ruleset "Protect main"** (active, default branch): the `validate` check from GitHub Actions must pass before a change lands, branches need not be up to date first, and force pushes and deletion are blocked. No approving review is required, because the owner is the only maintainer. Repository admins may bypass the ruleset; bypasses are logged.
- **Ruleset "Protect release tags"** (active, `v*` tags): existing release tags cannot be moved, force-updated or deleted. New tags can still be created. Repository admins may bypass the ruleset.
- **Secret scanning** and **push protection** are enabled.

Explicit owner approval and current-head review remain the policy for merges and releases. The rulesets enforce the check and the history rules; they do not grant approval.

## Next actions

1. Run the first monthly harness review (Template N) and record its date here.
2. Scope future improvements separately through the roadmap and linked work records.

Automatic publication and standalone generated templates remain future candidates. See [the roadmap](docs/roadmap.md) and [publishing guide](docs/PUBLISHING.md).
