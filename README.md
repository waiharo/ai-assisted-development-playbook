# AI-Assisted Software Development Playbook

A practical operating framework for building reliable software with AI coding agents.

AI agents write code quickly, but they can be confidently wrong. This playbook shows how to work with them like a careful new team member: agree what "done" looks like with real examples first, let the agent make one small change at a time, prove each change with tests, and keep a person in charge of anything risky. Everything important is written down, so the next session picks up where the last one stopped.

**Who it's for:** founders, product owners, non-technical builders, developers and small teams working with agents such as Claude Code, Codex or GitHub Copilot.

## Read it

- **The latest edition as PDF, Word or Markdown:** [v1.3 release](https://github.com/waiharo/ai-assisted-development-playbook/releases/tag/v1.3).
- **The source on GitHub:** [PLAYBOOK.md](PLAYBOOK.md). It's the single authoritative version.

## Where to start

1. **Section 1, "The one-page model":** the whole approach on one page: three roles, the nine-phase loop and four operating models (Try it, Keep it, Grow it, Scale it).
2. **Section 2, Non-negotiables:** the four rules that hold whatever the project's size or risk.
3. **Appendix B, Templates:** start with the starter set (README, AGENTS.md, STATUS, feature brief, acceptance scenario, PR summary, Definition of Done, agent prompts) and add the rest when their trigger occurs.
4. **Section 14, Glossary:** plain-language definitions for non-technical owners.

## What's inside

| Part | Contents |
| --- | --- |
| **Part I — Operating framework** | Principles and non-negotiables, operating models, repository design, layered context, the nine-phase workflow, example mapping, verification, autonomy and release, continuity, measuring |
| **Part II — Adoption guide** | A rollout plan, common failure modes, readiness and maturity scorecards, glossary |
| **Appendix A — Scaling to parallel work** | Issue lifecycle and claims, tracker outages, workflow rehearsals, coordination readiness |
| **Appendix B — Templates A–R** | Copy-ready files for repositories, specs, reviews, CI, maintenance and coordination |
| **Appendix C — Worked examples** | A tracked product handoff design case |

## Licence

© 2026 Kamau Waiharo.

- **The playbook and documentation** are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). You may share and adapt them, including commercially, as long as you give credit, link to the licence and say if you made changes.
- **The scripts and tests** (`scripts/`, `tests/`) are licensed under the [MIT License](LICENSE-CODE).

Suggested credit: *"AI-Assisted Software Development Playbook" by Kamau Waiharo, CC BY 4.0, https://github.com/waiharo/ai-assisted-development-playbook.*

## Attribution

The playbook draws on GitLab's AI-Assisted Development Playbook and on ideas from Dave Farley and an EXACT Coding interview; see its Sources and attribution section. Its worked examples are illustrative composites, not records of specific projects. This is an independent synthesis, not an official GitLab publication.

## Feedback and contributions

Issues and suggestions are welcome: open an issue to report an error, ask a question or propose an improvement. Pull requests are by invitation; see [CONTRIBUTING.md](CONTRIBUTING.md).

## For maintainers

This repository applies the playbook to itself. `PLAYBOOK.md` is the only editable source, every change goes through a reviewed pull request with passing checks, and Word and PDF editions are generated only for releases.

| Path | Purpose |
| --- | --- |
| `PLAYBOOK.md` | The only authoritative, editable source of the playbook |
| `CHANGELOG.md` | Edition history |
| `CONTRIBUTING.md` | Contribution stance, change workflow and versioning |
| `AGENTS.md` | Instructions and safe boundaries for AI agents editing this repo |
| `STATUS.md` | Current publication state and next actions |
| `docs/decisions/` | Decision records (ADRs) |
| `docs/plans/` | Scoped change plans and acceptance criteria |
| `docs/release-notes/` | Release notes and publication evidence |
| `docs/PUBLISHING.md` | How editions are tagged and released |
| `docs/roadmap.md` | Candidate improvements, not promises |
| `scripts/`, `tests/`, `.github/workflows/` | Structural validation, run in CI on every pull request |

Before opening a pull request, run:

```bash
python scripts/validate_playbook.py
python -m unittest discover -s tests -v
```
