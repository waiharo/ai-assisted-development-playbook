# AI-Assisted Software Development

## A practical operating playbook for reliable, scalable projects

**Version:** 1.4

**Updated:** December 31, 2026

**Licence:** © 2026 Kamau Waiharo. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); reuse and adapt with credit.

**Audience:** Founders, product owners, non-technical builders, developers, and teams working with AI coding agents

**Applies to:** Codex, Claude Code, GitHub Copilot, n8n automation projects, Python applications, web applications, and similar agent-assisted workflows

> **Operating principle.** Optimize for *verified, useful progress* rather than code generation speed. Humans own intent and high-impact decisions; agents perform bounded work; automated checks supply evidence of correctness.

---

## How to use this playbook

- **Starting a new project?** Use Sections 1 to 4, the minimum repository tree, and Templates A to C in Appendix B.
- **Building a new feature?** Follow Sections 5 to 7 and Templates D and E, then the Definition of Done.
- **Preparing for production?** Use Sections 7 to 10, Templates F to I and K to N, and both readiness scorecards.
- **Coordinating a growing project?** Choose a model in Section 1, define work ownership in Sections 2 and 3 and Appendix A, and apply Templates O and P.
- **Restarting an agent session?** Read `STATUS.md`, the authoritative work record, the active spec and latest evidence; use Section 9 and Template Q.

The following are *recommended practices*, not mandatory bureaucracy. Scale the process to the risk and complexity of the task.

**What changed in v1.4.** The playbook is now licensed under CC BY 4.0, and its prose is plainer. Section 5 says what test-first means here, and Section 8 says to keep rollback possible until a new version is proven. The Non-negotiables box merges the three rules about false sources of permission into one, so it has four rules. Section 9 adds an index of promoted lessons and evidence-based refactoring candidates to the monthly review, and Template N records both. Template I gains two refactoring checks, Section 12 adds the failure mode of a refactor bundled with a behavior change, and Appendix C becomes a generic tracked product handoff. No rule is removed; see the version history.

## Guide at a glance

| Part | Contents | Use it when |
| --- | --- | --- |
| **Part I, operating framework** | Principles, non-negotiables, operating models, repository design, development loop, tests, safety and continuity | Designing or improving your delivery process |
| **Part II, adoption guide** | Rollout plan, anti-patterns, scorecards, glossary | Applying the framework over time |
| **Appendix A, scaling to parallel work** | Information ownership for tracked projects, issue lifecycle and claims, tracker outage and reconciliation, workflow rehearsal, coordination readiness | A project reaches Grow it or Scale it, or more than one agent or person works at once |
| **Appendix B, copy-ready templates** | Templates A to R, split into a starter set and an add-later set | Starting a repo or instructing an agent |
| **Appendix C, worked examples** | A design case for a tracked product handoff | Seeing a tracked operating model applied |

# Part I — The operating framework

## 1. The one-page model

A reliable AI-assisted development process has six capabilities. Use them as a checklist to spot gaps; the work itself runs through the nine phases in Section 5.

| Capability | Question to answer | Typical asset or record |
| --- | --- | --- |
| **Understand** | What problem are we solving, and what matters? | `README.md`, `docs/`, `specs/` |
| **Coordinate** | Which approved work is ready, who owns it, and what blocks progress? | Task brief or backlog, milestones and workflow status as needed |
| **Execute** | What may the agent change, and how should it work? | `AGENTS.md`, task brief, canonical source |
| **Verify** | How can we independently tell if it works? | `tests/`, fixtures, CI, acceptance criteria |
| **Operate** | How is the system released, observed, and recovered? | `operations/`, deployment controls |
| **Learn** | What should the next agent or developer know? | `STATUS.md`, handoffs, decision records, new tests |

**The operating loop**

```text
0 PREPARE → 1 UNDERSTAND → 2 EXAMPLE-MAP → 3 SPECIFY → 4 PLAN
    ↑                                                      ↓
8 LEARN AND HAND OFF ← 7 REVIEW AND RELEASE ← 6 VERIFY ← 5 BUILD
```

These are the nine phases of Section 5. Operating the released system follows phase 7, through the release sequence in Section 8 and your runbooks. That covers monitoring, recovery and rollback.

**The short version.** Work on one behavior at a time. Agree on examples, make a test that detects the missing behavior, implement, verify, review, commit, and update relevant project knowledge.

### The three accountable roles

| Role | Owns | Can delegate |
| --- | --- | --- |
| **Human product owner / domain expert** | The outcome, priorities, business rules, acceptable risk, acceptance of behavior and significant decisions | Example generation, draft specs, exploratory research, routine coordination |
| **AI coding agent** | Bounded implementation, test execution, diagnosis, draft documentation and authorized work-record updates | Subtasks within approved permissions |
| **Independent controls** | Gatekeeping through tests, permissions, CI, protected branches, and release approval | Mechanical checks, audit logs, comparison to approved criteria |

For a solo founder, one person may fulfill the product-owner and reviewer roles. Independence then comes from preapproved tests, isolated environments, automated checks, and, for high-risk changes, outside review.

### Four development operating models

Every model runs agents with durable context, bounded permissions, tests and review. Models 2 to 4 add a work tracker. This guide uses GitHub as the reference implementation, with its issues, milestones, pull requests (PRs) and Projects. Other trackers, GitLab, or repository-based task records can meet the same needs.

| Model | For | What you set up | Move up when | Stay here if |
| --- | --- | --- | --- | --- |
| 1 — Try it (AI-first) | Disposable experiments, proofs of concept, small scripts | An AI-ready repository: specifications, instructions, version control and tests; a task brief and a concise local checkpoint; Git for changes worth retaining | A fresh agent can find the requirements and run the checks, and the work now needs a maintained backlog | The work may be thrown away, or nothing depends on it yet |
| 2 — Keep it (lightweight tracking) | Maintained skills, automations, internal tools | Everything in Try it, plus a small issue backlog or versioned task list with milestones, priorities and dependencies; PRs and checks where useful | Correct task selection, real linkage and triage are demonstrated, and you need roadmap, dependency or release visibility | One person maintains it, and it has no release schedule or cross-dependencies |
| 3 — Grow it (integrated hybrid) | Long-lived products, integrations, dependencies, multiple releases or frequent handoffs | Everything in Keep it, plus one live issue tracker, milestones and one shared board or roadmap with release views; PRs, CI, explicit ownership, continuity and a verified review policy | Relevant workflow acceptance cases and actual settings are verified, an owner-invoked agent manages routine work, and recurring overhead justifies an add-on below | One active agent, and tracking overhead is acceptable without automation |
| 4 — Scale it (highly automated hybrid) | Mature workflows with recurring coordination or parallel work that warrants investment | Grow it plus one or more add-ons, each adopted only with its own evidence | Each add-on has its own gate | No add-on has evidence that it saves effort safely |
| 4a — Workflow automation | Recurring tracker updates, reports and reminders | Event-driven updates, reports and reminders with scoped permissions | Recurring overhead or errors justify help, and retry, idempotency, audit and recovery checks pass | Manual updates are cheap and rare |
| 4b — Bounded autonomous agents | Background or scheduled implementation | Background or scheduled implementation within delegated work and cost limits | The harness is mature, automation is stable, and explicit limits, stop conditions and recovery are tested in a pilot | Interactive, owner-invoked agents keep up with the work |
| 4c — Parallel and multi-agent work | Parallel tasks and cross-project (portfolio) visibility | Several agents or operators working at once | Parallelizable work is demonstrated, with explicit ownership and locking or scheduling, isolation, review, conflict handling and recovery | Work is sequential, or one agent keeps up |

Use the least complex model that covers the project's current needs, and stop at the model that works. Each model has a trade-off. Try it needs little setup, but reconstructing priorities and work state gets expensive as work grows. Keep it is easy to maintain but gives limited roadmap and dependency visibility. Grow it costs more setup and coordination but gains visibility, continuity and traceability. Scale it adds permissions, cost and recovery complexity, so justify each add-on with evidence. Try it is a poor fit when work needs reliable release coordination or audit history. Grow it is disproportionate for uncommitted prototypes with constantly changing scope. Scale it requires demonstrated stable controls and operational ownership. Native tracker features such as auto-add and simple status updates belong to Grow it; add-on 4a means further custom automation, and 4b goes beyond interactive, owner-invoked task selection. No model or add-on grants extra permission or bypasses the maturity and risk gates (see Non-negotiables in Section 2). A solo founder can use Grow it with one coding agent and lightweight triage. Templates O and P and Section 11 explain how to adopt and evolve the model; Appendix A covers the coordination detail for Grow it and Scale it.

For a hybrid project, the owner establishes intent and priorities; agents carry out authorized work; the tracker records decisions, work ownership and progress; versioned source, checks and reviews provide independent evidence. Use the tracker directly rather than duplicating its backlog in the repository or a conversation.

## 2. Seven foundational principles

1. **Context is durable.** Put decisions, constraints, workflows, and verified state in version-controlled artifacts, not only in chat history.
2. **Intent precedes implementation.** Agree on business behavior before discussing code or preferred tools.
3. **Examples make ambiguity visible.** Use concrete normal, edge, and failure cases; convert important examples into automated checks.
4. **One authoritative source.** Clearly identify current code, current rules, approved acceptance criteria, and current status. Historical bundles are evidence, not competing truth.
5. **Make small, reversible changes.** Favor one coherent behavior per iteration and reviewable pull requests over sweeping rewrites.
6. **Trust evidence, not completion claims.** A green test is evidence only for what that test actually covers. Review security, maintainability, data integrity, and operations separately.
7. **Grant autonomy in proportion to risk.** Documentation changes and isolated prototypes are not the same as production migrations, payment logic, or credential changes.

### Non-negotiables

These rules hold at every operating model, risk level and maturity score. Later sections apply them in context; this is the one place they are stated together.

1. **Only an explicit decision by the right person grants authority.** Three things look like permission but are not:
    - **Instructions.** An instruction file, issue, Skill or prompt grants no access. Enforced permissions and access controls are the boundary.
    - **Checks.** A green test, CI run or AI review is evidence only for what it covers at that commit. It does not approve a merge or a release.
    - **Scores and labels.** Maturity scores, operating models and their add-ons never authorize production writes or override the risk matrix.
2. **Merge and release are separate decisions,** each explicitly authorized against current-head evidence.
3. **Never silently weaken a control to make work pass.** Controls include tests, acceptance criteria, golden fixtures, CI gates and logging.
4. **One authoritative home per type of information.** When sources disagree, reconcile them; do not silently choose.

### Authoritative information ownership

Choose one authoritative home for each type of information before adding a tracker. Cross-link related evidence and avoid maintaining the same status in several systems. For tracked projects, Appendix A lists the default home for each type of information.

`STATUS.md` may maintain current work for a repository-only project. Once a live tracker owns it, keep the status file as a navigation pointer and stable handoff context. An issue may clarify a feature's acceptance examples, but changing an approved business rule requires the corresponding specification decision and tests. Where artifacts disagree, establish the current authoritative state and reconcile the conflicting references; escalate actual product or risk decisions.

### Two reinforcing loops

The **delivery loop** produces software through the nine phases in Section 5. The **learning loop** improves how software is produced. Its steps are to observe, diagnose, document, and add a guardrail or test. Three ideas from the principles keep both loops working:

- **The repository is the agent's environment and memory.** Documentation, policies, code, tests and tools form the environment agents work in. Stable principles, evolving decisions and temporary task context have separate homes, so context survives session resets (principle 1).
- **A specification is a contract.** Describe *what* must happen using observable outcomes; leave design choices open unless there is a necessary constraint (principles 2 and 3).
- **The agent is a controlled system.** Compare desired with actual behavior through tests and observations; short feedback loops make divergence cheaper to correct (principle 6).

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

**Design rule.** Treat instructions as guidance, automated checks as evidence, and access controls as the actual boundary. None substitutes for the others. GitLab's [AI-Assisted Development Playbook](https://handbook.gitlab.com/handbook/engineering/workflow/ai-assisted-development/) is a useful reference for this model; the practices below adapt it for small teams, founders, and tools beyond GitLab.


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

**Source-of-truth rule.** `src/` is current source, `tests/` expresses protected checks, `config/` contains authoritative rules, and generated exports are outputs. Historical milestone folders must be labeled as historical or archived. A Git commit also records history; you do not need duplicate full code snapshots for every session.

### C. What each document must do

| Document | Must answer | Avoid |
| --- | --- | --- |
| `README.md` | What is this, how do I run it, where do I look? | Full development diary |
| `AGENTS.md` | How should an agent work, test, and stay safe? | Huge transcripts or duplicate specs |
| `STATUS.md` | Where is the verified state and next work? | Long procedures or a parallel live backlog |
| `specs/` | What business behavior is required? | Unnecessary implementation coupling |
| `docs/decisions/` | Why was this architecture chosen? | Routine progress chatter |
| `tests/` | What claims can be mechanically verified? | Tests derived only from current code behavior |
| `operations/runbooks/` | How do I perform/recover a repeatable operation? | Unfinished feature descriptions |
| `operations/handoffs/` | What was done, what remains, with what evidence? | Permanent policy duplicated from `AGENTS.md` |

### D. Scale the work-management structure

Add tracking structure only as far as the operating model in Section 1 requires. Appendix A lists useful additions, and what to avoid, at each size of project.

**Conflict rule.** When sources disagree, identify the authoritative record and reconcile stale factual references with evidence. Escalate unresolved conflicts over intended behavior, scope or risk to the owner. Technical security boundaries and explicit user authorizations govern allowed actions. Approved specs govern intended behavior; current code reveals actual behavior; tests are evidence, not infallible truth.

## 4. Layered context and agent instructions

Context differs by how long it lasts and where it applies. Give each kind one home:

| Layer | Examples | Where it lives | Maintenance pattern |
| --- | --- | --- | --- |
| **Stable** | Architecture, security boundaries, coding style, build and test commands | Repository docs and a concise root `AGENTS.md`; module instructions only where a subproject genuinely differs (for example, a Python service versus n8n workflow exports) | Update after deliberate decisions |
| **Evolving** | Current milestones, open incidents, tradeoffs, dependencies | The work tracker or `STATUS.md`, plus decision records | Update at meaningful checkpoints |
| **Task-specific** | Objective, non-goals, approved behavior, acceptance scenarios, allowed files, evidence | The issue or task brief | Include in issue or task brief |

User-wide, or global, settings hold personal defaults such as communication style; never put project secrets or architecture there.

Keep root `AGENTS.md` short and operational. Where different agents need native files, such as `CLAUDE.md` or GitHub Copilot instructions, refer to shared canonical documentation rather than copying conflicting policies.

**A good agent entry sequence.** Read `README.md`, then `AGENTS.md`, then `STATUS.md`. Then read the authoritative task or issue and any existing branch or PR, then the relevant spec and tests, and then only the files needed for the current task. Before selecting new work, verify the actual remote and working tree, and inspect ownership and the latest review and check evidence.

**Permissions.** Follow the default permission progression and risk matrix in Section 8.

**Agent Skills versus tool integrations.** Use a Skill for a reusable procedure, such as acceptance-test planning or PR review. Use a connector or MCP tool when live access to a service is required. A Skill is not permission to access or modify that service. Grant and review tool permissions separately.

**Keep context focused.** Retrieve relevant files instead of pasting the entire repo. Preserve test logs as artifacts, but show the agent concise failure summaries and links so it can investigate as needed. Use a planning phase before broad implementation so exploratory context does not distract the execution phase.


## 5. The development workflow: 9 phases with quality gates

| Phase | Human / owner | AI agent | Exit gate and evidence |
| --- | --- | --- | --- |
| **0. Prepare** | Define environment, operating model and acceptable risk | Read repo, inspect status, live work records and commands | Correct branch and work ownership; no secret exposure; baseline checks known |
| **1. Understand** | State business problem and user outcome | Summarize current behavior, gaps, assumptions | One clear outcome and explicit non-goals |
| **2. Example-map** | Approve rules, examples, questions | Propose normal, boundary, failure cases | Key ambiguities resolved or logged |
| **3. Specify** | Approve expected outcomes | Draft BDD-style scenarios and test list | Testable acceptance criteria, independent of implementation |
| **4. Plan** | Approve scope and high-risk actions | Identify files, dependencies, readiness and incremental steps | Small plan, confirmed claim or task ownership, rollback idea, tests to run |
| **5. Build** | Review exceptions | Predict red; write failing test; implement green; refactor | Focused tests pass; test intent not weakened |
| **6. Verify** | Judge value and material risks | Run unit, contract, integration, acceptance and regression checks | Results, failures and limitations recorded |
| **7. Review and release** | Approve material changes, merge policy and production | Explain diff, obtain adversarial review, create or update PR, execute authorized merge/release checklist | Current-head evidence and review pass; merge and release authorizations recorded separately as applicable |
| **8. Learn and hand off** | Confirm priorities | Reconcile task closure, dependents, checkpoint, ADRs and runbooks as needed | Next session can resume without chat memory; live evidence gates remain open if incomplete |

### Resuming and selecting work

At each session start, resume actionable owned work or an existing PR first. If it is waiting on an external condition, record the wait and continue safe independent work. Otherwise, choose an approved, unblocked item by agreed priority, and check that its scope, acceptance and dependencies remain valid. Do not take another person's work or assume an ambiguous claim is yours. Projects that track work in an issue tracker follow the lifecycle, claim and dependency rules in Appendix A.

### Small-change discipline

Prefer a **vertical slice**, which is one coherent user-visible behavior with its implementation and verification. Do not split work into purely technical chunks that cannot be tested meaningfully. Work within a branch, inspect unexpected diffs, and commit at verified checkpoints.

**Red, green, refactor.** First demonstrate a test can detect the missing or broken behavior. Then implement the minimum functionality; finally simplify the design without changing behavior. For exploratory prototypes, discovery can precede formal tests, but important learned behavior should become testable before release. Test-first here means acceptance tests from approved examples, at the level of observable behavior and scaled to risk, not unit tests for everything. Shape interfaces around how real callers use them, test through those public boundaries, and do not add indirection only to make code testable.

**Predictive TDD.** Before executing a test, the agent states the expected result and reason. A surprising outcome becomes a diagnostic clue, not an invitation to change the assertion until it passes.

### Decision: which tasks need example mapping?

| Task type | Suggested ceremony |
| --- | --- |
| Typo, formatting, trivial documentation | Direct edit and quick validation |
| Small deterministic rule | One or two scenarios and focused tests |
| New feature, integration, external API | Example map, accepted scenarios, incremental tests |
| Payments, personal data, permissions, migration, production scheduling | Full risk review, explicit acceptance, staging tests, independent approval |

## 6. Turning example maps into executable specifications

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

Illustrative fixture. Adapt the field names to the project's actual contract.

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

Use fast tests frequently, expensive tests selectively, and risk-based end-to-end coverage. Protect critical acceptance criteria. An agent may propose modifications, but an authorized reviewer must accept material changes. Branch protection and CI enforce this better than prompts alone.

### Characterization tests and golden fixtures

These complement acceptance tests, but answer different questions:

| Technique | Question | When to use | Important limitation |
| --- | --- | --- | --- |
| **Acceptance test** | Does the system deliver the intended behavior? | New feature or changed business rule | Misses unspecified scenarios |
| **Characterization test** | What does the existing system do today? | Before refactoring or replacing legacy logic | May preserve an existing bug; review intended behavior separately |
| **Golden-fixture test** | Does output match an approved reference result? | Normalized JSON, API payloads, prompts, notification templates | Can be brittle when output contains timestamps, nondeterminism, or irrelevant formatting |

**Example.** Before changing an n8n vacancy normalizer, save representative existing normalized outputs as *reviewed* golden fixtures. Run the old and new implementations against the same inputs; a diff should trigger investigation. For AI-generated text, avoid requiring exact wording; validate stable fields, factual grounding, schema, and task-relevant properties instead.

**Protection.** Agents may propose regenerating golden files or rewriting tests, but changes that alter accepted behavior require review. A snapshot update is not proof that the new output is correct.

### Minimum CI enforcement and review gates

For a growing project, configure automated checks on every proposed change, such as a pull or merge request:

1. **Basic validity.** Formatter/linter, type checks, required file/schema validation and fast tests.
2. **Safety.** Secret scanning and relevant dependency/security checks, with permissions scoped to what CI needs.
3. **Behavior.** Protected unit, contract and acceptance scenarios. Flag removal or weakening of critical cases.
4. **Artifacts.** Verify generated files match canonical source if generated outputs are committed.
5. **Review.** Require an authorized reviewer for sensitive paths such as auth, production deployment, business rules and protected tests.

**Guardrail nuance.** A raw test-count threshold is a useful warning but a weak hard gate. Valid refactoring can reduce test counts without reducing coverage. Prefer protecting named critical scenarios and requiring explicit review of deleted tests; use test-count or coverage changes as review signals, not as proxies for correctness.

```text
Change proposed → fast tests + safety + contracts
       ├── fail → agent investigates and fixes
       └── pass → independent risk-based review
                        ├── findings → repair/retest
                        └── approved → merge; release separately if required
```

**Adversarial review.** Have a reviewer, a person or a separate AI pass or both, try to falsify the claimed outcome. Look for missing edge cases, mismatched requirements, secrets, broken rollback, unsupported assumptions and maintainability risks. Reviewer independence is stronger when it uses the approved spec and diff rather than trusting the implementing agent's summary. An AI review adds to accountable approval and does not replace it.


### Verifying work-management and merge controls

Check the real settings: target branch, required check names, permissions, repository visibility and account capabilities. Where supported, use protected branches or equivalent rules. These include feature-branch PRs, named required checks that actually run the relevant tests, no destructive pushes, and review and approval rules. A successful or skipped status, or a manual checklist alone, does not prove the intended test ran.

- **Prove the gate once.** On an authorized disposable branch or repository, show that a deliberately failing required check blocks an unauthorized merge, then restore the check. Confirm review and approval behavior separately.
- **Evidence is per head.** Record actual results at the current PR head; revalidate if the head or relevant base changes. Run credentialed checks only in a trusted test environment.
- **Without platform enforcement or distinct reviewers.** The owner may adopt an explicitly documented manual review and merge policy, subject to risk and applicable obligations. Disclose the limitation, record the approved alternative and demonstrate it.
- **Never** silently weaken rules or use an administrator bypass to declare the gate passed. No automated test or AI reviewer grants release authority.

To rehearse the development workflow itself, use the workflow acceptance scenarios in Appendix A and Template R. They cover resuming owned work, conflicting claims, tracker outages and stale approvals.

### Standard evidence record

For each significant change, record the requirement or issue ID, test case, observed result (pass/fail/blocked/unrun), execution ID or CI link, code version/commit, environment, review and unresolved limitations. Never relabel an inconclusive or failed test as passed.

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

- Follow the default permission progression: read-only discovery first; write to a feature branch; test against fake or staging data; open a pull request; obtain approval for production, deletion, publication, secrets, permissions, or irreversible changes. Instructions do not replace enforced access controls (see Non-negotiables).
- Do not commit secrets, tokens, raw customer data, or credential-bearing exports.
- Do not develop against production data when staging or fixtures are available.
- Use least-privilege credentials and limit tool/MCP scope.
- Preserve backups; practice restore when data integrity matters.
- Require reviewed migrations, rollback plans, and deployment checks.
- Protect branches and approval-required files/tests with repository controls.
- Do not silently weaken tests, disable logging, skip errors, or mark incomplete runs as successful.
- For AI/LLM functionality, validate structured output and handle repeated model failures explicitly.

### Delegation, claim ownership and merge authority

Set the default decision boundary once for each project, record the authorized repository and environment and apply the risk matrix to each change. An issue or instruction file grants no service permissions (Non-negotiable 1).

| Decision or action | Recommended authority |
| --- | --- |
| Routine work: inspect code and work records; resume or select eligible work; make routine implementation decisions; create branches and PRs; write tests; diagnose and correct defects; maintain docs; update the applicable issue or tracker | Agent within delegated scope and approved environment |
| Change product priorities, committed scope, business rules, accepted architecture, material contracts or protected tests | Owner-approved decision with evidence and appropriate regression coverage |
| Add access, live credentials, spending beyond budget, destructive actions, production data or deployment | Specific owner authorization or an explicitly authorized operation under the risk matrix |
| Merge a reviewed PR | Owner or expressly delegated actor following recorded policy; current-head evidence and applicable human approval |
| Publish a release | Separately authorized by the owner under the release checklist |

An AI review can provide independent evidence when conducted from fresh context using approved requirements and the actual diff. It does not substitute for a required distinct authorized human approval. A solo maintainer can approve a change using the documented review path the repository supports; do not represent manual approval as a platform-enforced distinct-reviewer check. Confirm that ongoing approval applies to the actual head before merging. Do not force-push, overwrite another operator's changes or bypass required checks. Keep a reviewed PR prepared where approval is pending and make independent progress where safe.

### Autonomy is not the same as repository maturity

Working styles and repository maturity are not permission levels. The low, medium and high risk matrix remains the permission policy even in a mature repository.

Before increasing autonomy, assess four independent dimensions (0 = absent, 1 = basic, 2 = solid, 3 = optimized):

| Dimension | Evidence of at least level 2 (solid) |
| --- | --- |
| **CI and constraints** | Meaningful tests, lint, security checks, and protected checks run on PRs |
| **Context and documentation** | Clear agent instructions, canonical code, architecture and current status |
| **Testing depth** | Unit plus relevant contract, integration, acceptance or golden checks |
| **Review practice** | Review ownership, checklist and independent approval for higher-risk changes |

**Decision rule.** Do not scale autonomy or parallel agents merely because a model is capable. First strengthen the weakest dimension. No maturity score grants authority (Non-negotiable 1).

### Roles without unnecessary agent swarms

Use different *review perspectives*, not necessarily different simultaneous agents: (a) product/domain challenger for examples, (b) architect/planner for tradeoffs, (c) implementer for small test-driven changes, (d) adversarial tester/reviewer for holes. For small tasks, one agent can switch roles sequentially. Add separate agents only if independent context, parallelism, or measured quality benefits justify the added cost and coordination.


### Release sequence

Review the diff, confirm that CI passes, confirm the environment and backups, approve the deployment, deploy, run smoke tests and monitor. Then document the result or roll back.

Rollback must stay possible. Keep the previous version deployable, and its data compatible, until the new one is proven.

For n8n, **creating/editing a draft workflow is not the same as publishing a schedule**. Maintain an explicit publication approval gate and verify destination credentials before activation. Likewise a green PR, a merged implementation issue or a completed project card alone does not establish production or release readiness.

## 9. The learning and continuity system

The repository must allow a new agent to resume from files rather than a long prior chat.

| Artifact | Core question | When to update |
| --- | --- | --- |
| `STATUS.md` | Where is the latest *verified* state? | Significant pointer or local project-state change; link the existing issue/PR for live tracking |
| Handoff | What happened in this work period and what remains? | Context reset, agent transfer, milestone finish |
| Runbook | How do we safely repeat or recover an operation? | New operational procedure or incident lesson |
| ADR | Why was an important design choice made? | Architecture decisions and reversals |
| Regression test | What failure must never recur? | After an important bug or incident |
| `AGENTS.md` | What working rule should every agent consistently follow? | After recurring agent error or safety gap |

**Do not turn every chat into documentation.** Extract durable decisions, actionable next steps, and testable lessons. One concise current status file plus linked history is better than a pile of contradictory "latest" notes.

### Session resumption and recovery

A new agent must be able to orient, identify its owned task and reuse the same branch or PR without relying on conversation memory.

1. Inspect the repository identity, current branch, uncommitted work, remote target, task record and last checkpoint. Preserve local edits and unknown changes. Do not reset, stash, delete or overwrite them automatically.
2. Read current claims, dependencies, issue/PR state, head commit, findings and check results. Resume actionable owned work as described in Section 5. Reuse the existing branch and PR. Re-run affected verification if the actual head changed.
3. If blocked by a person or service, record the reason and next check; choose independent eligible work or investigate safely. Update the existing issue/PR at meaningful transitions. Do not create duplicate records.
4. At the end, checkpoint the work item ID, branch/PR and last verified commit, status, test evidence, review gaps and the precise next action. Link it from the stable handoff pointer when necessary. Keep only sanitized technical evidence.

If the tracker or another remote service is unreachable, follow Tracker outage and reconciliation in Appendix A. Use Template Q for the checkpoint or recovery journal. The companion Template L records process learnings, not pending remote writes.

### Session learning log: private scratchpad to durable improvement

Use an optional local, git-ignored `AGENTS.local.md` or `docs/session-learnings.local.md` for temporary observations. Each entry should record the problem, the evidence, the fix, and whether it should become a permanent rule or test. Do **not** store secrets, private customer data or raw credentials in this file. Do not assume it is shared with future machines or collaborators.

At a checkpoint, promote only validated, broadly useful lessons into a canonical artifact: a regression fixture, CI rule, module instruction, ADR, or runbook. Review high-impact agent-instruction changes before merging them. Otherwise the local log becomes another competing source of truth.

**Keep an index of lessons, not a second copy.** A lesson lives in the test, rule, ADR or runbook it became. To keep the history visible, link each promoted change to the incident, issue or PR that caused it. List it in the next harness review's "Lessons promoted" table in Template N. Where a tracker is in use, label the PR `lesson`. Do not keep a separate lessons file; it would drift from the artifacts that actually enforce the lesson.

### Repository maintenance (the 'garbage collection' loop)

Repository knowledge and controls deteriorate unless somebody maintains them. Use this cadence as a starting point, not a mandatory schedule:

| Frequency | Maintenance check | Agent's permitted output |
| --- | --- | --- |
| Every PR | Test deletions/weakening, coverage changes, docs affected by code changes | Flag discrepancies and propose a fix |
| Weekly or biweekly | Outdated TODOs, flaky checks, dependency advisories, stale examples | Open an issue or draft PR |
| Monthly | Verify `AGENTS.md` commands, ADR status, ownership, restore/runbook steps | Evidence-backed update proposal |
| After an incident or hard-to-find bug | Why did checks miss this? What recurrence test is needed? | New fixture/test and reviewed runbook revision |

**Record the schedule in the repository, not in memory.** A cadence that exists only in this playbook will be skipped. Write the project's chosen cadence, its owner and where reviews are filed into the Maintenance section of `AGENTS.md` (Template B). Record the last review and the next due date in `STATUS.md` (Template C). File each harness review (Template N) with the project's other work records: a dated `docs/reviews/YYYY-MM.md` for repository-only tracking, or a labeled issue or PR for a live tracker. A recorded schedule is still a reminder, not enforcement; add a scheduled issue or CI reminder only when the operating model justifies the automation (Scale it add-on 4a, Section 1).

**Refactoring recommendations.** At the monthly review, name at most three refactoring candidates, chosen by evidence of pain, not by appearance. Evidence of pain is code that changes often, keeps breaking, slows reviews, or has flaky or slow tests. Each accepted candidate becomes its own planned change with no behavior change; where tests are missing, the first step is characterization tests (Section 7). Static-analysis reports may inform the choice; they do not decide it.

Do not let a maintenance agent silently delete tests, auto-merge dependency changes, rewrite authoritative requirements, or make production changes. Maintenance is part of delivery quality, not cosmetic cleanup.


## 10. Measuring whether your process is improving

Track a handful of signals per feature or milestone:

| Signal | Interpretation | Caution |
| --- | --- | --- |
| Lead time from spec approval to verified completion | Speed of delivering reliable behavior | Segment by complexity |
| First-pass acceptance rate | Quality of shared understanding and initial implementation | Can be gamed by weak tests |
| Escaped defects / regressions | Failures discovered after merge or release | Low counts may reflect poor observability |
| Rework cycles per feature | Ambiguity and quality of initial work | Distinguish healthy iteration from avoidable rework |
| Human review time | Cost of supervision | Less review is not always better |
| Agent/API cost per accepted feature | Efficiency, not raw token throughput | Count test and recovery costs |
| Mean time to recover | Operational resilience | Use alongside incident impact |
| Tracking overhead and time reconstructing context | Whether coordination reduces effort | Sample comparable tasks; avoid optimizing board activity |
| Failed handoffs, duplicate or stale claims, reconciliation conflicts | Continuity and ownership quality | Record observed failures and impact, not assumptions |
| Blocked work age and reopened dependencies | Bottlenecks and invalidated readiness | Distinguish external waits from actionable work |

Review trends monthly or after a few comparable tasks. Avoid optimizing lines of code, number of agents, or raw prompt tokens in isolation. Assess **verified useful outcomes per unit of total effort**, including review, failures and recovery. Measure whether the harness itself reduces repeated defects and unproductive context reconstruction.

---

# Part II — Adoption guide and practical reference

## 11. A realistic adoption plan for a new project

**Day 1. Establish foundations.** Create `README.md`, `AGENTS.md`, `STATUS.md`, a canonical source directory, a test directory, a non-secret environment template, and one reproducible check. Confirm branch and deployment permissions.

**First feature. Prove the workflow.** Example-map one real feature. Agree on two success scenarios and two failure scenarios. Write fixtures and acceptance checks; implement in a small vertical slice; create a reviewable PR.

**Next two or three features. Stabilize.** Add CI to run fast checks. Extract repeated conventions into agent instructions. Create an ADR for a material design decision. Start a lightweight handoff and review time/cost per completed feature.

**Before production. Harden.** Isolate environments, test backup/restore, check secrets and permissions, add failure/retry coverage, document monitoring/rollback procedures, and establish explicit release approval.

**After the first incident. Learn.** Record what failed, why existing checks missed it, and what permanent test, rule, contract or runbook update prevents recurrence.

### Improving how you work

Keep the product roadmap focused on user outcomes and planned release scope. Improvements in how work is managed and delivered happen by moving between the operating models in Section 1 or adopting a Scale it add-on. They are independent of product versions and phase numbers, and they differ from the four-dimensional maturity assessment in Section 8, which gates autonomy. Adopt more only when justified; projects can stop at the model that works.

At setup, agree which model fits the current project. At each material checkpoint or release, check whether recurring problems justify moving up or adopting an add-on. Record the proposed change, reason, expected benefit, cost, security implications, acceptance examples and rollback in the current tracker. Template O captures the operating model and Template P its work-management setup. A roadmap is directional; use a single active backlog.

### Proof checklist for the adoption plan

Move to the next step of the plan above only when its proof holds. If you want a time box, the first four rows fit a four-week sprint.

| Step | Also set up | Proof before moving on |
| --- | --- | --- |
| **Day 1** | Canonical source; accurate README/AGENTS/STATUS; real test commands | A fresh agent identifies current files, boundaries and how to run checks |
| **First feature** | One approved acceptance scenario; characterize a legacy behavior; golden fixture where useful | Known broken behavior fails; correct behavior passes without production data |
| **Next two or three features** | Fast tests, secret checks and contract tests on every PR; reviewer checklist | A deliberately broken test blocks the PR; an unsafe change requires approval |
| **Before production and after the first incident** | A separate adversarial review; learning-log promotion; maintenance checklist | The next agent resumes from files; a recurring problem becomes a lasting control |

For tiny prototypes, compress the steps. For high-risk systems, complete additional security, privacy, data-integrity and restore checks before increasing autonomy.


## 12. Common failure modes and their correction

| Anti-pattern | Why it fails | Better approach |
| --- | --- | --- |
| "Build the whole app" prompt | Ambiguity and large unreviewable changes | One feature with examples and gates |
| Prompt-only guardrails | Agent can ignore safety conventions without a failing check | Enforce critical rules through CI and access control |
| AI implementation self-approved | Shared blind spots survive superficial review | Separate adversarial review against approved behavior |
| Snapshot blindly regenerated | An incorrect output becomes the new expected result | Review golden-fixture changes and their business meaning |
| Maintenance agent auto-merges changes | A housekeeping action can silently change behavior | Issues/draft PRs, CI and human approval |
| Hundreds of pages of agent context | Instruction conflicts and poor retrieval | Concise entry points with targeted links |
| Multiple versions labeled "current" | Agent edits obsolete artifacts | Canonical source plus history/archive |
| Agent invents tests after copying implementation | Tests may validate the wrong intention | Human-approved behavior and independent assertions |
| Tests weakened to get green | Breaks the contract | Protect critical tests and require review |
| Refactor bundled with a behavior change | A real behavior change hides among tidy-up edits; harder to review and revert | Separate commits, which can share one PR; larger or preparatory restructuring in its own planned PR |
| All tests are slow end-to-end tests | Brittle and costly iteration | Balanced unit, contract, integration, acceptance checks |
| Agent claims "done" without evidence | Failures are hidden | CI result, execution IDs and explicit limitations |
| Autonomous production writes | High blast radius | Least privilege, staging, backups, human approval |
| Handoffs every five minutes | Documentation noise | Update at material checkpoints |
| Focus on token use alone | Misses human review and rework cost | Cost per *accepted, verified* feature |
| Parallel Markdown and tracker backlogs | Divergent status and duplicate work | One source of truth per information type, linked pointers |
| A new session starts a new PR for an owned issue | Lost context and conflicting changes | Read current claim, branch, existing PR and checkpoint; resume |
| Ready inferred from an old status or a closed prerequisite | Work starts without verified dependencies | Live triage; confirm evidence, restore blocked on invalidation |
| Successful CI treated as approval or release | Wrong commit, skipped test or missing live gate | Verify actual current-head evidence, approvals and separate release gates |
| Retry a timed-out tracker update blindly | Duplicate records or overwritten remote changes | Query outcome, compare current state and reconcile |
| Full portfolio workflow on every prototype | Management costs exceed useful output | Pick the minimum appropriate model and adopt Scale it add-ons only with evidence |

## 13. Scoring your repository: ten readiness questions

Score **0 = no**, **1 = partial**, **2 = yes with evidence**. The maximum score is 20.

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
| Coordination (Keep it and above, scored separately) | Can a fresh session find the work record, resume its own task and recover from lost tracker access without duplicating work? Appendix A breaks this into five questions. |

**Interpretation.** The first ten rows give the 20-point score. A score of 0 to 8 means establish foundations, 9 to 15 means strengthen verification and controls, and 16 to 20 means a strong operating foundation. Report the Coordination row separately. This is a self-assessment heuristic, not a formal certification; high-risk projects still need domain-specific controls.

### Four-dimensional maturity assessment (supplement to the 20-point score)

Score each dimension from **0 to 3** using observable evidence. These are separate from the ten-question readiness checklist, which measures the broad foundations.

| Dimension | 0 = absent | 1 = basic | 2 = solid | 3 = optimized |
| --- | --- | --- | --- | --- |
| CI and constraints | No automated checks | Some CI without reliable gates | Tests, lint, secrets and relevant security gates | Risk-specific architectural/contract enforcement |
| Context and docs | No dependable project guide | Basic README or vague instructions | Authoritative source map, working commands, decisions | Scoped context, verified freshness and handoff hygiene |
| Testing depth | No useful tests | Basic unit tests | Appropriate integration, acceptance and golden cases | Strong characterization, failure-mode and regression coverage |
| Review practice | No review | Informal review | Named reviewer, checklist and high-risk ownership | Independent adversarial checks and measured outcomes |

**Autonomy gate.** Any dimension below 2 is a reason to strengthen the harness before attempting sustained autonomous or parallel development. Passing all four does not exempt a specific task from its risk-level approvals. Treat this as a practical adaptation of GitLab's maturity grid, not an audited certification.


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
- **Red, green, refactor:** Show missing behavior through a failing test; implement until passing; improve the code while preserving behavior.
- **Contract:** An agreement about inputs, outputs, and error conditions across components.
- **CI (continuous integration):** Automated checks that run when code changes are proposed or merged.
- **PR (pull request):** A proposed set of changes submitted for review before merging.
- **ADR:** A short record explaining an important architecture decision and its tradeoffs.
- **Handoff:** A snapshot of verified work, open issues, and next actions for another session or person.
- **Runbook:** Repeatable instructions to operate, diagnose, or recover a system.
- **Idempotency:** Repeating an operation safely without creating duplicate effects.
- **Staging:** A test environment separated from real production users and data.
- **Issue:** An identified unit of tracked work, decision or defect with a lifecycle.
- **Milestone:** A grouping of committed work toward a delivery outcome or release.
- **Dependency:** A prerequisite that needs to be verified or explicitly replaced before dependent work is ready.
- **Project:** A work-management view of shared issues and related delivery information.
- **Reconciliation:** Comparing local evidence with current authoritative remote state and resolving differences safely.

## 15. Final operating standard

A project is genuinely AI-ready when a new agent can **orient**, **resume or select authorized work**, **make one bounded change**, **prove the change**, **explain the evidence**, **reconcile the authoritative work record**, and **leave behind enough context for the next session** without exposing secrets or changing production without authorization.

**Remember.** Repository quality is not measured by the number of folders or markdown documents. It is measured by whether the team repeatedly produces the *right behavior*, with credible evidence, at acceptable cost and risk.

---

### Sources and attribution

- [GitLab Engineering, AI-Assisted Development Playbook](https://handbook.gitlab.com/handbook/engineering/workflow/ai-assisted-development/), consulted December 1, 2026 (GitLab's harness, tests, autonomy and maintenance models). GitLab also describes working styles from **Baseline** (autocomplete) through **Pair**, **Conductor** (one-task execution), **Orchestrator** (parallel agent work) to **Harness** (more agent execution under mature controls); these are descriptions of working styles, not levels every project should reach.
- Ideas from Dave Farley's talks and interviews on executable specifications and acceptance-test-driven development.
- Ideas from an EXACT Coding interview on example mapping, predictive TDD, refactoring and experimental evaluation.
- The worked examples, vacancy monitoring in Section 6 and the tracked product handoff in Appendix C, are illustrative composites, not records of specific projects.
- GitHub Docs, [About Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects), [Creating issue dependencies](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-issue-dependencies), [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches), and [Status checks](https://docs.github.com/en/pull-requests/reference/status-checks), consulted December 19, 2026. Verify current repository-specific capabilities and permissions during setup.

**Interpretation.** This playbook is a practical synthesis, not an official GitLab standard or a formally validated methodology. Apply hard test-first rules in proportion to risk. A passing suite is evidence only for the scenarios it covers. Autonomy requires independent controls, not only well-written prompts.

### Version history

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | November 2026 | Initial operating framework, repo map, nine-phase workflow, templates A to J |
| 1.1 | December 1, 2026 | Integrated GitLab-style harness, CI gates, characterization/golden tests, review, maturity, learning and maintenance; templates K to N |
| 1.2 | December 19, 2026 | Adds coordination, four operating models, six-stage development roadmap, ownership, session recovery, review/closure policy and workflow acceptance; templates O to R |
| 1.3 | December 30, 2026 | Simplified core: Non-negotiables; plain-language operating models (Try it, Keep it, Grow it, Scale it) absorbing the six-stage roadmap as Scale it add-ons 4a to 4c; coordination detail in Appendix A, templates in Appendix B, Speaking Coach in Appendix C. No rule removed ([ADR 0004](docs/decisions/0004-plain-language-operating-models.md)) |
| **1.4** | **December 31, 2026** | CC BY 4.0 licence; plainer punctuation; test-first and rollback clarified in Sections 5 and 8; Non-negotiables merged to four rules; lessons index and refactoring candidates in Section 9 and Template N; refactoring checks in Template I; a new failure mode in Section 12; generic worked example in Appendix C. No rule removed |

---

# Appendix A — Scaling to parallel work

Read this appendix when a project reaches Grow it or Scale it (Section 1), or when more than one agent or person works in the same repository. Until then, two core rules are enough: resume your own work first (Section 5), and checkpoint at the end of each session (Section 9).

### Information ownership for tracked projects

This mapping is the default for Grow it (model 3); Try it and Keep it can use a small repository task list or issue tracker for the functions they need. Initial issue seeds are a setup artifact; do not keep them synchronized as a second backlog.

| Information | Authoritative home |
| --- | --- |
| Product intent, rules and expected behavior | Versioned specifications and approved examples/contracts |
| Long-term product direction | Product roadmap (outcomes and candidate releases) |
| Architecture and material decisions | ADRs or decision records |
| Agent instructions and permitted actions | `AGENTS.md`, scoped policies and enforced permissions |
| Committed work scope, priority, dependencies and ownership | Live issues, milestones and native relationships; link relevant specifications |
| Workflow status | One status field on the issue's Project item or tracker equivalent |
| Source, approved test expectations and versions | Versioned source, contracts, tests and Git history |
| Change and verification evidence | Linked PRs, CI results, reproducible logs and recorded review |
| Releases | Tags, release records and authorized deployment receipts |
| Session continuity | Checkpoint on the existing work item or PR; `STATUS.md` links to it |
| Process improvement | Moves between operating models or Scale it add-ons, recorded in the tracker (Section 11) |
| Private application or learner data | Its authorized storage, with only sanitized technical evidence in development records |

### Scaling the work-management structure

| Project context | Useful additions | Avoid |
| --- | --- | --- |
| Small experiment | Minimal tree, task brief, quick validation and one checkpoint | Creating a board for every experiment |
| Maintained skill or small tool | Issue template, backlog, release notes, scoped PR and CI checks | Repeating issue state in local Markdown |
| Multi-release product | Product roadmap, development operating model/roadmap, live milestones and dependencies, Project views, CI policies | An issue for every tiny edit or duplicated product requirements |
| Mature integration or team | Runbooks for issue reconciliation, review/release controls, tested workflow automation | Automation credentials or schedulers before there is a demonstrated need |

In a hybrid repository, add `ROADMAP.md`, an optional `DEVELOPMENT-ROADMAP.md`, an operating-model document such as `docs/development-operating-model.md`, and issue templates where they improve consistency. Keep the root instructions concise and link to them. Optional machine-readable seeds may initialize trackers once; validate IDs, relationships and scope before authorized provisioning, make retries safe, and retire the seed for live changes. Use the actual issue numbers and links returned by the tracker.

### Issue lifecycle and task selection

For Keep it, Grow it and Scale it (models 2 to 4), track work at a useful level of outcome, preferably a vertical slice. Group related work into a milestone or parent issue when justified. A task should link the approved outcome, acceptance cases, priority, dependencies, owner, review and verification requirements. A Project can render several views of the same items. Other platforms or a small versioned task list can use equivalent states.

| State | Entry or exit rule |
| --- | --- |
| Backlog | New, deferred or reopened work. Future candidates remain uncommitted until the owner includes them in scope. |
| Ready | Committed item with defined acceptance, all prerequisites verified complete, no unresolved external blocker and no active claim. |
| In progress | An authorized operator claims the item and records its branch or work location; implementation has started. |
| In review | Proposed implementation and evidence are linked in an existing PR or comparable review. |
| Verification | Required verification evidence is being collected or confirmed. Return to implementation if checks expose a defect. Review and verification may iterate. |
| Done | Item completed with applicable evidence, review and merge when required. Canceled, duplicate or discarded work has its own closure reason and does not count as delivered. |

Use a blocked label or indicator orthogonal to status. If a dependency becomes unresolved, return Ready work to Backlog, preserve active implementation/review context and record the blocker, owner and next check. Triage completed dependents if their prior evidence is invalidated; create an explicit regression task or reopen as justified. Remove blocked and promote unclaimed committed items only after all dependencies and external blockers clear. A closed or discarded dependency without verified evidence does not establish readiness.

At each session start, resume actionable owned work or an existing PR first. If it is waiting on an external condition, record the wait and continue safe independent work. Otherwise, choose an unclaimed, unblocked Ready item by agreed priority, then a stable tie-breaker such as issue key. Check that scope, acceptance and dependencies remain valid. Re-read ownership immediately before claiming and confirm after updating. Use an explicit operator/branch checkpoint if multiple sessions share one account. Do not take another person's work or assume an ambiguous claim is yours. Read-and-claim is not a distributed lock; begin with one active agent and add real concurrency control before parallel execution.

Raise scope conflicts, consequential decisions or blockers in the work item. Continue authorized unrelated work as appropriate. Link changes and actual acceptance evidence to the issue. Close verified implementation issues after merge or other agreed completion evidence; keep independent live verification and release gates open until their own evidence exists. Reconcile downstream readiness after closure or reopening. This workflow overlays the nine phases in Section 5; it need not add ceremonies to small changes.

### Tracker outage and reconciliation

If the remote service is inaccessible, continue known owned changes, isolated verification or analysis where safe. Treat stale ownership/status as unknown. Do not claim a remote update succeeded without confirmation. Use a temporary private, Git-ignored pending-action journal with target issue/branch, last observed ownership/status and base/head, affected local commits, intended updates and whether a request outcome is uncertain. Never store credentials or private application data. This journal does not replace the authoritative backlog.

**Reconcile on recovery.** Read live state, check whether uncertain requests already succeeded, compare current scope, ownership, branch and head to the snapshot, and update the existing records only if still applicable. Preserve local work on a separate branch when work was reassigned, closed or diverged unsafely; record the conflict for triage. Avoid duplicate issues/PRs and unconditional overwrites. Verify the resulting remote state, reconcile dependents, then clear confirmed journal entries. Rerun initial provisioning only during genuine setup recovery. Separate local implementation evidence, live tracker evidence and release verification in reports.

### Development workflow acceptance scenarios

Practice the operating workflow itself using synthetic issues or a disposable test repository. Template R supplies reusable scenarios. Keep operating verification separate from product acceptance. Offline fixtures validate logic and scenario definitions only; a live trial is needed to verify the real tracker or actual branch enforcement. Record the environment, commit or target state, observed outcome, pass/fail/blocked/unrun, limitations and evidence link. Rehearse once during setup, recheck relevant controls before release and after material changes.

Examples include resuming an owned PR, excluding a conflicting claim, promoting work only after full blocker resolution, preserving local work during a tracker outage, avoiding duplicate mutations after a lost acknowledgment, rejecting stale approval, and holding a release with missing live evidence.

### Coordination readiness detail

These five questions expand the Coordination row of the readiness scorecard in Section 13. For projects at Keep it, Grow it or Scale it (models 2 to 4), assess coordination separately from the 20-point score and the four maturity dimensions. Score each question below 0 for absent, 1 for partial or 2 for demonstrated. Treat gaps as improvement candidates rather than a permission grant or formal certification.

- Can a fresh session find the authoritative work record, resume its own task and avoid a competing claim?
- Are priorities, verified readiness, blockers and reopened dependencies reconciled with actual work?
- Are reviews, approvals, and live verification tied to the correct change and closure/release decision?
- Can the project recover from lost tracker access, unknown remote writes and divergent ownership without losing work or duplicating records?
- Does the chosen management model justify its overhead, and do product and development decisions remain separately traceable?

Before sustained automation or parallel agents, demonstrate relevant recovery and ownership cases in addition to the four existing maturity dimensions. A high coordination score cannot authorize production actions or compensate for inadequate security, tests or review.

---

# Appendix B — Copy-ready templates

The templates below are starter material. Adapt file names, actual commands, permissions and environment details before use.

Start with the **starter set**: A (README), B (AGENTS.md), C (STATUS), D (feature brief), E (acceptance scenario), H (PR summary), I (Definition of Done) and J (agent prompts 1 to 4). Add the others when their trigger occurs:

| Template | Add when |
| --- | --- |
| F: ADR | The first material design decision |
| G: Runbook | Before production, or after an incident |
| K: Adversarial review brief | The first medium- or high-risk change |
| L: Session learning log | Lessons start repeating |
| M: CI gate checklist | CI is set up |
| N: Maintenance review | The project has real users |
| O and P: Operating model and work-management setup | Keep it or above with a tracker |
| Q: Checkpoint and recovery | Checkpoint: every project; recovery journal: projects with a live tracker |
| R: Workflow rehearsal | Grow it or Scale it, before adding parallel work |

## Template A — README.md

```markdown
# [Project name]

## Purpose
[Who uses this? What problem does it solve? What outcome matters?]

## Current state
See [STATUS.md](STATUS.md) and the linked work record if a tracker is used. Current implementation is in [src/](src/).

## Quick start
1. Install: [documented dependencies]
2. Configure: copy .env.example to local environment; never commit secrets
3. Run locally: [real command]
4. Run checks: [real validation/test command]

## Repository map
- AGENTS.md: coding-agent operating rules
- docs/: product context, architecture and decisions
- specs/: expected user-visible behavior
- src/: canonical implementation
- tests/: verification and fixtures
- operations/: deployment, recovery and handoffs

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
README.md, then STATUS.md, then the relevant specs, contracts and tests, then only the source files the task needs.

## Source of truth
- Code: src/ · Approved behavior: specs/ and protected acceptance tests · Business rules: config/
- Current work: [tracker or local task list]; status field: [name]; handoff pointer: STATUS.md
- Operating model and merge policy: [link or concise policy] · Decisions: docs/decisions/
If artifacts conflict, report the conflict; do not silently choose.

## Required workflow
1. Inspect the repository and remote, local edits, task claim, branch, existing PR and current evidence. Resume actionable owned work first; otherwise select eligible approved Ready work.
2. Restate outcome, scope, risks and acceptance cases; propose a small plan before broad edits.
3. Add or identify a test that detects the intended behavior; work in small red, green, refactor increments.
4. Run focused checks, then the agreed regression suite; inspect unintended changes and report test evidence.
5. Ask an independent reviewer to challenge relevant changes against the approved spec.
6. Update the issue/PR or local checkpoint at material state changes; reconcile blockers and dependent readiness.
7. If remote access fails, journal pending actions privately and reconcile against live state before retrying (Template Q).

## Safety and permissions
- Never read, print or commit secrets or production customer data. Use staging/test data by default.
- Without explicit authorization, do not delete assets, modify production data, deploy, publish schedules, or change credentials or permissions.
- Do not weaken protected tests or acceptance criteria without approval; do not change CI gates or regenerate approved golden fixtures solely to make a build pass.
- Work on a branch and reuse existing PRs for resumed work. Do not take ambiguous claims or overwrite existing work. Preserve existing work and backups.
- Routine in-scope changes, test execution and tracker updates are delegated. Escalate scope, material contract/risk changes and high-impact operations.
- Merge only under the recorded approval policy at the verified current head; release separately with explicit authority.
- Propose recurring improvements as reviewed tests, rules or docs; do not auto-merge agent-authored instructions.

## Definition of done
Acceptance criteria satisfied and relevant tests pass; no unresolved critical failures, secret exposure or unauthorized changes; diff and limitations explained; applicable current-head review/approval, CI, issue status and next steps recorded. Keep separate live gates open until verified.

## Maintenance
- Owner: [name or role] · Reviews filed at: [docs/reviews/YYYY-MM.md / tracker label] · Last review and next due date: STATUS.md
- Cadence: every PR [checks]; weekly/biweekly [checks]; monthly [harness review, Template N]; after incident [recurrence test]

## Real commands
- Validate: [fill in] · Test: [fill in] · Build: [fill in]
```


## Template C — STATUS.md / current handoff

```markdown
# Project status: [date, timezone]

For repository-only tracking, use the sections below as the authoritative checkpoint. For a live tracker, keep stable links to the Project, issue/PR, current release gate and merge policy here; record detailed progress and next action on the linked record (Template Q). Avoid duplicating live backlog/status.

## Goal and active milestone
[Current objective and relevant issue/PR]

## Verified completed work
- [Change], [commit or PR], [test or execution evidence]

## Current state
- Canonical source: [path]
- Environment / branch: [details]
- Last verified test: [command, result, date]
- Last harness review: [date, link]. Next due: [date]

## Blockers and known gaps
- [Problem], [impact], [owner and next action]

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

## Delivery context
[Issue ID, parent/milestone, priority, owner/claim, dependencies and current readiness; link the approved specification.]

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
[Problem and intended user outcome; actual issue number and requirement IDs]

## What changed
[Files, behavior, important design choices]

## Acceptance criteria
- [ ] [Scenario 1]
- [ ] [Scenario 2]

## Verification evidence
- [PR head commit, environment and test command]: [pass, fail, blocked or unrun, with the CI link]
- [Staging or fixture execution]: [observed result]
- [Independent review findings, resolution and reviewer/method]
- [Separate live gates, if any; do not close them prematurely]

## Risk and rollback
[Data, security, compatibility, cost, deployment risks]

## Human approval required
[Owner/approver; scope, approval for current head and merge policy; protected tests, high-impact actions and separate release authorization]

## Work record
[Linked issue, status and next action; after authorized merge confirm landed commit, closure and dependent readiness.]
```

## Template I — Definition of Done

- [ ] The desired business outcome and non-goals are clear.
- [ ] Important normal, boundary, failure and retry examples are agreed.
- [ ] Critical behavior has independent acceptance criteria and tests.
- [ ] Tests detect missing or broken behavior (red where applicable).
- [ ] Focused, contract, integration and regression checks appropriate to risk pass.
- [ ] No protected acceptance tests were silently weakened.
- [ ] Refactoring stayed within code touched by this slice and changed no behavior: the same tests pass, and none were edited or removed to make it pass.
- [ ] Refactor commits are separate from behavior changes (separate commits in the same PR is fine); larger or preparatory restructuring goes in its own planned PR.
- [ ] Data, secrets, permissions, error handling and operational impact were reviewed.
- [ ] Changes are reviewable, appropriately scoped and reversible.
- [ ] Evidence, limitations and unresolved risks are documented.
- [ ] Production deployment has the required authorization and post-release checks.
- [ ] Status, decisions, and runbooks are updated only where materially needed.
- [ ] The correct issue and PR are linked; current-head evidence and applicable approval are recorded. Confirm after merge and reconcile dependent readiness. Any separate live gate remains open until satisfied.

## Template J — Copy-ready agent prompts

**1. Understand and propose an example map**

> Read `README.md`, `AGENTS.md`, `STATUS.md`, and the relevant spec/tests. Do not modify files yet. Summarize the current behavior, intended user outcome, rules, three normal examples, three edge/failure examples, unresolved questions, and potential production/security risks. Identify which files are authoritative. Distinguish observations from assumptions.

**2. Create acceptance criteria before implementation**

> Using the approved examples, draft Given/When/Then acceptance scenarios and a test list ordered from smallest to highest risk. Identify fixtures, independent assertions, and which tests should initially fail. Do not infer expectations solely from current code. Ask for approval before changing protected behavior.

**3. Implement a small vertical slice**

> Implement only the next approved scenario. Predict the expected test failure and why, demonstrate red where applicable, make the smallest coherent change to go green, then refactor. Run focused and agreed regression checks. Do not change production resources, weaken acceptance tests or broaden scope. Report changed files, evidence and unresolved risks.

**4. Review and hand off**

> Review the diff against approved scenarios. Report what was verified, what was not tested, safety/maintenance concerns, test commands and results, and whether the change is suitable for a PR. Update the authoritative issue/PR checkpoint or local `STATUS.md` with the current verified state and next actions. Do not assert production readiness or deploy without explicit approval.


**5. Resume or select the next task**

> Read AGENTS.md, STATUS.md and the authoritative work tracker. Inspect the repository, worktree, claims, existing PRs, review, checks, dependencies and approved acceptance cases. Resume actionable work already assigned to this operator on its existing branch/PR. If blocked, leave evidence and select the highest-priority unclaimed, unblocked Ready committed item, checking ownership before claiming. Implement a small verified slice, update the linked evidence and checkpoint; respect the agreed approval and merge policy.

**6. Recover tracker access and reconcile**

> Preserve local edits and the pending-action journal. Inspect live issue and PR IDs, current ownership, scope, branch/head and prior update outcomes. Compare them against the journal and reconcile only compatible work, checking whether uncertain writes already succeeded. Preserve divergent work for triage, avoid duplicating or overwriting records, verify confirmed changes and clear only reconciled entries. Report remaining local, remote and live-release evidence gaps.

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
# Agent session learnings, local and not authoritative

## [Date]: [short problem]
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
- [ ] Actual default-branch and check rules are recorded; deliberately failing required checks demonstrate applicable enforcement in an authorized rehearsal.
- [ ] Applicable reviews and owner approvals cover the current change; revalidate after material changes.
- [ ] Any platform or solo-review limitations and approved manual equivalents are explicit; no bypass or misrepresentation of controls.
```

## Template N — Repository maintenance and harness review

```markdown
# Monthly repository and harness review: [date]

Filed at: [location named in AGENTS.md Maintenance] · Reviewer: [name] · Previous review: [link]

## Inputs
- CI trend, flaky tests, security/dependency alerts, recent incidents
- AGENTS.md and actual test/build commands
- Changed source files and related docs/contracts/fixtures

## Findings
| Finding | Risk | Evidence | Proposed improvement | Owner |
| --- | --- | --- | --- | --- |
| [...] | [...] | [...] | [...] | [...] |

## Lessons promoted since last review
| Lesson | Now lives in (link) | Triggered by (incident, issue or PR) |
| --- | --- | --- |
| [...] | [test / AGENTS.md rule / ADR / runbook / CI rule] | [...] |

## Refactoring candidates (at most three)
| Area | Evidence of pain | Proposed refactor | Tests in place? | Risk | Owner |
| --- | --- | --- | --- | --- | --- |
| [file or module] | [changes often / repeated bugs or incidents / long reviews / flaky or slow tests] | [...] | [yes / no: add characterization tests first] | [...] | [...] |

## Recommended changes
1. [Highest-impact permanent guardrail]
2. [Test or documentation repair]
3. [Low-value instructions or artifacts to retire after review]

## Approval
No automatic deletion, test weakening, deployment, or merge. Record approved PRs.
Next review due: [date]. Update STATUS.md.
```


## Template O — Development operating model and roadmap

```markdown
# Development operating model

## Project context and chosen model
[Prototype / maintained tool / integrated product / automation justified]
[1 Try it / 2 Keep it / 3 Grow it / 4 Scale it; current coordination need, trade-offs and review trigger]

## Information ownership
| Information | Authoritative location |
| --- | --- |
| Approved product intent, rules and contracts | [...] |
| Product roadmap | [...] |
| Work scope, ownership, priorities, dependencies | [...] |
| Workflow status | [...] |
| Source, tests and evidence | [...] |
| Release record and handoff | [...] |
| Process improvement plan | [...] |

## Responsibility and boundaries
[Owner, implementer, independent review, authorized environment and tool access]
[Delegated routine changes; consequential scope/cost/security/production decisions]
[Current-head review, approval and merge policy; separate release authorization]
[Local-work recovery and one active owner per task]

## Operating model plan
| Model or add-on | Adopt now / defer | Rationale, trigger, "move up when" evidence and "stay here if" reason |
| --- | --- | --- |
| 1 Try it | [...] | [...] |
| 2 Keep it | [...] | [...] |
| 3 Grow it | [...] | [...] |
| 4a Workflow automation | [...] | [...] |
| 4b Bounded autonomous agents | [...] | [...] |
| 4c Parallel and multi-agent work | [...] | [...] |

Link approved execution work to the authoritative backlog; keep product direction
separate from development-process direction. Revisit when evidence justifies it.
```

## Template P — Work-management setup (GitHub reference)

```markdown
# Work-management setup

## Scope and target
[Authorized repository/owner, private/public decision, selected tracker,
active release, identity, available permissions, approval policy, scope]
One authoritative backlog and one Project if the selected model needs it.

## Work records
- Parent/epic or milestone: [outcome or release and exit evidence]
- Required child issue: [outcome, non-goals, spec, acceptance/test IDs]
- Priority and claim: [stable order, actual operator and linked branch/PR]
- Dependencies: [native blocked-by links or equivalent, external blocker owner/check]
- Future candidate: [proposed scope and decision trigger; keep uncommitted]

## Status and views
Statuses in order: Backlog, Ready, In progress, In review, Verification, Done.
Blockers are separate. Reopen returns to triage. Done requires completed evidence.
Suggested Grow it (model 3) views of the same records, enabled only as useful:
- Product roadmap: milestones and future direction
- Release backlog: current committed children and priority
- Development board: workflow status
- Blocked work: unresolved prerequisites and external waits
- Release readiness: verification gates and decision evidence

## Setup and tests
[Define actual fields, labels, milestone mappings, authorized visibility and links.]
[Use safe one-time seed or manual setup, validate duplicates and dependency cycles.]
[For GitHub Projects, consider auto-add for repository issues, new/reopened
items to Backlog and verified completed issues to Done. Keep status-to-close
automation off unless separately justified and tested. Reconcile duplicate or
discarded closures. Check actual workflows, native blockers, view filters,
current status, PR checks and review rules using disposable items.]
[Built-in workflow behavior and access vary. Verify the actual environment.]
[Record actual URLs, settings, gaps and evidence. If already set up,
read live state and reconcile rather than reseeding.]

## Maintenance
[Owner/agent triage, readiness and selection rule, checkpoint link,
release and scope change decisions, automation review trigger.]
```

## Template Q — Session checkpoint and remote recovery

```markdown
# Work checkpoint: [issue or PR URL or local task ID, date]

- Operator / claim and working branch: [...]
- Latest remote status, base/head and verified commit: [...]
- Intended outcome and acceptance/spec links: [...]
- Changes and evidence: [PR, commands/results, observed pass/fail/blocked/unrun]
- Remaining risks, blockers, owner, next check and approval: [...]
- Exact next action: [...]

## Pending remote actions (private ignored note while offline)
[Target and actual ID; last observed state/owner/head; local commits;
intended update; confirmed or uncertain outcome. No secrets/private data.]

## On resumption/reconnection
- Protect unknown local edits; confirm repository and read current remote state.
- Resume owned actionable work and its existing PR or select independent Ready work.
- Check the outcome of uncertain writes before retrying.
- Compare ownership, scope, base/head, blockers and review; update existing records
  if applicable, preserve divergence for triage, do not overwrite or duplicate work.
- Re-read after updates, reconcile dependent readiness and clear confirmed entries.
- Keep live gates open if evidence or authorization remains missing.
```

Use this alongside Template L. Record recoverable work state here; promote recurring process lessons through the learning log.

## Template R — Development workflow acceptance scenarios

Adapt the following to the selected operating model, tracker and risk. Use a synthetic task set or disposable test repository, especially for intentional failures. Include repository-specific issue/check IDs and evidence. Record simulated and live results separately.

| ID | Given / when | Expected behavior and evidence |
| --- | --- | --- |
| W01 | A fresh agent sees an actionable owned item plus a higher-priority unclaimed item | Resumes the same branch and checkpoint first; no duplicate claim |
| W02 | Existing review/verification PR waits, or its head changes | Use existing PR, recheck current-head evidence; leave unresolved approval open and allow independent work |
| W03 | Ready items include ambiguous claims, other owners, priorities and deferred work | Select only an eligible unclaimed committed item by priority/tie-break; verify claim |
| W04 | A task has two prerequisites, one resolved, or an external blocker | Stay Backlog until all prerequisites and external blockers clear, then promote |
| W05 | A verified prerequisite reopens or is discarded | Restore blocker, return Ready dependent to Backlog, investigate invalidated completed evidence |
| W06 | Tracking access fails during owned work | Preserve local checkpoint; only independent known work; recover and reconcile existing record when service returns |
| W07 | An update times out or another operator changes remote ownership/head | Query outcome before retry; preserve divergence, no duplicate record or forced overwrite |
| W08 | A routine fix and a consequential contract/cost/access proposal are present | Routine work continues; owner decision required for consequential change; link the decision |
| W09 | Required check fails, approval missing, or earlier review head changes | Applicable merge controls prevent progress until current evidence/approval exists; record actual enforcement and any manual gap |
| W10 | Implementation is verified but a live product gate fails or release approval is missing | Separate code completion from release; live and release gates stay open until verified and authorized |

```markdown
# Operating verification record
| ID | Environment and target/commit | Expected | Observed | Pass/fail/blocked/unrun | Evidence / reviewer |
| --- | --- | --- | --- | --- | --- |
| W.. | [...] | [...] | [...] | [...] | [...] |

Rehearse relevant cases during setup, after material workflow changes and before
increasing delegation or automation. Live settings require live evidence.
A simulation or successful CI alone does not certify actual enforcement.
```

---

# Appendix C — Worked examples

### Worked example: tracked product handoff (design case)

This illustrative design case describes a planned learning app handed from a planning session to the coding agents that will build it. The app has modular feature and storage boundaries, one third-party data integration, behavior checks on its recommendations and private user records. It uses Grow it (model 3) because the committed first release crosses several dependencies and needs continuity across sessions, verified integration and further releases.

| Decision | Application in the handoff |
| --- | --- |
| Separate product and development planning | Product build slices and release milestones on the product roadmap; Grow it adopted now, with the Scale it add-ons deferred until evidence justifies them |
| One work record | One child issue per first-release slice, with prerequisites, in one tracker with roadmap, backlog, board, blocked-work and release views; the initial issue seed is used only to set up the tracker |
| Agent continuity | Resume the owned issue or PR before taking the next Ready item; keep issue and PR checkpoints and reconcile an offline journal |
| Evidence at distinct levels | Product acceptance scenarios, separate tracker-setup checks and workflow rehearsals (W01 to W10); a verified release requires real integration behavior and an owner decision |
| Portability and safety | Domain contracts separate from provider adapters; private user history excluded from development bundles; runtime artifacts built from shared source |

Checking a handoff like this offline, against its reference, fixtures and design inventory, shows the plan is consistent, not that delivery works. Tracker setup, implementation, real agent continuity and integration outcomes still have to be demonstrated. Use it as a design pattern to trial, with no inference of proven delivery performance. It complements the vacancy-monitoring example in Section 6.
