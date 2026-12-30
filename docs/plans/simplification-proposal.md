# Simplification proposal for the next edition

**Date:** December 30, 2026

**Status:** Proposed. Nothing in this plan is approved until the owner merges it. Merging approves the scope and acceptance criteria only; each work package still needs its own PR and approval.

**Target:** The next edition after v1.2. Moving roughly a third of the content into appendices is a change to document organization, which `CONTRIBUTING.md` classes as a **major** change (v2.0). The owner decides the version number (see Decision D3).

**Baseline:** Approved v1.2 source edition on `main`, commit `7331ac540cc8ebadc5627c00691c7ce76bddfd38`.

**Motivation:** A line-by-line review of v1.2 found the ideas sound but the document heavier than it needs to be. Most of the extra weight comes from overlapping frameworks, repeated rules, and coordination guidance for parallel work sitting in the core path. By a rough word count, about 4,500 of the 13,000 words serve Models 3–4 with several operators, while ADR 0003 says to start with one active operator. The goal is a core that a solo founder or a small team can read and apply. No safety control, citation or accepted decision is dropped.

## Principles for this change

- **Move before deleting.** Coordination material moves to an appendix unchanged unless a change below says otherwise.
- **No silent loss.** Every safety control, behavioural requirement, template and citation in v1.2 is either kept or explicitly relocated. Each PR lists where it went.
- **Respect accepted decisions.** ADR 0003 adopted proportionate operating models and a separate adoption roadmap. Changes that only relocate them are consistent with it. Any change that removes or replaces them needs a new ADR first.
- **Contract changes are reviewed.** `scripts/validate_playbook.py` enforces several headings that this plan moves. Validator and test changes are proposed with their reason and reviewed separately from content edits. Checks are never weakened just to get a green run.

## Recommended changes

### Structural changes

| ID | Change | Rationale | Affected sections | Decision or contract impact |
| --- | --- | --- | --- | --- |
| C1 | Move the coordination layer into an appendix called "Scaling to parallel work": the issue states and claim rules, dependency reconciliation, tracker outage and reconciliation, workflow acceptance scenarios (W01–W10) and Templates O, P and R. "Resume your own work first" stays in the core. | It is about 35% of the words and mostly matters with several concurrent operators. Readers reach the heaviest material before they need it. | §5 issue lifecycle; §7 workflow acceptance; §9 tracker outage; §11 roadmap; §13 coordination readiness; Templates O, P, R | Consistent with ADR 0003. The validator requires several of these headings in their current places, so this is a contract change. |
| C2 | Replace the five overlapping ladders with one ladder (operating models 1–4) and one gate (the maturity grid). Map the six adoption stages onto the models, and move GitLab's working styles to Sources. | The playbook has to keep explaining how operating models, adoption stages, working styles, maturity dimensions and coordination readiness differ, which shows readers confuse them. | §1, §8, §11, §13 | Removing or replacing the six stages partly reverses ADR 0003 and needs a new ADR. The validator checks for the six stages. |
| C3 | Use one set of names for the delivery cycle: the nine phase names everywhere. Keep the six capabilities only as a checklist for spotting gaps. | §1's capabilities and operating loop and §5's nine phases describe the same cycle with different labels. | §1, §5 | The validator checks for the nine phases and the Coordinate capability. Both stay. |
| C4 | Merge the three scorecards into one: the 20-point readiness score with an optional coordination row for Model 3 and above, plus the maturity grid as the autonomy gate. | Readiness, maturity and coordination readiness check related things. | §8, §13 | The validator requires the "Coordination readiness" and "Four-dimensional maturity assessment" headings. |
| C5 | Add one short "Non-negotiables" box and link to it instead of repeating the rules. | Rules such as "instructions aren't permissions", "CI isn't approval" and "scores don't grant authority" each appear in roughly four to six places. | §1–§8, §13 | None. The wording of every rule is kept. |
| C6 | Keep one adoption plan, the five-step plan in §11, and turn the four-week sprint into its proof checklist. | The two plans cover nearly the same steps. | §11 | None. |
| C7 | Split the templates into a starter set (A, B, C, D, E, H, I, J) and an add-later set with a trigger for each. O, P and R move with C1. Template Q's checkpoint half stays in the starter guidance and its recovery half moves with C1. | Most projects need eight templates on day one, not eighteen. | Part II | The validator requires Templates A–R in order. Keep the letters and order, and change only grouping and intro text, unless the owner approves otherwise. |
| C8 | Trim Template B (AGENTS.md) to the essentials and link out to the canonical sections. | The template is about 440 words, while §4 says to keep AGENTS.md short and operational. | Template B | None. Every safeguard stays, as a line or a link. |
| C9 | Fold the five mental models into the seven principles. Keep "two reinforcing loops" (delivery and learning). | Four of the five models restate the principles. | §2 | None. |

### Smaller trims

| ID | Change | Rationale | Affected sections |
| --- | --- | --- | --- |
| T1 | Keep "one authoritative home per type of information" in the core and move the 12-row information-ownership table to the appendix. | The full table is the Model 3 default; smaller projects need only the rule. | §2 |
| T2 | Merge "Two axes of context" into the context layers table. | Both answer "where does this instruction live?" | §4 |
| T3 | State permission design once, in §8, and link to it from §4. | §4 and §8 repeat the same least-privilege steps. | §4, §8 |
| T4 | Move the work-management scaling table (§3D) to the appendix. | It repeats the operating-model table. | §3 |
| T5 | Drop the "AI-native vs GitHub-native" labels, or reduce them to one sentence. | They aren't needed to apply anything. | §1 |
| T6 | Shorten "Verifying merge controls" to its rule (prove that a failing required check blocks a merge, and record current-head evidence) plus the manual-policy exception. | The rule is buried in a long paragraph. | §7 |
| T7 | Cut the delegation-authority table to its key rows: scope and rule changes, access and production, merge, and release. Fold the routine rows into one line. | The routine rows restate the risk matrix. | §8 |
| T8 | Move the Speaking Coach design case to a worked-examples appendix, alongside the n8n job-monitor example. | The playbook itself says its delivery has not been proven. | §11 |

## Work packages

| Work package | Deliverables | Acceptance and dependencies |
| --- | --- | --- |
| P1: Decisions | Owner answers D1–D4 below. If C2 removes or replaces the adoption stages, draft ADR 0004. | Decisions recorded in the PR or an ADR. Depends on this plan being merged. |
| P2: Contract changes | Proposed changes to `validate_playbook.py` and `tests/` so that moved headings are checked in their new places, with positive and negative tests. | Reviewed separately. No check is removed without saying what replaces it. Depends on P1. |
| P3: Low-risk edits | C3, C5, C6, C8, C9, T2, T3, T5, T6, T7 | Validator and tests pass. Every relocated or condensed rule is listed in the PR. |
| P4: Restructure | C1, C4, C7, T1, T4, T8, and C2 if approved | Core reads end to end without the appendix. Every v1.2 safety control appears in the core or the appendix. Depends on P2. |
| P5: Repository records | Update README "Start here", CHANGELOG, STATUS pointer and roadmap. Add release notes draft. | Matches the approved edition and version. |
| P6: Release (separate authorization) | Generate and review Markdown, Word and PDF assets; tag; publish | Follows `docs/PUBLISHING.md`. Not part of any PR merge. |

## Acceptance criteria

- A solo founder can apply the core, from the one-page model to the glossary, without reading the appendix.
- The core is materially shorter than v1.2. Target about 8,500 words, to be confirmed by word count at review.
- Every v1.2 safety control, permission rule and template still exists, in the core or an appendix. Each restructuring PR lists every relocated item.
- There is one name for each phase of the cycle, one operating-model ladder, one autonomy gate and one scorecard.
- No accepted ADR is reversed without a new ADR.
- `python scripts/validate_playbook.py` and `python -m unittest discover -s tests -v` pass at the current head of each PR, with any contract change reviewed first.
- No changes to licensing, visibility, branch settings, published tags or generated binaries.

## Decisions for the owner

- **D1:** Do the six adoption stages stay, as their own appendix section, or merge into the operating models (C2)? Merging needs ADR 0004.
- **D2:** Do the template letters A–R stay fixed (recommended), or is renaming or re-lettering allowed?
- **D3:** Is the next edition v2.0, given the reorganization, or v1.3, if relocation is treated as compatible?
- **D4:** One combined appendix for scaling material, or separate appendices for coordination, templates and worked examples?

## Out of scope

- New guidance, new templates or new worked examples.
- Extracting templates into standalone files (already a roadmap candidate).
- Automated PDF and Word generation.

## Evidence

The findings come from a section-by-section review of v1.2 on December 23, 2026. Word counts were taken from `PLAYBOOK.md` with a simple per-heading count and are approximate. The validator headings were read from `scripts/validate_playbook.py` at the baseline commit.
