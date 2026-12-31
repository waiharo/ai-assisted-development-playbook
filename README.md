# AI-Assisted Software Development Playbook

A playbook for building software with AI coding agents and checking their work.

AI agents write code quickly, but the code can be wrong even when the agent reports success. This playbook sets out a way of working that catches those errors. Before the agent writes any code, the owner and the agent agree what "done" means, using real examples. The agent then makes one small change at a time. Tests prove that each change works. A person approves every risky step. The agent records decisions and progress in files in the repository, so a new session can continue the work.

The playbook is for founders, product owners, non-technical builders, developers and small teams who work with agents such as Claude Code, Codex or GitHub Copilot.

## Read it

- Download the latest edition as PDF, Word or Markdown from the [v1.4 release](https://github.com/waiharo/ai-assisted-development-playbook/releases/tag/v1.4).
- Read the source, [PLAYBOOK.md](PLAYBOOK.md). The maintainer builds the release downloads from it.

## Where to start

1. Section 1, "The one-page model", lists the six capabilities a reliable process needs and the four operating models. The models are Try it, Keep it, Grow it and Scale it.
2. The Non-negotiables box in Section 2 has the four rules that apply to every project, whatever its size or risk.
3. Appendix B has 18 templates. Start with the starter set of eight: README, AGENTS.md, STATUS, feature brief, acceptance scenario, pull request summary, Definition of Done and agent prompts. Appendix B says when to add each of the other ten.
4. Section 14 is a glossary for non-technical project owners.

## What's inside

| Part | Contents |
| --- | --- |
| Part I, the operating framework | Principles and non-negotiables, operating models, repository structure, agent instructions, the nine-phase development workflow, example mapping, verification, agent permissions and release, the learning system, and measuring progress |
| Part II, the adoption guide | An adoption plan for a new project, common failure modes and their fixes, a ten-question readiness score, and the glossary |
| Appendix A, scaling to parallel work | How agents claim issues and choose tasks, what to do when the issue tracker is down, and acceptance scenarios for the workflow itself |
| Appendix B, templates | Templates A to R for repositories, specifications, reviews, automated checks, maintenance and coordination |
| Appendix C, worked examples | A design case for handing off a tracked product |

## Licence

© 2026 Kamau Waiharo.

The playbook and the other documentation are licensed under [CC BY 4.0](LICENSE), the Creative Commons Attribution 4.0 International licence. You may share and adapt them, including for commercial use, if you give credit, link to the licence and say what you changed.

The scripts in `scripts/` and the tests in `tests/` are licensed under the [MIT License](LICENSE-CODE).

Suggested credit: *"AI-Assisted Software Development Playbook" by Kamau Waiharo, CC BY 4.0, https://github.com/waiharo/ai-assisted-development-playbook.*

## Attribution

The playbook uses ideas from GitLab's AI-Assisted Development Playbook, from Dave Farley and from an EXACT Coding interview. Its Sources and attribution section lists them. The worked examples are illustrations and do not describe specific real projects. The playbook is an independent work and is not an official GitLab publication.

## Feedback and contributions

Issues and suggestions are welcome. Open an issue to report an error or propose a change. Pull requests are by invitation. [CONTRIBUTING.md](CONTRIBUTING.md) explains the process.

## For maintainers

This repository follows the playbook. `PLAYBOOK.md` is the only file to edit for playbook content. Every change goes through a reviewed pull request, and the automated checks must pass. The maintainer builds the Word and PDF editions only for a release.

| Path | Purpose |
| --- | --- |
| `PLAYBOOK.md` | The source of the playbook |
| `CHANGELOG.md` | The history of each edition |
| `CONTRIBUTING.md` | How to contribute, the change workflow and the versioning rules |
| `AGENTS.md` | Rules for AI agents that edit this repository |
| `STATUS.md` | The current publication state and next actions |
| `docs/decisions/` | Decision records |
| `docs/plans/` | Change plans and their acceptance criteria |
| `docs/release-notes/` | Release notes and the evidence for each publication |
| `docs/PUBLISHING.md` | How the maintainer tags and releases an edition |
| `docs/roadmap.md` | Possible improvements, with no commitment to deliver them |
| `scripts/`, `tests/`, `.github/workflows/` | Checks that the playbook's required sections and templates are present. GitHub Actions runs them on every pull request. |

Before you open a pull request, run these two commands:

```bash
python scripts/validate_playbook.py
python -m unittest discover -s tests -v
```
