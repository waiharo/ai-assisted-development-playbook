# ADR 0004 — Plain-language operating models with the adoption stages folded in

**Status:** Accepted, merged through [PR #8](https://github.com/waiharo/ai-assisted-development-playbook/pull/8) on December 30, 2026, and applied in the published v1.3 edition. It amends [ADR 0003](0003-integrated-development-operating-model.md) and does not replace it.

**Date:** 2026-12-30

**Scope:** [Simplification proposal](../plans/simplification-proposal.md), change C2, owner decisions D1 and D3, and open question Q1.

## Context

ADR 0003 adopted proportionate operating models and a separate six-stage development process roadmap. v1.2 therefore has two ladders:

- **Operating models 1–4 (§1):** describe the kind of project.
- **Adoption stages 1–6 (§11):** describe how the team's way of managing work grows.

The playbook links them. Model 1 uses stage 1, Model 2 uses stages 1–2, Model 3 uses stages 1–3, and Model 4 adds stages 4–6 as needed.

Models 1–3 each match exactly one stage, so the second ladder repeats the first for most projects. Only stages 4–6 add anything new, and they all sit under Model 4. The playbook has to explain the difference between the ladders in §1, §8 and §11, which suggests readers confuse them. The current names ("AI-first", "AI-native with lightweight tracking", "integrated hybrid", "highly automated hybrid") describe the tooling, not the project, and are hard to explain to non-technical owners.

## Options considered

- **Keep both ladders and move the stages to an appendix.** No ADR needed. Some confusion remains.
- **Use the stages only and drop the models.** The stages are concrete, but six numbered stages read as a maturity path that everyone should climb. It also loses the models' fit and trade-off guidance and reverses ADR 0003's central choice.
- **Keep the four models, rename them in plain language and fold the stages into them.** There is one ladder, the stages' concrete set-up and evidence are kept, and stages 4–6 become clearly optional.

## Decision

Adopt the third option.

1. **Rename the models.** Each keeps its number, and the old name stays in brackets so existing references still make sense:
    - 1 **Try it** (AI-first)
    - 2 **Keep it** (lightweight tracking)
    - 3 **Grow it** (integrated hybrid)
    - 4 **Scale it** (highly automated hybrid)
2. **Fold the stages in.** Stages 1–3 become "what you set up" in models 1–3. Stages 4–6 become optional add-ons inside Scale it: 4a workflow automation, 4b bounded autonomous agents, 4c parallel and multi-agent work. Each add-on is adopted only with its own evidence.
3. **Keep the evidence and add one line per model.** Each model has a "move up when" gate, restated from the v1.2 stages table's evidence column, and a new "stay here if" line. Together they say when climbing is justified and when it isn't. The plan holds the draft wording, which the owner reviews in the content PR.
4. **Keep every v1.2 control.** Neither a model nor an add-on grants permission for a higher-risk action. The risk matrix, the maturity gate and separate merge and release authorizations still apply at every model.
5. **Keep the "how we work" roadmap inside the models.** Product roadmaps stay separate from process improvement, as ADR 0003 intended. Process improvement is now described as moving between models or adopting a Scale it add-on, recorded with its reason, cost, security implications and rollback, as §11 already requires.

## Why this is a minor edition (v1.3)

`CONTRIBUTING.md` classes "substantial changes to the framework or document organization" as major, and that rule stays unchanged. The owner decided (Q1) that this edition is minor because:

- **No rule is removed.** Every v1.2 safety control, permission rule, approval gate, template and citation stays, in the core or in an appendix.
- **Content only moves or is renamed.** Stages 1–6 keep their content and evidence under new placement. The models keep their numbers, and the old names stay in brackets. Templates A–R keep their letters and order.
- **What changes is how it reads, not how you work.** A team following v1.2 follows the same practices under v1.3.

A future change that removes or weakens a rule, or changes an approval gate, is still major under the unchanged rule.

## Consequences

- **One ladder.** Readers answer one question: "Which model is this project, and has it passed its gate?"
- **The risky add-ons stay out of the main climb.** Autonomous and multi-agent work are visibly optional add-ons.
- **Contract changes, reviewed separately (work package P2):**
    - The validator's "six development adoption stages 1–6" check is replaced by a check for the Scale it add-ons 4a–4c and for the "move up when" and "stay here if" lines in each model.
    - The "four development models 1–4" check is unchanged, because it checks numbers, not names.
    - `test_missing_adoption_stage_is_caught` is replaced by an equivalent negative test for the merged structure.
- **Editorial updates:** references to the stages in §8, §11 and §13, and Template O's "development adoption roadmap" section, move to the merged wording.
- **The old relationship is lost.** The stage numbers 1–6 no longer appear as their own ladder. The old names in brackets, and a note in the v1.3 changelog, cover the mapping.

## Revisit when

Real projects show that teams need to improve their process without changing their model often enough that a separate ladder earns its place back. Revisit also if a Scale it add-on gains enough piloted evidence to deserve its own model.
