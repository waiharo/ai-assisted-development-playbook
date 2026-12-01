# Publishing the AI-Assisted Software Development Playbook

## Current state

The private GitHub repository is `waiharo/ai-assisted-development-playbook`. The canonical v1.1 source is `PLAYBOOK.md`. The repository's Git history includes separate v1.0 and v1.1 import commits. Tags and a GitHub Release are **not** created by adding files to GitHub.

## Validate before publication

```bash
python scripts/validate_playbook.py
python -m unittest discover -s tests -v
```

Verify the same checks pass in GitHub Actions, the source document is unchanged, and release assets agree with the approved Markdown.

## Create version tags and release (GitHub CLI)

Run on an authenticated machine with Git and GitHub CLI installed:

```bash
gh auth login
git clone https://github.com/waiharo/ai-assisted-development-playbook.git
cd ai-assisted-development-playbook
git log --oneline -- PLAYBOOK.md
```

Identify the *exact* v1.0 import commit from Git history. Verify its `PLAYBOOK.md` contains `**Version:** 1.0`, and verify the current v1.1 commit and source.

```bash
git tag -a v1.0 <verified-v1.0-commit-sha> -m "Playbook v1.0"
git tag -a v1.1 <verified-v1.1-source-commit-sha> -m "Playbook v1.1"
git push origin v1.0 v1.1
```

Do not guess commit hashes or move an existing tag. On the verified `v1.1` tag, publish a GitHub Release with the approved v1.1 Markdown, PDF and DOCX files and `docs/release-notes/v1.1.md`.

```bash
gh release create v1.1 \
  /path/to/AI_Assisted_Software_Development_Playbook_v1.1.md \
  /path/to/AI_Assisted_Software_Development_Playbook_v1.1.pdf \
  /path/to/AI_Assisted_Software_Development_Playbook_v1.1.docx \
  --title "AI-Assisted Software Development Playbook v1.1" \
  --notes-file docs/release-notes/v1.1.md --verify-tag
```

The command expects the reviewed files to exist at the given local paths. No public release or licensing change should be inferred from a private repository release.

## Controls

- Never edit PDF/DOCX as competing sources.
- Review the Markdown diff, validation results, URLs and citations.
- Preserve Git history; avoid force pushes and moving published version tags.
- Decide on licensing and public visibility separately.
- Configure branch protection and required CI checks in GitHub settings where available.
