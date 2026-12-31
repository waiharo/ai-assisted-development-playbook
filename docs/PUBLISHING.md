# Publishing the AI-Assisted Software Development Playbook

## Current state and source

The repository is `waiharo/ai-assisted-development-playbook`. [v1.4](https://github.com/waiharo/ai-assisted-development-playbook/releases/tag/v1.4) is the latest verified published edition, published December 31, 2026 (Africa/Nairobi), with the three approved Markdown, Word and PDF assets. Its tag resolves to approved source commit `00aca45c7174d33b8af3d82ddf8e5975a1827355`; `PLAYBOOK.md` carries the December 31, 2026 source edition date. See [publication evidence and asset hashes](release-notes/v1.4.md). v1.1 to v1.3 remain intact. An edition change or PR merge does not create a tag or publish a release. Preserve the published history.

## Validate before publication

After owner approval and merge, check out the exact approved source revision. Run:

```bash
python scripts/validate_playbook.py
python -m unittest discover -s tests -v
```

Verify the same checks pass in GitHub Actions at the approved commit and that the source is unchanged. When preparing new assets, generate the matching Markdown, Word and PDF in the ignored local release-assets directory from the canonical Markdown. Review version/date, headings, tables, code blocks, links, page breaks and rendering against the approved source. Use a documented conversion process and file hashes. If approved assets are supplied, verify their manifest and canonical Markdown identity and publish those original bytes without regeneration. Do not edit generated assets as independent sources.

## Create version tag and release (GitHub CLI)

Run on an authenticated machine with Git and GitHub CLI installed, after separate release authorization. Confirm actual repository identity, default branch, source revision, clean working tree, verified checks and current tag/release inventory.

```bash
git status --short
git remote -v
git log --oneline -- PLAYBOOK.md
gh release list --repo waiharo/ai-assisted-development-playbook
git tag --list
```

The v1.2, v1.3 and v1.4 tags and releases already exist. Verify any existing tag and its peeled commit, release state, notes and downloaded assets; do not overwrite, move or duplicate release tags or attachments. If an existing release is incompatible or its outcome is uncertain, stop for review. The commands below document the v1.4 sequence; adapt the version and paths only for a new approved release. Skip creation for an existing verified tag or release.

```bash
git tag -a v1.4 <verified-v1.4-source-commit-sha> -m "Playbook v1.4"
git push origin v1.4
gh release create v1.4 \
  /path/to/AI_Assisted_Software_Development_Playbook_v1.4.md \
  /path/to/AI_Assisted_Software_Development_Playbook_v1.4.pdf \
  /path/to/AI_Assisted_Software_Development_Playbook_v1.4.docx \
  --repo waiharo/ai-assisted-development-playbook \
  --title "AI-Assisted Software Development Playbook v1.4" \
  --notes-file /path/to/approved-release-notes.md --verify-tag --draft
```

Before publishing, download all three draft attachments into a fresh directory with `gh release download`, verify their actual SHA-256 hashes against the approved manifest, and confirm exact tag resolution, notes, asset inventory and draft metadata. After successful verification, publish as latest stable:

```bash
gh release edit v1.4 --repo waiharo/ai-assisted-development-playbook --draft=false --latest
```

Use the actual approved release notes, matching assets, permissions and release policy for the version being published. Re-read live metadata and latest stable state, verify tag resolution, and download the published attachments into another fresh directory to compare actual hashes. Confirm the repository visibility is as intended and that prior tags and releases are preserved. Update the published pointers in README and STATUS, mark the changelog with the actual GitHub publication date in Africa/Nairobi (separate from the source edition date), and reconcile the roadmap through a reviewed PR. Verify CI on its actual head and leave it open until explicit merge approval. If a release operation returns an uncertain outcome, check the actual tag/release and assets before retrying. A release in a private repo does not imply public publication. Reuse is governed by the repository licences (CC BY 4.0 for documentation, MIT for code).

## Controls

- Never edit PDF/DOCX as competing sources or commit generated binaries.
- Review the canonical Markdown diff, validation results, URLs and citations.
- Preserve Git history; avoid force pushes or moving published version tags.
- Treat licensing and public visibility as separate owner decisions; the licences are recorded in ADR 0002.
- Check actual branch rules and required CI where supported. Where enforcement is unavailable, document the approved manual policy and limitation. The playbook's AGENTS.md requires explicit authorization for merging, publication and settings changes.
