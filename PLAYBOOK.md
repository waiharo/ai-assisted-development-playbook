# AI-Assisted Software Development

## A practical operating playbook for reliable, scalable projects

**Version:** 1.1  
**Updated:** December 1, 2026  
**Audience:** Founders, product owners, non-technical builders, developers, and teams working with AI coding agents  
**Applies to:** Codex, Claude Code, GitHub Copilot, n8n automation projects, Python applications, web applications, and similar agent-assisted workflows

> **Operating principle:** Optimize for *verified, useful progress* rather than code generation speed. Humans own intent and high-impact decisions; agents perform bounded work; automated checks supply evidence of correctness.

---

## How to use this playbook

- **Starting a new project?** Use Sections 1–4, the minimum repository tree, and Templates A–C.
- **Building a new feature?** Follow Sections 5–7 and Templates D–E, then the Definition of Done.
- **Preparing for production?** Use Sections 7–10, Templates F–I and K–N, and both readiness scorecards.
- **Restarting an agent session?** Read `STATUS.md`, the active spec, recent evidence, and the relevant handoff.

The following are *recommended practices*, not mandatory bureaucracy. Scale the process to the risk and complexity of the task.

**What changed in v1.1:** Added the harness model (context + enforceable constraints + maintenance); characterization and golden-fixture tests; a CI enforcement baseline; independent adversarial review; a four-dimensional repository-maturity gate; phase-specific agent roles; a lightweight learning log; repository maintenance; and templates K–N. The example-mapping and acceptance-test-first foundations remain intact.

## Guide at a glance

| Part | Contents | Use it when |
| --- | --- | --- |
| **I — Operating framework** | Principles, repository design, development loop, tests, safety, and continuity | Designing or improving your delivery process |
| **II — Copy-ready templates** | README, AGENTS, STATUS, specs, tests, ADRs, runbooks, PRs, review, CI, maintenance | Starting a repo or instructing an agent |
| **III — Adoption guide** | Rollout plan, anti-patterns, readiness and maturity scorecards, glossary | Applying the framework over time |

# Part I — The operating framework

## 1. The one-page model

A reliable AI-assisted development process has five capabilities:

| Capability | Question to answer | Required repository asset |
| --- | --- | --- |
| **Understand** | What problem are we solving, and what matters? | `README.md`, `docs/`, `specs/` |
| **Execute** | What may the agent change, and how should it work? | `AGENTS.md`, task brief, canonical source |
| **Verify** | How can we independently tell if it works? | `tests/`, fixtures, CI, acceptance criteria |
| **Operate** | How is the system released, observed, and recovered? | `operations/`, deployment controls |
| **Learn** | What should the next agent or developer know? | `STATUS.md`, handoffs, decision records, new tests |

**The operating loop**

```text
UNDERSTAND → EXAMPLES → TESTABLE SPEC → PLAN → IMPLEMENT
      ↑                                   ↓
      └── LEARN ← OPERATE ← RELEASE ← VERIFY
```

**The short version:** One behavior at a time: agree on examples, make a test that detects the missing behavior, implement, verify, review, commit, and update relevant project knowledge.

### The three accountable roles

| Role | Owns | Can delegate |
| --- | --- | --- |
| **Human product owner / domain expert** | The outcome, business rules, acceptable risk, acceptance of behavior | Example generation, draft specs, exploratory research |
| **AI coding agent** | Bounded implementation, test execution, diagnosis, draft documentation | Subtasks within approved permissions |
| **Independent controls** | Gatekeeping through tests, permissions, CI, protected branches, and release approval | Mechanical checks, audit logs, comparison to approved criteria |

For a solo founder, one person may fulfill the product-owner and reviewer roles. Independence then comes from preapproved tests, isolated environments, automated checks, and, for high-risk changes, outside review.

## 2. Seven foundational principles

1. **Context is durable.** Put decisions, constraints, workflows, and verified state in version-controlled artifacts, not only in chat history.
2. **Intent precedes implementation.** Agree on business behavior before discussing code or preferred tools.
3. **Examples make ambiguity visible.** Use concrete normal, edge, and failure cases; convert important examples into automated checks.
4. **One authoritative source.** Clearly identify current code, current rules, approved acceptance criteria, and current status. Historical bundles are evidence, not competing truth.
5. **Make small, reversible changes.** Favor one coherent behavior per iteration and reviewable pull requests over sweeping rewrites.
6. **Trust evidence, not completion claims.** A green test is evidence only for what that test actually covers. Review security, maintainability, data integrity, and operations separately.
7. **Grant autonomy in proportion to risk.** Documentation changes and isolated prototypes are not the same as production migrations, payment logic, or credential changes.

### Five mental models

**Repository as an operating system:** Documentation, policies, code, tests, and tools together form the environment in which agents work.

**Repository as external memory:** Stable principles, evolving decisions, and temporary task context have separate homes; context should survive session resets.

**Specification as a contract:** Describe *what* must happen using observable outcomes; leave design choices open unless there is a necessary constraint.

**Agent as a controlled system:** Compare desired behavior with actual behavior through tests and observations. Short feedback loops make divergence cheaper to correct.

**Two reinforcing loops:** The **delivery loop** produces software (specify → test → build → verify → release); the **learning loop** improves how software is produced (observe → diagnose → document → add guardrail or test).

### The harness: context, constraints, and maintenance

An **agent harness** is the collection of project assets and enforcement mechanisms around a coding agent. It connects the product intent to the actual change and keeps the working environment usable across sessions. The three parts reinforce each other:

| Harness component | What it provides | Example in a repository | Failure it prevents |
| --- | --- | --- | --- |
| **Context** | Purpose, architecture, conventions, current status | `README.md`, `AGENTS.md`, ADRs, task specs | Agent misunderstands the project or edits the wrong file |
| **Constraints** | Executable checks and permission boundaries | CI, contract tests, protected branches, approvals | Agent weakens tests, leaks secrets, or merges broken behavior |
| **Maintenance** | Recurring cleanup and learning | Dependency updates, stale-doc review, learning log | Instructions, documentation, and dependencies decay |

```text
Human-approved intent + examples
             ↓
      Agent (bounded work) ← repository context
             ↓
      Tests and CI gates  ── failure → agent repairs
             ↓ pass
      Independent review  ── findings → repair
             ↓ approve
      Merge / approved release
             ↓
      Maintenance + learnings → healthier repository
```

**Design rule:** Treat instructions as guidance, automated checks as evidence, and access controls as the actual boundary. None substitutes for the others. GitLab's [AI-Assisted Development Playbook](https://handbook.gitlab.com/handbook/engineering/workflow/ai-assisted-development/) is a useful reference for this model; the practices below adapt it for small teams, founders, and tools beyond GitLab.


## 3. Repository structure: start small, scale deliberately

There is no universal perfect folder tree. Organize around responsibilities and make the authoritative location obvious.

### A. Minimum viable AI-ready repository

```text
my-project/
├── README.md                 # purpose, quick start, project map
├── AGENTS.md                 # agent instructions, safeguards, commands
├── STATUS.md                 # current verified state and next actions
├── .env.example              # variable names; never real secrets
├── src/                      # current application or workflow source
├── tests/                    # automated behavior checks and fixtures
└── docs/                     # requirements and important decisions
```

For n8n, `src/` may be `workflows/` or `implementation/current/`. Use terminology native to the project.

### B. Add structure as risk and complexity increase

```text
my-project/
├── README.md
├── AGENTS.md
├── STATUS.md
├── .env.example
├── docs/
│   ├── product-overview.md
│   ├── architecture.md
│   └── decisions/           # ADRs: why tradeoffs were made
├── specs/
│   └── features/            # scenarios and acceptance criteria
├── config/                  # versioned business/configuration rules
├── contracts/               # schemas, APIs, workflow input/output
├── src/                     # ONE canonical current implementation
├── prompts/                 # versioned prompts where AI is product logic
├── tests/
│   ├── fixtures/            # predefined sample inputs and states
│   ├── unit/
│   ├── integration/
│   └── acceptance/
├── scripts/                 # repeatable build, validate, test commands
├── operations/
│   ├── runbooks/
│   ├── handoffs/
│   └── release-checklist.md
├── generated/               # derived outputs, when required
└── .github/
    ├── workflows/          # continuous integration checks
    └── PULL_REQUEST_TEMPLATE.md
```

**Source-of-truth rule:** `src/` is current source, `tests/` expresses protected checks, `config/` contains authoritative rules, and generated exports are outputs. Historical milestone folders must be labeled as historical or archived. A Git commit also records history; you do not need duplicate full code snapshots for every session.

### C. What each document must do

| Document | Must answer | Avoid |
| --- | --- | --- |
| `README.md` | What is this, how do I run it, where do I look? | Full development diary |
| `AGENTS.md` | How should an agent work, test, and stay safe? | Huge transcripts or duplicate specs |
| `STATUS.md` | What is currently verified, blocked, and next? | Long operational procedures |
| `specs/` | What business behavior is required? | Unnecessary implementation coupling |
| `docs/decisions/` | Why was this architecture chosen? | Routine progress chatter |
| `tests/` | What claims can be mechanically verified? | Tests derived only from current code behavior |
| `operations/runbooks/` | How do I perform/recover a repeatable operation? | Unfinished feature descriptions |
| `operations/handoffs/` | What was done, what remains, with what evidence? | Permanent policy duplicated from `AGENTS.md` |

**Conflict rule:** When sources disagree, an agent should identify the conflict and ask for a decision rather than silently choosing. Technical security boundaries and explicit user authorizations override convenience. Approved specs govern intended behavior; current code reveals actual behavior; tests are evidence, not infallible truth.

## 4. Layered context and agent instructions

Context should be scoped by durability:

| Layer | Examples | Maintenance pattern |
| --- | --- | --- |
| **Stable** | Architecture, security boundaries, coding style, test commands | Update after deliberate decisions |
| **Evolving** | Current milestones, open incidents, tradeoffs, dependencies | Update at meaningful checkpoints |
| **Task-specific** | Objective, non-goals, acceptance scenarios, allowed files | Include in issue or task brief |

Keep root `AGENTS.md` short and operational. Where different agents need native files (e.g., `CLAUDE.md`, GitHub Copilot instructions), refer to shared canonical documentation rather than copying conflicting policies.

**A good agent entry sequence:** `README.md` → `AGENTS.md` → `STATUS.md` → relevant spec and tests → only the files needed for the current task.

**Permission design:** Read-only discovery first; write to a feature branch; test against fake or staging data; open a pull request; obtain approval for production, deletion, publication, secrets, permissions, or irreversible changes. Instructions are helpful but do not replace enforced access controls.

### Two axes of context: scope and lifespan

The **lifespan** table above distinguishes durable versus temporary knowledge. A second axis is **scope**: user-wide preferences (global), project rules (repository), and module-specific instructions (subdirectory). These axes are complementary, not alternative hierarchies.

- **Global:** Personal defaults such as communication style; avoid putting project secrets or architecture here.
- **Repository:** Build/test commands, structure, project constraints, and links to authoritative docs. Keep `AGENTS.md` concise.
- **Module:** Add instructions only when a subproject genuinely differs, such as a Python service versus n8n workflow exports.
- **Task:** Approved behavior, scope, files and evidence for this change; usually in an issue or task brief.

**Agent Skills versus tool integrations:** Use a Skill for a reusable procedure (for example, acceptance-test planning or PR review). Use a connector/MCP tool when live access to a service is required. A Skill is not permission to access or modify that service. Grant and review tool permissions separately.

**Keep context focused:** Retrieve relevant files instead of pasting the entire repo. Preserve test logs as artifacts, but show the agent concise failure summaries and links so it can investigate as needed. Use a planning phase before broad implementation so exploratory context does not distract the execution phase.


## 5. The development workflow: 9 phases with quality gates

| Phase | Human / owner | AI agent | Exit gate and evidence |
| --- | --- | --- | --- |
| **0. Prepare** | Define environment and acceptable risk | Read repo, inspect status and commands | Correct branch; no secret exposure; baseline checks known |
| **1. Understand** | State business problem and user outcome | Summarize current behavior, gaps, assumptions | One clear outcome and explicit non-goals |
| **2. Example-map** | Approve rules, examples, questions | Propose normal, boundary, failure cases | Key ambiguities resolved or logged |
| **3. Specify** | Approve expected outcomes | Draft BDD-style scenarios and test list | Testable acceptance criteria, independent of implementation |
| **4. Plan** | Approve scope and high-risk actions | Identify files, dependencies and incremental steps | Small plan, rollback idea, tests to run |
| **5. Build** | Review exceptions | Predict red; write failing test; implement green; refactor | Focused tests pass; test intent not weakened |
| **6. Verify** | Judge value and material risks | Run unit, contract, integration, acceptance and regression checks | Results, failures and limitations recorded |
| **7. Review and release** | Approve material changes and production | Explain diff, obtain adversarial review, create PR, execute approved release checklist | Independent CI and review pass; release authorization captured |
| **8. Learn and hand off** | Confirm priorities | Update status, ADRs, runbooks and handoff as needed | Next session can resume without chat memory |

### Small-change discipline

Prefer a **vertical slice**: one coherent user-visible behavior with its implementation and verification. Do not split work into purely technical chunks that cannot be tested meaningfully. Work within a branch, inspect unexpected diffs, and commit at verified checkpoints.

**Red → Green → Refactor:** First demonstrate a test can detect the missing or broken behavior. Then implement the minimum functionality; finally simplify the design without changing behavior. For exploratory prototypes, discovery can precede formal tests, but important learned behavior should become testable before release.

**Predictive TDD:** Before executing a test, the agent states the expected result and reason. A surprising outcome becomes a diagnostic clue, not an invitation to change the assertion until it passes.

### Decision: which tasks need example mapping?

| Task type | Suggested ceremony |
| --- | --- |
| Typo, formatting, trivial documentation | Direct edit and quick validation |
| Small deterministic rule | One or two scenarios and focused tests |
| New feature, integration, external API | Example map, accepted scenarios, incremental tests |
| Payments, personal data, permissions, migration, production scheduling | Full risk review, explicit acceptance, staging tests, independent approval |

## 6. Example mapping → executable specifications

An example map has four elements: **story**, **rules**, **examples**, and **questions**. The aim is to clarify the domain, not produce a long prose specification.

### Worked example: monitoring all available jobs

**Story:** As a job seeker, I want complete vacancy coverage so I do not miss a relevant opportunity.

**Rules:** A scan is `Complete` only when retrieval and required verification reconcile. Missing or blocked inventory must not be silently interpreted as zero vacancies. Failed writes must not trigger successful completion or alerts.

| Example | Given | When | Then |
| --- | --- | --- | --- |
| Full retrieval | Official board has 20 jobs | 20 are retrieved and verified | Coverage may be `Complete` |
| Partial retrieval | Official board has 20 jobs | Only 15 are retrieved | Coverage is `Incomplete`; log mismatch |
| Inaccessible source | Careers source cannot be reached | Retrieval errors | Coverage is `Failed` or documented `Incomplete`; inventory stays unknown |
| Unchanged role | Same role already recorded | Incremental scan runs | No duplicate role alert |
| Partial state write | A required Sheet write fails | Finalization is attempted | Run is not marked `Complete`; no new alert |

**Open questions:** If official board and ATS counts conflict, which source is authoritative? How many retries are allowed? What evidence is enough to mark a verified zero-vacancy company?

### Fixture, test, and assertion are different

- **Fixture:** Controlled data or system setup, e.g., `advertised_count: 20`, `retrieved_count: 15`.
- **Test:** Runs the system with the fixture and collects results.
- **Assertion:** Checks the expected behavior, e.g., `coverage_status == "Incomplete"`.

Illustrative fixture (adapt field names to the project's actual contract):

```json
{
  "scenario_id": "partial_inventory",
  "input": {
    "company_id": "example_company",
    "advertised_count": 20,
    "retrieved_count": 15,
    "source_accessible": true
  },
  "expected": {
    "coverage_status": "Incomplete",
    "alert_sent": false,
    "discrepancy_recorded": true
  }
}
```

Test the expectation independently. The presence of this JSON alone does not mean it is executable.

## 7. Verification strategy: evidence at multiple levels

| Test layer | Primary question | Examples |
| --- | --- | --- |
| **Static** | Does the code violate basic rules? | Type checks, linting, dependency/secret scanning |
| **Unit** | Does individual logic work? | Tier thresholds, deduplication, scoring |
| **Contract** | Do components agree on inputs/outputs? | JSON schema validation, workflow input fields |
| **Integration** | Do connected components work together? | Sheets writer, API adapter, n8n sub-workflows |
| **Acceptance** | Does the user-visible behavior match intent? | Complete scan, no duplicate alerts |
| **Staging/live smoke** | Does it behave in a realistic environment? | Bounded official source retrieval with test destination |
| **Operational checks** | Can it survive and recover from failures? | Timeouts, retries, restore, alert delivery audit |

Use fast tests frequently, expensive tests selectively, and risk-based end-to-end coverage. Protect critical acceptance criteria: an agent may propose modifications, but an authorized reviewer must accept material changes. Branch protection/CI enforce this better than prompts alone.

### Characterization tests and golden fixtures

These complement acceptance tests, but answer different questions:

| Technique | Question | When to use | Important limitation |
| --- | --- | --- | --- |
| **Acceptance test** | Does the system deliver the intended behavior? | New feature or changed business rule | Misses unspecified scenarios |
| **Characterization test** | What does the existing system do today? | Before refactoring or replacing legacy logic | May preserve an existing bug; review intended behavior separately |
| **Golden-fixture test** | Does output match an approved reference result? | Normalized JSON, API payloads, prompts, notification templates | Can be brittle when output contains timestamps, nondeterminism, or irrelevant formatting |

**Example:** Before changing an n8n vacancy normalizer, save representative existing normalized outputs as *reviewed* golden fixtures. Run the old and new implementations against the same inputs; a diff should trigger investigation. For AI-generated text, avoid requiring exact wording; validate stable fields, factual grounding, schema, and task-relevant properties instead.

**Protection:** Agents may propose regenerating golden files or rewriting tests, but changes that alter accepted behavior require review. A snapshot update is not proof that the new output is correct.

### Minimum CI enforcement and review gates

For a growing project, configure automated checks on every proposed change (pull/merge request):

1. **Basic validity:** formatter/linter, type checks, required file/schema validation and fast tests.
2. **Safety:** secret scanning and relevant dependency/security checks, with permissions scoped to what CI needs.
3. **Behavior:** protected unit, contract and acceptance scenarios. Flag removal or weakening of critical cases.
4. **Artifacts:** verify generated files match canonical source if generated outputs are committed.
5. **Review:** require an authorized reviewer for sensitive paths such as auth, production deployment, business rules and protected tests.

**Guardrail nuance:** A raw test-count threshold is a useful warning but a weak hard gate: valid refactoring can reduce test counts without reducing coverage. Prefer protecting named critical scenarios and requiring explicit review of deleted tests; use test-count or coverage changes as review signals, not as proxies for correctness.

```text
Change proposed → fast tests + safety + contracts
       ├── fail → agent investigates and fixes
       └── pass → independent risk-based review
                        ├── findings → repair/retest
                        └── approved → merge; release separately if required
```

**Adversarial review:** Have a reviewer (human and/or separate AI pass) try to falsify the claimed outcome: missing edge cases, mismatched requirements, secrets, broken rollback, unsupported assumptions, maintainability risks. Reviewer independence is stronger when it uses the approved spec and diff rather than trusting the implementing agent's summary. An AI review supplements, not replaces, accountable approval.


### Standard evidence record

For each significant change, record: requirement or issue ID; test case; observed result; pass/fail; execution ID or CI link; code version/commit; environment; unresolved limitations. Never relabel an inconclusive or failed test as passed.

### What passing tests do not guarantee

A green suite cannot automatically establish good architecture, security, privacy, accessibility, resilience, cost efficiency, or that the business goal was valuable. Add focused controls for these concerns and use human review when risk warrants it.

## 8. Agent autonomy, permissions, and safe release

### Risk-based autonomy matrix

| Risk level | Typical scope | Allowed agent actions | Human gate |
| --- | --- | --- | --- |
| **Low** | Docs, isolated formatting, test fixture drafts | Edit branch, run checks, create PR | Review at merge as needed |
| **Medium** | Feature, adapter, integration, non-destructive database change | Plan, implement, test in staging, create PR | Approve behavior and merging |
| **High** | Production data, money, credentials, permissions, migrations, publishing schedules | Read-only investigation, proposed plan, isolated rehearsal | Explicit authorization before each high-impact action |

**Default safeguards**

- Do not commit secrets, tokens, raw customer data, or credential-bearing exports.
- Do not develop against production data when staging or fixtures are available.
- Use least-privilege credentials and limit tool/MCP scope.
- Preserve backups; practice restore when data integrity matters.
- Require reviewed migrations, rollback plans, and deployment checks.
- Protect branches and approval-required files/tests with repository controls.
- Do not silently weaken tests, disable logging, skip errors, or mark incomplete runs as successful.
- For AI/LLM functionality, validate structured output and handle repeated model failures explicitly.

### Autonomy is not the same as repository maturity

GitLab describes a progression from **Baseline** (autocomplete) through **Pair**, **Conductor** (one-task execution), **Orchestrator** (parallel agent work), to **Harness** (more agent execution under mature controls). Treat these as descriptions of working styles, **not levels every project should reach**. Your existing low/medium/high risk matrix remains the permission policy even in a mature repository.

Before increasing autonomy, assess four independent dimensions (0 = absent, 1 = basic, 2 = solid, 3 = optimized):

| Dimension | Evidence of at least level 2 (solid) |
| --- | --- |
| **CI and constraints** | Meaningful tests, lint, security checks, and protected checks run on PRs |
| **Context and documentation** | Clear agent instructions, canonical code, architecture and current status |
| **Testing depth** | Unit plus relevant contract, integration, acceptance or golden checks |
| **Review practice** | Review ownership, checklist and independent approval for higher-risk changes |

**Decision rule:** Do not scale autonomy or parallel agents merely because a model is capable. First strengthen the weakest dimension. No maturity score authorizes production writes or overrides permissions and risk-based human approval.

### Roles without unnecessary agent swarms

Use different *review perspectives*, not necessarily different simultaneous agents: (a) product/domain challenger for examples, (b) architect/planner for tradeoffs, (c) implementer for small test-driven changes, (d) adversarial tester/reviewer for holes. For small tasks, one agent can switch roles sequentially. Add separate agents only if independent context, parallelism, or measured quality benefits justify the added cost and coordination.


### Release sequence

`Review the diff → CI passes → confirm environment and backups → approve deployment → deploy → run smoke tests → monitor → document result or roll back.`

For n8n, **creating/editing a draft workflow is not the same as publishing a schedule**. Maintain an explicit publication approval gate and verify destination credentials before activation.

## 9. The learning and continuity system

The repository must allow a new agent to resume from files rather than a long prior chat.

| Artifact | Core question | When to update |
| --- | --- | --- |
| `STATUS.md` | What is the latest *verified* state? | Significant checkpoint, merge, incident |
| Handoff | What happened in this work period and what remains? | Context reset, agent transfer, milestone finish |
| Runbook | How do we safely repeat or recover an operation? | New operational procedure or incident lesson |
| ADR | Why was an important design choice made? | Architecture decisions and reversals |
| Regression test | What failure must never recur? | After an important bug or incident |
| `AGENTS.md` | What working rule should every agent consistently follow? | After recurring agent error or safety gap |

**Do not turn every chat into documentation.** Extract durable decisions, actionable next steps, and testable lessons. One concise current status file plus linked history is better than a pile of contradictory “latest” notes.

### Session learning log: private scratchpad to durable improvement

Use an optional local, git-ignored `AGENTS.local.md` or `docs/session-learnings.local.md` for temporary observations. Each entry should contain *problem → evidence → fix → should this become a permanent rule/test?*. Do **not** store secrets, private customer data or raw credentials in this file. Do not assume it is shared with future machines or collaborators.

At a checkpoint, promote only validated, broadly useful lessons into a canonical artifact: a regression fixture, CI rule, module instruction, ADR, or runbook. Review high-impact agent-instruction changes before merging them. Otherwise the local log becomes another competing source of truth.

### Repository maintenance (the 'garbage collection' loop)

Repository knowledge and controls deteriorate unless somebody maintains them. Use this cadence as a starting point, not a mandatory schedule:

| Frequency | Maintenance check | Agent's permitted output |
| --- | --- | --- |
| Every PR | Test deletions/weakening, coverage changes, docs affected by code changes | Flag discrepancies and propose a fix |
| Weekly or biweekly | Outdated TODOs, flaky checks, dependency advisories, stale examples | Open an issue or draft PR |
| Monthly | Verify `AGENTS.md` commands, ADR status, ownership, restore/runbook steps | Evidence-backed update proposal |
| After incident | Why did checks miss this? What recurrence test is needed? | New fixture/test and reviewed runbook revision |

Do not let a maintenance agent silently delete tests, auto-merge dependency changes, rewrite authoritative requirements, or make production changes. Maintenance is part of delivery quality, not cosmetic cleanup.


## 10. Measuring whether your process is improving

Track a handful of signals per feature or milestone:

| Signal | Interpretation | Caution |
| --- | --- | --- |
| Lead time: spec approved → verified completion | Speed of delivering reliable behavior | Segment by complexity |
| First-pass acceptance rate | Quality of shared understanding and initial implementation | Can be gamed by weak tests |
| Escaped defects / regressions | Failures discovered after merge or release | Low counts may reflect poor observability |
| Rework cycles per feature | Ambiguity and quality of initial work | Distinguish healthy iteration from avoidable rework |
| Human review time | Cost of supervision | Less review is not always better |
| Agent/API cost per accepted feature | Efficiency, not raw token throughput | Count test and recovery costs |
| Mean time to recover | Operational resilience | Use alongside incident impact |

Review trends monthly or after a few comparable tasks. Avoid optimizing lines of code, number of agents, or raw prompt tokens in isolation. Assess **verified useful outcomes per unit of total effort**, including review, failures and recovery. Measure whether the harness itself reduces repeated defects and unproductive context reconstruction.

---

# Part II — Copy-ready templates

The templates below are starter material. Adapt file names, actual commands, permissions and environment details before use.

## Template A — README.md

```markdown
# [Project name]

## Purpose
[Who uses this? What problem does it solve? What outcome matters?]

## Current state
See [STATUS.md](STATUS.md). Current implementation is in [src/](src/).

## Quick start
1. Install: [documented dependencies]
2. Configure: copy .env.example to local environment; never commit secrets
3. Run locally: [real command]
4. Run checks: [real validation/test command]

## Repository map
- AGENTS.md — coding-agent operating rules
- docs/ — product context, architecture and decisions
- specs/ — expected user-visible behavior
- src/ — canonical implementation
- tests/ — verification and fixtures
- operations/ — deployment, recovery and handoffs

## Before changing code
Read AGENTS.md, STATUS.md, the relevant spec, and related tests.
```

## Template B — AGENTS.md

```markdown
# AI coding agent instructions

## Mission
Implement small, reviewable changes that satisfy approved requirements.
Optimize for verified, maintainable behavior, not generated code volume.

## Read first
1. README.md
2. STATUS.md
3. Relevant specs, contracts and tests
4. Only the source files needed for the task

## Source of truth
- Canonical implementation: src/
- Approved behavior: specs/ and protected acceptance tests
- Business rules: config/
- Current project state: STATUS.md
- Prior decisions: docs/decisions/
If artifacts conflict, report the conflict; do not silently choose.

## Required workflow
1. Restate outcome, scope, risks and acceptance cases.
2. Propose a small plan before broad edits.
3. Add or identify a test that detects the intended behavior.
4. Prefer red -> green -> refactor in small increments.
5. Run focused checks, then the agreed regression suite.
6. Inspect unintended changes and report test evidence.
7. Ask an independent reviewer to challenge relevant changes against the approved spec.
8. Update STATUS.md or handoff only when state materially changes.

## Safety and permissions
- Do not read, print or commit secrets or production customer data.
- Do not delete assets, modify production data, deploy, publish schedules,
  change credentials or permissions without explicit authorization.
- Do not weaken protected tests or acceptance criteria without approval.
- Use staging/test data by default. Preserve existing work and backups.
- Work on a branch; open a PR for reviewable changes.
- Do not change CI gates or regenerate approved golden fixtures solely to make a build pass.
- Propose recurring improvements as reviewed tests, rules or docs; do not auto-merge agent-authored instructions.

## Definition of done
- Acceptance criteria satisfied; relevant tests pass.
- No unresolved critical failures, secret exposure or unauthorized changes.
- Diff and limitations explained; independent review findings and next steps recorded.

## Real commands
- Validate: [fill in]
- Test: [fill in]
- Build: [fill in]
```

## Template C — STATUS.md / current handoff

```markdown
# Project status — [date, timezone]

## Goal and active milestone
[Current objective and relevant issue/PR]

## Verified completed work
- [Change] — [commit/PR] — [test or execution evidence]

## Current state
- Canonical source: [path]
- Environment / branch: [details]
- Last verified test: [command, result, date]

## Blockers and known gaps
- [Problem] — [impact] — [owner / next action]

## Next three actions
1. [Action with success condition]
2. [Action with success condition]
3. [Action with success condition]

## Do not do
[Production, security, test or scope restrictions]

## Links
[Relevant specs, ADRs, issues, PRs, logs, previous handoff]
```

## Template D — Feature / task brief

```markdown
# Feature: [name]

## Outcome
As a [user], I need [capability] so that [business result].

## Current behavior
[What happens today; cite files or observations.]

## In scope / out of scope
In: [bounded changes]
Out: [non-goals]

## Example map
Rules: [business rules]
Examples: [normal, boundary, failure, retry]
Questions: [open ambiguities to resolve]

## Acceptance scenarios
Given [context]
When [event]
Then [observable expected outcome]

## Constraints
[Security, privacy, cost, API limits, compatibility, performance]

## Verification
[Tests and fixtures to add; checks to run; evidence required]

## Delivery and approval
[Allowed environment; PR reviewer; release boundary; rollback]
```

## Template E — Acceptance scenario and fixture

```gherkin
Feature: Accurate vacancy inventory coverage

Scenario: Incomplete inventory must not be reported as complete
  Given an official board advertises 20 vacancies
  And the monitor retrieves only 15 vacancies
  When the company scan is finalized
  Then coverage status must be "Incomplete"
  And a five-vacancy discrepancy must be recorded
  And no successful-completion alert may be sent
```

```json
{
  "name": "partial_vacancy_inventory",
  "advertised": 20,
  "retrieved": 15,
  "expected_status": "Incomplete",
  "expected_discrepancy": 5
}
```

**Fixture checklist:** Known inputs? Expected outcomes approved? Covers the failure path? Test actually uses this data? Confirmed red for a broken implementation? Repeatable without production dependencies?

## Template F — Architecture Decision Record (ADR)

```markdown
# ADR-00X: [Decision title]
Status: Proposed | Accepted | Superseded
Date: [date]

## Context
[Problem, constraints, why now]

## Options considered
- A: [pros / cons]
- B: [pros / cons]

## Decision
[What was chosen and why]

## Consequences
[New risks, costs, benefits, technical obligations]

## Revisit when
[Signals or conditions that would justify reconsideration]
```

## Template G — Operational runbook

```markdown
# Runbook: [operation or incident]

## When to use
[Trigger, symptoms, severity]

## Prerequisites and permissions
[Environment, credentials by name, required access]

## Procedure
1. [Safe diagnostic step]
2. [Corrective action]
3. [Verification step]

## Success criteria
[Specific observable outcomes]

## Failure handling / escalation
[When to stop; whom to notify; links to logs]

## Rollback / recovery
[How to undo or restore without losing evidence]

## Post-incident learning
[What status, tests, or docs must be updated]
```

## Template H — Pull request summary

```markdown
## Why
[Problem and intended user outcome]

## What changed
[Files, behavior, important design choices]

## Acceptance criteria
- [ ] [Scenario 1]
- [ ] [Scenario 2]

## Verification evidence
- [Command] — [pass/fail and output/CI link]
- [Staging/fixture execution] — [result]

## Risk and rollback
[Data, security, compatibility, cost, deployment risks]

## Human approval required
[Protected tests, high-impact actions, production release]
```

## Template I — Definition of Done

- [ ] The desired business outcome and non-goals are clear.
- [ ] Important normal, boundary, failure and retry examples are agreed.
- [ ] Critical behavior has independent acceptance criteria and tests.
- [ ] Tests detect missing or broken behavior (red where applicable).
- [ ] Focused, contract, integration and regression checks appropriate to risk pass.
- [ ] No protected acceptance tests were silently weakened.
- [ ] Data, secrets, permissions, error handling and operational impact were reviewed.
- [ ] Changes are reviewable, appropriately scoped and reversible.
- [ ] Evidence, limitations and unresolved risks are documented.
- [ ] Production deployment has the required authorization and post-release checks.
- [ ] Status, decisions, and runbooks are updated only where materially needed.

## Template J — Copy-ready agent prompts

**1. Understand and propose an example map**

> Read `README.md`, `AGENTS.md`, `STATUS.md`, and the relevant spec/tests. Do not modify files yet. Summarize the current behavior, intended user outcome, rules, three normal examples, three edge/failure examples, unresolved questions, and potential production/security risks. Identify which files are authoritative. Distinguish observations from assumptions.

**2. Create acceptance criteria before implementation**

> Using the approved examples, draft Given/When/Then acceptance scenarios and a test list ordered from smallest to highest risk. Identify fixtures, independent assertions, and which tests should initially fail. Do not infer expectations solely from current code. Ask for approval before changing protected behavior.

**3. Implement a small vertical slice**

> Implement only the next approved scenario. Predict the expected test failure and why, demonstrate red where applicable, make the smallest coherent change to go green, then refactor. Run focused and agreed regression checks. Do not change production resources, weaken acceptance tests or broaden scope. Report changed files, evidence and unresolved risks.

**4. Review and hand off**

> Review the diff against approved scenarios. Report what was verified, what was not tested, safety/maintenance concerns, test commands and results, and whether the change is suitable for a PR. Update `STATUS.md` with the current verified state and the next three actions. Do not assert production readiness or deploy without explicit approval.

---

## Template K — Independent adversarial review brief

```markdown
# Independent change review: [PR / change ID]

## Independent inputs
- Approved behavior and test cases: [links]
- Diff and relevant current source: [links]
- CI results and security checks: [links]

## Challenge the change
1. Which requirement or edge case could this implementation violate?
2. Which tests are weak, missing, deleted, or rewritten to pass?
3. What are the data, access-control, secret, migration, cost and failure-mode risks?
4. What differs from the approved architecture or documented decision?
5. Does evidence actually prove the stated outcome?

## Findings (severity, file, evidence)
- [Blocking / Non-blocking] [finding with reproducible evidence]

## Decision
- Approve / Request changes / Needs human domain validation
- What remains unverified: [...] 
```

## Template L — Session learning log (local / ignored)

```markdown
# Agent session learnings — local, not authoritative

## [Date] — [short problem]
- Situation and task: [...] 
- Symptom and evidence: [...] 
- Cause or uncertainty: [...] 
- Fix and command/test evidence: [...] 
- Promote to regression test, AGENTS.md, ADR or runbook? [proposal]
- Reviewed and promoted? [yes/no, link]
```

## Template M — Minimal CI quality-gate checklist

```markdown
# CI gate for proposed changes
- [ ] Lint/types/schema validation runs with a failing exit code on errors.
- [ ] Deterministic unit/contract tests run and block on failure.
- [ ] Critical acceptance cases cannot be weakened without review.
- [ ] Secrets and relevant dependencies are checked.
- [ ] Generated artifacts, when committed, match canonical source.
- [ ] Test results and failures are retained as inspectable logs/artifacts.
- [ ] Deployment uses a separate permission/approval gate.
- [ ] A reviewer is assigned for high-risk file paths.
```

## Template N — Repository maintenance and harness review

```markdown
# Monthly repository / harness review — [date]

## Inputs
- CI trend, flaky tests, security/dependency alerts, recent incidents
- AGENTS.md and actual test/build commands
- Changed source files and related docs/contracts/fixtures

## Findings
| Finding | Risk | Evidence | Proposed improvement | Owner |
| --- | --- | --- | --- | --- |
| [...] | [...] | [...] | [...] | [...] |

## Recommended changes
1. [Highest-impact permanent guardrail]
2. [Test or documentation repair]
3. [Low-value instructions or artifacts to retire after review]

## Approval
No automatic deletion, test weakening, deployment, or merge. Record approved PRs.
```


# Part III — Adoption guide and practical reference

## 11. A realistic adoption plan for a new project

**Day 1 — Establish foundations.** Create `README.md`, `AGENTS.md`, `STATUS.md`, a canonical source directory, a test directory, a non-secret environment template, and one reproducible check. Confirm branch and deployment permissions.

**First feature — Prove the workflow.** Example-map one real feature. Agree on two success scenarios and two failure scenarios. Write fixtures and acceptance checks; implement in a small vertical slice; create a reviewable PR.

**Next 2–3 features — Stabilize.** Add CI to run fast checks. Extract repeated conventions into agent instructions. Create an ADR for a material design decision. Start a lightweight handoff and review time/cost per completed feature.

**Before production — Harden.** Isolate environments, test backup/restore, check secrets and permissions, add failure/retry coverage, document monitoring/rollback procedures, and establish explicit release approval.

**After the first incident — Learn.** Record what failed, why existing checks missed it, and what permanent test, rule, contract or runbook update prevents recurrence.

### Four-week adoption sprint (optional)

| Week | Focus | Concrete proof before progressing |
| --- | --- | --- |
| **1. Orient** | Canonical source; accurate README/AGENTS/STATUS; real test commands | A fresh agent identifies current files, boundaries and how to run checks |
| **2. Verify** | Write one approved acceptance scenario; characterize a legacy behavior; add golden fixture where useful | Known broken behavior fails; correct behavior passes without production data |
| **3. Enforce** | Make fast tests, secret checks and contract tests run on every PR; add reviewer checklist | A deliberately broken test blocks the PR; unsafe change requires approval |
| **4. Sustain** | Run a separate adversarial review; add learning-log promotion and maintenance checklist | Next agent resumes from files; recurring problem is converted into lasting control |

For tiny prototypes, compress the steps. For high-risk systems, complete additional security, privacy, data-integrity and restore checks before increasing autonomy.


## 12. Common failure modes and their correction

| Anti-pattern | Why it fails | Better approach |
| --- | --- | --- |
| “Build the whole app” prompt | Ambiguity and large unreviewable changes | One feature with examples and gates |
| Prompt-only guardrails | Agent can ignore safety conventions without a failing check | Enforce critical rules through CI and access control |
| AI implementation self-approved | Shared blind spots survive superficial review | Separate adversarial review against approved behavior |
| Snapshot blindly regenerated | An incorrect output becomes the new expected result | Review golden-fixture changes and their business meaning |
| Maintenance agent auto-merges changes | A housekeeping action can silently change behavior | Issues/draft PRs, CI and human approval |
| Hundreds of pages of agent context | Instruction conflicts and poor retrieval | Concise entry points with targeted links |
| Multiple versions labeled “current” | Agent edits obsolete artifacts | Canonical source plus history/archive |
| Agent invents tests after copying implementation | Tests may validate the wrong intention | Human-approved behavior and independent assertions |
| Tests weakened to get green | Breaks the contract | Protect critical tests and require review |
| All tests are slow end-to-end tests | Brittle and costly iteration | Balanced unit, contract, integration, acceptance checks |
| Agent claims “done” without evidence | Failures are hidden | CI result, execution IDs and explicit limitations |
| Autonomous production writes | High blast radius | Least privilege, staging, backups, human approval |
| Handoffs every five minutes | Documentation noise | Update at material checkpoints |
| Focus on token use alone | Misses human review and rework cost | Cost per *accepted, verified* feature |

## 13. Scoring your repository: ten readiness questions

Score **0 = no**, **1 = partial**, **2 = yes with evidence** (20 maximum).

| Area | Question |
| --- | --- |
| Purpose | Can an unfamiliar agent explain the business outcome? |
| Navigation | Can it find authoritative specs and current source quickly? |
| Instructions | Are working rules and forbidden actions clear? |
| Contracts | Are important interfaces and error states explicit? |
| Examples | Are critical scenarios described in observable business terms? |
| Tests | Can the agent automatically verify the key behaviors? |
| Reproducibility | Can another session run the same checks? |
| Safety | Are secrets, production data and destructive actions protected by real controls? |
| Continuity | Can a fresh session continue without relying on chat history? |
| Operations | Are release, monitoring, recovery and rollback documented? |

**Interpretation:** 0–8 = establish foundations; 9–15 = strengthen verification and controls; 16–20 = strong operating foundation. This is a self-assessment heuristic, not a formal certification; high-risk projects still need domain-specific controls.

### Four-dimensional maturity assessment (supplement to the 20-point score)

Score each dimension from **0 to 3** using observable evidence. These are separate from the ten-question readiness checklist, which measures the broad foundations.

| Dimension | 0 — absent | 1 — basic | 2 — solid | 3 — optimized |
| --- | --- | --- | --- | --- |
| CI and constraints | No automated checks | Some CI without reliable gates | Tests, lint, secrets and relevant security gates | Risk-specific architectural/contract enforcement |
| Context and docs | No dependable project guide | Basic README or vague instructions | Authoritative source map, working commands, decisions | Scoped context, verified freshness and handoff hygiene |
| Testing depth | No useful tests | Basic unit tests | Appropriate integration, acceptance and golden cases | Strong characterization, failure-mode and regression coverage |
| Review practice | No review | Informal review | Named reviewer, checklist and high-risk ownership | Independent adversarial checks and measured outcomes |

**Autonomy gate:** Any dimension below 2 is a reason to strengthen the harness before attempting sustained autonomous or parallel development. Passing all four does not exempt a specific task from its risk-level approvals. Treat this as a practical adaptation of GitLab's maturity grid, not an audited certification.


## 14. Glossary for non-technical project owners

- **Acceptance criterion:** A statement of what the system must demonstrably do.
- **Acceptance test:** A check that confirms a user-relevant behavior.
- **Fixture:** Prepared sample data or environment used by a test.
- **Characterization test:** A test capturing how existing software currently behaves, especially before refactoring.
- **Golden fixture:** A reviewed expected output stored for comparison with future results.
- **Harness:** Project context, enforceable constraints, and recurring maintenance that support reliable agent work.
- **Adversarial review:** A deliberately critical review designed to find incorrect assumptions, missing cases, and hidden risks.
- **Agent Skill:** A reusable instruction-based workflow for a particular task; distinct from access to live external systems.
- **Maturity gate:** Evidence that foundational controls are ready before increasing automation or autonomy.
- **Assertion:** A specific expectation a test checks.
- **Red/Green/Refactor:** Show missing behavior through a failing test; implement until passing; improve the code while preserving behavior.
- **Contract:** An agreement about inputs, outputs, and error conditions across components.
- **CI (continuous integration):** Automated checks that run when code changes are proposed or merged.
- **PR (pull request):** A proposed set of changes submitted for review before merging.
- **ADR:** A short record explaining an important architecture decision and its tradeoffs.
- **Handoff:** A snapshot of verified work, open issues, and next actions for another session or person.
- **Runbook:** Repeatable instructions to operate, diagnose, or recover a system.
- **Idempotency:** Repeating an operation safely without creating duplicate effects.
- **Staging:** A test environment separated from real production users and data.

## 15. Final operating standard

A project is genuinely AI-ready when a new agent can **orient**, **make one bounded change**, **prove the change**, **explain the evidence**, and **leave behind enough context for the next session**—without exposing secrets or changing production without authorization.

**Remember:** Repository quality is not measured by the number of folders or markdown documents. It is measured by whether the team repeatedly produces the *right behavior*, with credible evidence, at acceptable cost and risk.

---

### Sources and attribution

- [GitLab Engineering — AI-Assisted Development Playbook](https://handbook.gitlab.com/handbook/engineering/workflow/ai-assisted-development/), consulted December 1, 2026 (GitLab's harness, tests, autonomy and maintenance models).
- `n8n-job-monitor` GitHub repository (example of contract-first workflows, milestone evidence, operational runbooks, and safe publication controls).
- Supplied Dave Farley transcript discussing executable specifications and acceptance-test-driven development.
- Supplied EXACT Coding interview transcript discussing example mapping, predictive TDD, refactoring and experimental evaluation.

**Interpretation:** This playbook is a practical synthesis, not an official GitLab standard or a formally validated methodology. In particular, hard test-first rules should be applied proportionately; a passing suite is only evidence for covered scenarios; and autonomy requires independent controls, not merely well-written prompts.

### Version history

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | November 2026 | Initial operating framework, repo map, nine-phase workflow, templates A–J |
| **1.1** | **December 1, 2026** | Integrated GitLab-style harness, CI gates, characterization/golden tests, review, maturity, learning and maintenance; templates K–N |

