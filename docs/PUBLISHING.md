# Publishing the AI-Assisted Software Development Playbook

## Current state and source

The private repository is `waiharo/ai-assisted-development-playbook`. [v1.1](https://github.com/waiharo/ai-assisted-development-playbook/releases/tag/v1.1) is the latest verified published edition as of December 19, 2026; it contains Markdown, Word and PDF assets. The proposed v1.2 source is `PLAYBOOK.md` in the review branch. An edition change or PR merge does not create a tag or publish a release. Preserve the published history.

## Validate before publication

After owner approval and merge, check out the exact approved source revision. Run:

```bash
python scripts/validate_playbook.py
python -m unittest discover -s tests -v
```

Verify the same checks pass in GitHub Actions at the approved commit and that the source is unchanged. Generate the matching Markdown, Word and PDF in the ignored local release-assets directory from the canonical Markdown. Review version/date, headings, tables, code blocks, links, page breaks and rendering against the approved source. Use a documented conversion process and file hashes. Do not edit generated assets as independent sources.

## Create version tag and release (GitHub CLI)

Run on an authenticated machine with Git and GitHub CLI installed, after separate release authorization. Confirm actual repository identity, default branch, source revision, clean working tree, verified checks and current tag/release inventory.

```bash
git status --short
git remote -v
git log --oneline -- PLAYBOOK.md
gh release list --repo waiharo/ai-assisted-development-playbook
git tag --list
```

For v1.2, identify the exact approved source commit with `**Version:** 1.2`. Verify any existing tag and its target; do not overwrite, move or duplicate release tags. The commands below are examples to run only for a new approved release with reviewed assets at the supplied paths.

```bash
git tag -a v1.2 <verified-v1.2-source-commit-sha> -m "Playbook v1.2"
git push origin v1.2
gh release create v1.2 \
  /path/to/AI_Assisted_Software_Development_Playbook_v1.2.md \
  /path/to/AI_Assisted_Software_Development_Playbook_v1.2.pdf \
  /path/to/AI_Assisted_Software_Development_Playbook_v1.2.docx \
  --repo waiharo/ai-assisted-development-playbook \
  --title "AI-Assisted Software Development Playbook v1.2" \
  --notes-file docs/release-notes/v1.2.md --verify-tag
```

Use the actual approved release notes, matching assets, permissions and release policy for the version being published. Verify tag resolution, release URL, asset names/hashes and publication state directly in GitHub afterwards. Update the published pointers in README and STATUS, mark the changelog release date and reconcile the roadmap through reviewed changes. If a release operation returns an uncertain outcome, check the actual tag/release and assets before retrying. Keep prior tags and releases intact. A release in a private repo does not imply public publication or permission to reuse.

## Controls

- Never edit PDF/DOCX as competing sources or commit generated binaries.
- Review the canonical Markdown diff, validation results, URLs and citations.
- Preserve Git history; avoid force pushes or moving published version tags.
- Decide licensing and public visibility independently.
- Check actual branch rules and required CI where supported. Where enforcement is unavailable, document the approved manual policy and limitation. The playbook's AGENTS.md requires explicit authorization for merging, publication and settings changes.
