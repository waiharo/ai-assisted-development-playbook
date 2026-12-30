# Simplification proposal for the next edition

**Date:** December 30, 2026

**Status:** Proposed. Owner decisions D1–D4 were recorded on December 30, 2026 (see "Owner decisions"). Nothing in this plan is approved until the owner merges it. Merging approves the scope and acceptance criteria only; each work package still needs its own PR and approval.

**Target:** v1.3 (owner decision D3). `CONTRIBUTING.md` classes substantial changes to document organization as major; see open question Q1.

**Baseline:** Approved v1.2 source edition on `main`, commit `7331ac540cc8ebadc5627c00691c7ce76bddfd38`.

**Motivation:** A line-by-line review of v1.2 found the ideas sound but the document heavier than it needs to be. Most of the extra weight comes from overlapping frameworks, repeated rules, and coordination guidance for parallel work sitting in the core path. By a rough word count, about 4,500 of the 13,000 words serve Models 3–4 with several operators, while ADR 0003 says to start with one active operator. The goal is a core that a solo founder or a small team can read and apply. No safety control, citation or accepted decision is dropped.

## Principles for this change

- **Move before deleting.** Coordination material moves to Appendix A unchanged unless a change below says otherwise.
- **No silent loss.** Every safety control, behavioural requirement, template and citation in v1.2 is either kept or explicitly relocated. Each PR lists where it went.
- **Respect accepted decisions.** ADR 0003 adopted proportionate operating models and a separate adoption roadmap. Changes that only relocate them are consistent with it. Any change that removes or replaces them needs a new ADR first.
- **Contract changes are reviewed.** `scripts/validate_playbook.py` enforces several headings that this plan moves. Validator and test changes are proposed with their reason and reviewed separately from content edits. Checks are never weakened just to get a green run.

## Recommended changes

### Structural changes

| ID | Change | Rationale | Affected sections | Decision or contract impact |
| --- | --- | --- | --- | --- |
| C1 | Move the coordination layer into an appendix called "Scaling to parallel work": the issue states and claim rules, dependency reconciliation, tracker outage and reconciliation, and workflow acceptance scenarios (W01–W10). Templates O, P and R stay in Appendix B, in letter order, marked for models 3–4 (D2, D4). "Resume your own work first" stays in the core. | It is about 35% of the words and mostly matters with several concurrent operators. Readers reach the heaviest material before they need it. | §5 issue lifecycle; §7 workflow acceptance; §9 tracker outage; §11 roadmap; §13 coordination readiness | Consistent with ADR 0003. The validator requires several of these headings in their current places, so this is a contract change. |
| C2 | Replace the five overlapping ladders with one ladder and one gate (the maturity grid). Rename the four operating models in plain language and fold the six adoption stages into them (see "Merged operating models" below). Move GitLab's working styles to Sources. | The playbook has to keep explaining how operating models, adoption stages, working styles, maturity dimensions and coordination readiness differ, which shows readers confuse them. Plain names say what the project is for. | §1, §8, §11, §13, Template O | Folding the stages into the models partly reverses ADR 0003, so ADR 0004 is needed first. The validator's "six development adoption stages" check must be replaced. Its "four models 1–4" check is unaffected, because it checks numbers, not names. |
| C3 | Use one set of names for the delivery cycle: the nine phase names everywhere. Keep the six capabilities only as a checklist for spotting gaps. | §1's capabilities and operating loop and §5's nine phases describe the same cycle with different labels. | §1, §5 | The validator checks for the nine phases and the Coordinate capability. Both stay. |
| C4 | Merge the three scorecards into one: the 20-point readiness score with an optional coordination row for Model 3 and above, plus the maturity grid as the autonomy gate. | Readiness, maturity and coordination readiness check related things. | §8, §13 | The validator requires the "Coordination readiness" and "Four-dimensional maturity assessment" headings. |
| C5 | Add one short "Non-negotiables" box and link to it instead of repeating the rules. | Rules such as "instructions aren't permissions", "CI isn't approval" and "scores don't grant authority" each appear in roughly four to six places. | §1–§8, §13 | None. The wording of every rule is kept. |
| C6 | Keep one adoption plan, the five-step plan in §11, and turn the four-week sprint into its proof checklist. | The two plans cover nearly the same steps. | §11 | None. |
| C7 | Move Part II into Appendix B and split it into a starter set (A, B, C, D, E, H, I, J) and an add-later set with a trigger for each, keeping letters A–R in order (D2). O, P and R are marked for models 3–4. Template Q's checkpoint half is starter guidance; its recovery half is marked for models 3–4. | Most projects need eight templates on day one, not eighteen. | Part II | The validator requires Templates A–R in order. Letters and order stay fixed (D2); only the grouping, location and intro text change. |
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
| T8 | Move the Speaking Coach design case to Appendix C (worked examples). The n8n job-monitor example stays in §6, where it teaches example mapping (owner decision on PR #9). | The playbook itself says the Speaking Coach delivery has not been proven. | §11 |

### Merged operating models (C2, owner decision D1)

Each model keeps its number. The former technical name stays in brackets so existing references still make sense. Stages 1–3 become "what you set up" in models 1–3. Stages 4–6 become optional add-ons inside model 4, each adopted only with evidence. The "move up when" lines restate the evidence column of the v1.2 stages table. The "stay here if" lines are new draft wording, and the owner reviews them in the content PR.

| Model | For | What you set up | Move up when | Stay here if (draft) |
| --- | --- | --- | --- | --- |
| 1 Try it (AI-first) | Experiments and prototypes | AI-ready repo: specs, instructions, tests (was stage 1) | A fresh agent can find the requirements and run the checks | The work may be thrown away, or nothing depends on it yet |
| 2 Keep it (lightweight tracking) | Tools you maintain | Task tracking: issues, milestones, priorities, dependencies (was stage 2) | Correct task selection, real linkage and triage are demonstrated | One person maintains it, and it has no release schedule or cross-dependencies |
| 3 Grow it (integrated hybrid) | Long-lived products with releases and handoffs | Project board, release views, continuity, verified review policy (was stage 3) | Workflow acceptance cases and actual settings are verified | One active agent, and the overhead of tracking is acceptable without automation |
| 4 Scale it (highly automated hybrid) | Mature work where automation or parallel agents are proven to help | Add-ons, each only with evidence: 4a workflow automation (was stage 4), 4b bounded autonomous agents (was stage 5), 4c parallel and multi-agent work (was stage 6) | 4a: recurring overhead justifies it, and retry, idempotency, audit and recovery checks pass. 4b: harness is mature, and limits, stop conditions and recovery are tested in a pilot. 4c: parallel work is demonstrated, with explicit locking, isolation, conflict handling and recovery | No add-on has evidence that it saves effort safely |

No model grants permission for a higher-risk action. The risk matrix and maturity gate still apply at every model.

## Work packages

| Work package | Deliverables | Acceptance and dependencies |
| --- | --- | --- |
| P1: Decisions | D1–D4 recorded below. Draft ADR 0004 for the merged models (C2), resolving Q1. | ADR 0004 approved by the owner. Depends on this plan being merged. |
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

## Owner decisions (recorded December 30, 2026)

- **D1, stages and models:** rename the four models in plain language and fold the six stages into them, as shown in "Merged operating models", including a "stay here if" line for each model. Requires ADR 0004.
- **D2, template letters:** keep A–R fixed, in order.
- **D3, version:** v1.3.
- **D4, appendices:** separate appendices. A: Scaling to parallel work. B: Templates. C: Worked examples.

## Open questions

- **Q1, version rule (resolved December 30, 2026):** keep the rule in `CONTRIBUTING.md`. [ADR 0004](../decisions/0004-plain-language-operating-models.md) records why this edition is minor.
- **Q2, ADR 0004 approval:** [ADR 0004](../decisions/0004-plain-language-operating-models.md) is drafted and must be approved before the content PR that merges the stages.
- **Q3, "stay here if" wording:** the draft lines above are reviewed in the content PR.

## Out of scope

- New guidance, new templates or new worked examples.
- Extracting templates into standalone files (already a roadmap candidate).
- Automated PDF and Word generation.

## Evidence

The findings come from a section-by-section review of v1.2 on December 23, 2026. Word counts were taken from `PLAYBOOK.md` with a simple per-heading count and are approximate. The validator headings were read from `scripts/validate_playbook.py` at the baseline commit.
