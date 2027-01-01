# Roadmap

The current goal is to publish and maintain one reviewed, practical playbook. Use this page for direction; issue/PR records own active work and review status.

## Verified publication

- [x] Create private GitHub repository under `waiharo`.
- [x] Import verified v1.0 and v1.1 source revisions.
- [x] Verify the GitHub Actions validation on `main` for v1.1.
- [x] Publish [v1.1 GitHub Release](https://github.com/waiharo/ai-assisted-development-playbook/releases/tag/v1.1) with reviewed Markdown, Word and PDF attachments.
- [x] Publish [v1.2 GitHub Release](https://github.com/waiharo/ai-assisted-development-playbook/releases/tag/v1.2) on December 23, 2026 (Africa/Nairobi), with all three approved assets verified by downloaded SHA-256 hashes and v1.1 preserved.
- [x] Choose licences: CC BY 4.0 for documentation, MIT for code ([ADR 0002](decisions/0002-license-pending.md)).
- [x] Make the repository public (owner), and turn on a `main` ruleset requiring the `validate` check, a release-tag ruleset, secret scanning and push protection (see [STATUS](../STATUS.md#repository-controls)).
- [x] Publish [v1.3 GitHub Release](https://github.com/waiharo/ai-assisted-development-playbook/releases/tag/v1.3) on December 30, 2026 (Africa/Nairobi), with all three approved assets verified by downloaded SHA-256 hashes and v1.1 and v1.2 preserved.
- [x] Publish [v1.4 GitHub Release](https://github.com/waiharo/ai-assisted-development-playbook/releases/tag/v1.4) on December 31, 2026 (Africa/Nairobi), with all three approved assets verified by downloaded SHA-256 hashes and v1.1 to v1.3 preserved.

## v1.2 delivered scope

The approved v1.2 edition adds the integrated development operating model while keeping the existing principles and safety controls. [PR #4](https://github.com/waiharo/ai-assisted-development-playbook/pull/4) merged the source; publication followed separate owner approval. See the [implementation plan](plans/v1.2-hybrid-development.md) for historical scope and acceptance criteria and the [release evidence](release-notes/v1.2.md) for verified publication. The playbook's six development process adoption stages remain separate from this product roadmap; live pilot evidence remains future work.

## v1.3 delivered scope

The approved v1.3 edition simplifies the core without removing rules: plain-language operating models that absorb the six-stage roadmap, a Non-negotiables box, and coordination detail, templates and the Speaking Coach case moved to Appendices A–C. Scope and decisions: [simplification plan](plans/simplification-proposal.md) and [ADR 0004](decisions/0004-plain-language-operating-models.md). Publication followed separate owner approval; see the [release evidence](release-notes/v1.3.md) for verified publication.

## v1.4 delivered scope

The approved v1.4 edition adds the CC BY 4.0 licence, a plainer punctuation style, clearer test-first and rollback guidance, four merged Non-negotiables, a lessons index and evidence-based refactoring candidates in the monthly review, refactoring checks in the Definition of Done and a generic worked example in Appendix C. No rule is removed. Publication followed separate owner approval; see the [release evidence](release-notes/v1.4.md) for verified publication.

## Candidate improvements

- Extract Templates A–R as independently usable files **only if their contents remain linked to the master**.
- Pilot the four operating models (Try it, Keep it, Grow it, Scale it) with real maintained projects; gather evidence of handoff quality and tracking overhead before refining guidance.
- Add verified worked examples of n8n workflows, Python scripts, skills and web applications.
- Automate PDF and Word generation with visual QA and version-consistency checks.
- Create a small starter repository or preset for each justified development model without unnecessary folders.
- Evaluate source-link integrity checks, instruction/decision drift and reliable coordination automation based on observed needs.
- Pilot the "stay here if" and "move up when" guidance, especially for the Scale it add-ons 4a–4c, before refining it.
- Consider a follow-up trim toward the plan's ~8,500-word core target, without rewording rules.

No candidate improvement is an approved requirement until it has scope and acceptance criteria. Do not equate the playbook edition number with a project's operating model.
