# Repository status

**As of:** 2026-12-01 (Africa/Nairobi)

- **Canonical document:** `PLAYBOOK.md`, imported from the supplied v1.1 Markdown source.
- **Version history:** Separate v1.0 and v1.1 import commits are preserved in Git history. GitHub tags and Release publication are pending.
- **Validation:** Offline validation and repository test suite are part of the committed code and GitHub Actions configuration.
- **Release assets:** Original reviewed v1.1 PDF, Word and Markdown copied into the local Git-ignored `release-assets/v1.1/` staging directory.
- **GitHub status:** Private repository created under `waiharo`; source import being verified. GitHub Release remains pending.

## Next steps

1. Verify the GitHub `main` branch contains the approved v1.1 source and supporting files.
2. Confirm the GitHub Actions check runs successfully on `main`.
3. Create version tags and attach the reviewed release assets to the `v1.1` GitHub Release when release tooling is available.
4. Decide on licensing and later public visibility separately; do not assume public-release permission.

## Pending, not blocking for private repository setup

- Licensing decision (see `docs/decisions/0002-license-pending.md`).
- Automatic PDF/Word generation from Markdown and standalone copy-ready templates; both deferred to the roadmap.
