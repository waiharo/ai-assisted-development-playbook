# Contributing

This is a documentation-first repository. Contributions should improve practical correctness, clarity, inspectability or reuse.

## How to contribute

- **Issues and suggestions are welcome.** Open an issue to report an error, ask a question or propose an improvement. Say which section is affected and, if you can, give one concrete example.
- **Pull requests are by invitation.** The maintainer makes most changes, so the playbook stays consistent with its own review rules. If an issue leads to an invitation, follow the workflow below.
- **Licensing of contributions.** By contributing, you agree that documentation you contribute is licensed under [CC BY 4.0](LICENSE) and code under the [MIT License](LICENSE-CODE), the same terms as the rest of the repository.

The workflow below is how the maintainer and invited contributors propose changes.

## Proposed change workflow

1. Read the existing issue/PR or plan; resume actionable owned work first. Open an issue or write a short proposal describing the problem and desired outcome if no existing record covers it.
2. Identify which sections of `PLAYBOOK.md` are affected and give one concrete example if possible.
3. Create a branch such as `docs/improve-review-gates` or `fix/broken-reference`.
4. Edit the **canonical Markdown only**, preserving surrounding structure and citations.
5. Run the offline validation and tests:

   ```bash
   python scripts/validate_playbook.py
   python -m unittest discover -s tests -v
   ```

6. Open or update the linked PR using the provided template. Explain what changed, why, how it was verified at the current head and whether the change alters accepted principles. Record limitations, approvals needed and the next action.
7. Merge only with explicit authorization, current-head review and passing checks. Reconcile work records afterwards. Use separate approval for licensing, visibility and publication decisions.

## Editorial standards

- Prefer simple, direct language; expand unfamiliar acronyms on first use.
- Keep a single authoritative definition; cross-reference rather than duplicate where practical.
- Preserve source attribution and functional hyperlinks.
- Mark examples as illustrative and do not represent unsupported claims as verified findings.
- Prioritize clarity, small changes and proportionate ceremony over framework proliferation.
- Keep table formats the validator relies on. From v1.3, the operating models table needs a header row starting `| Model |` with "Move up when" and "Stay here if" columns, model rows starting `| 1 — `, and Scale it add-on rows starting `| 4a — `. See the comment in `scripts/validate_playbook.py` before reformatting it.

## Versioning

- Fix: Typo, clarification or broken link that does not materially change guidance.
- Minor: New or expanded sections, worked examples, or templates compatible with existing principles.
- Major: Substantial changes to the framework or document organization.
- Releases are deliberately approved and tagged; ordinary commits do not imply a publication.

## Release artifacts

PDF, DOCX and Markdown attachments are published with GitHub Releases, not maintained as duplicate editable sources in the repo. See `docs/PUBLISHING.md`.
