# Agent Native Engineering

[简体中文](README.md) | English

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-blue)](https://agentskills.io/)

**Help agents understand your project's engineering standards, and help your team improve those standards over time.**

Inspired by the engineering practices of [Magpie](https://github.com/yetone/magpie), Agent Native Engineering is an Agent Skill for establishing standards in new software projects, auditing existing repositories, and learning from past engineering failures.

## Why this skill?

Agents are getting faster at writing code, but familiar engineering problems remain:

- Every new session requires another explanation of project context and decisions that were already settled.
- `AGENTS.md` keeps growing, yet agents still struggle to find the right documentation before changing a module.
- All tests pass, but the user's original problem remains unresolved.
- The same mistakes recur because lessons from previous fixes never reach subsequent tasks.
- Documentation requires passing tests before a release, but CI may not actually enforce that requirement.
- A fix PR says "all tests pass" but never shows the test failing without the fix.

A better model alone cannot solve these problems. Agents also need reliable project knowledge, verifiable engineering constraints, and feedback from real development work.

This skill helps teams build those foundations using evidence from their own repositories, rather than copying another project's standards wholesale.

## Quick start

### 1. Install the skill

This project follows the [Agent Skills](https://agentskills.io/) specification. Install it with the [skills CLI](https://github.com/vercel-labs/skills), which requires Node.js 22.20 or later.

Run this from the root of your target project:

```bash
npx skills add yugasun/agent-native-engineering --skill agent-native-engineering
```

Select your coding agent when prompted, such as Claude Code, Codex, or Cursor. Installation is project-scoped by default. To make the skill available across projects, install it globally:

```bash
npx skills add yugasun/agent-native-engineering --skill agent-native-engineering -g
```

You can also install using the SSH URL:

```bash
npx skills add git@github.com:yugasun/agent-native-engineering.git --skill agent-native-engineering
```

See the [skills CLI documentation](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add) for supported clients and installation options. The skill and its reference documents are currently written in Chinese; you can request reports or generated documentation in English.

### 2. Use it in your project

Open the target project in your agent and start with a prompt such as:

```text
Use agent-native-engineering to audit this project's engineering standards.
Check whether its documentation, tests, CI configuration, and code agree.
Provide prioritized recommendations and acceptance criteria.
Do not modify any files yet.
```

Choose one of three modes depending on your task:

| Mode | When to use it | Example prompt |
| --- | --- | --- |
| **Audit** | Find gaps in existing standards and enforcement mechanisms | Audit this project's engineering standards for agents. |
| **Bootstrap** | Establish or complete the documentation needed for agent-assisted development | Fill in the missing engineering standards, reusing existing documentation wherever possible. |
| **Learn** | Turn recurring mistakes and rework into durable improvements | Review LESSONS and recommend which lessons should become formal standards. |

Audit is the default, read-only mode. The skill modifies relevant Markdown documents only when you explicitly ask it to fill in or update standards.

## What does the output look like?

Consider a hypothetical desktop application supporting macOS and Windows. Its `AGENTS.md` requires passing tests before release, but tests run only in the pull request workflow, and the release workflow shows no test prerequisite.

Based on that static evidence, the skill might produce an audit like this:

| Priority | Finding and evidence | Recommendation | Acceptance criteria |
| --- | --- | --- | --- |
| P1 | `release.yml` shows no dependency on successful tests; external protections are unknown. | Verify the release gate and bind test evidence to the release candidate. | Releases cannot proceed if required test conditions are unmet. |
| P1 | A fix PR records only "tests pass", with no evidence of the test failing without the fix. | Make revert verification an acceptance condition. | With the fix removed, the target test fails with a real `FAIL` naming the behavior; after restoring it, the test passes, and a reviewer reproduces this. |
| P1 | The README declares support for two platforms, but no runtime records are available. | Define real-environment verification based on the impact of each change. | Record the actual platform, version, results, and unverified cases. |
| P2 | `AGENTS.md` contains only general quality requirements. | Link to existing architecture and development guides, and define task acceptance requirements. | Agents can locate relevant standards, checks, and acceptance criteria. |

This is an illustrative example, not a finding about an actual project. Small projects receive a concise report focused on actionable findings and acceptance criteria; complex or high-risk projects receive a full assessment matrix. Both cover applicable dimensions, evidence limitations, and proposed documentation changes.

The skill distinguishes **satisfied, partially satisfied, missing, conflicting, unconfirmed, and not applicable**. The existence of a policy document does not prove that its rules are enforced, and unavailable evidence about remote configuration does not establish that a protection is absent.

## A fix must fail without it

Magpie's code standards require every fix to come with a test that fails without it. Put the old code back and the new test must fail with a real `FAIL` that names the behavior; a compile error or a skipped test does not count. Restore the fix, confirm the test passes, and record the test name and failure message in the commit.

This step separates a test that guards the logic from one that never reaches it. A single green run says far less than it appears to. The skill checks for this evidence during an audit and writes it into acceptance criteria when filling in standards.

## What does it check?

The [complete audit matrix](references/audit-matrix.md) contains 14 dimensions, tailored to the needs of each project:

| Area | Dimensions |
| --- | --- |
| Project knowledge | Agent context, product decisions and scope, subsystem design |
| Implementation | Change scope, testing and regression coverage, fix verification, real environments |
| Collaboration and delivery | Review and delivery evidence, parallel work isolation, release and quality gates |
| User collaboration | Feedback handling, contributions and risk |
| Continuous improvement | Retrospectives and knowledge, outcome measurement |

## Which documents does it help create?

There is no mandatory directory layout. The skill identifies existing authoritative documentation first, then proposes additions or updates based on actual gaps.

| Suggested document | Purpose |
| --- | --- |
| `AGENTS.md` or `CLAUDE.md` | Agent instruction entry point, directing agents to relevant standards for each task |
| `docs/code-standards.md` | Requirements for code changes, regression tests, review, and acceptance |
| `docs/subsystems/` | Module responsibilities, runtime paths, and behavioral contracts |
| Product documentation or ADRs | Confirmed product trade-offs, design rationale, and conditions for revisiting decisions |
| `LESSONS.md` | Evidence-backed lessons, candidate rules, and promotion records |
| `CONTRIBUTING.md` | Feedback handling, contribution review, and maintainer decision boundaries |
| Release or acceptance guide | Supported environments, verification status, and release approval requirements |

For example, a small internal CLI that already has `AGENTS.md` and `docs/dev-guide.md` may only need incremental updates to its development guide, not a new collection of policy files.

See the [documentation patterns guide](references/document-patterns.md) for details.

## Let engineering standards evolve from real work

One particularly useful practice in Magpie is recording problems discovered during rework in `LESSONS.md`, then incorporating recurring lessons into formal engineering standards.

```mermaid
flowchart TD
    A[Engineering task] --> B[Verification and review]
    B --> C[Failure and rework evidence]
    C --> D[Candidate lesson]
    D --> E{Existing rule?}
    E -->|Yes| F[Review enforcement and verification]
    E -->|No| G{Promotion criteria met?}
    G -->|No| H[Retain candidate lesson]
    G -->|Yes| I[Recommend updating formal standards]
    F --> J[Recommend verifiable improvements]
    I --> J
    J --> K[Check recurrence in later tasks]
    K --> A
```

The skill adapts this approach. By default, it treats independent failures on three distinct dates as the threshold for considering a lesson for promotion, unless the project already defines its own threshold. Multiple reports of the same incident do not count as independent recurrences. If a rule already exists but keeps failing, investigate its enforcement mechanism first. Serious problems should be escalated to maintainers immediately, without waiting for the threshold.

When a requirement can be verified through a test or automated check, prefer recommending such an enforceable constraint over adding another prompt instruction. More rules, commits, or releases do not, by themselves, demonstrate better quality.

## Scope and boundaries

This is a skill for engineering standards audits and documentation maintenance, not an autonomous development or release system. It does not initiate continuous monitoring, execute untrusted external code, modify CI configuration or permissions, merge code, deploy, publish releases, or send messages. For these activities, it provides recommendations and acceptance criteria for project owners to consider separately.

Unconfirmed product decisions, environment capabilities, and approval policies are not presented as established project standards. Tests that were never executed are not reported as passing.

## Repository structure

```text
agent-native-engineering/
├── SKILL.md                     # Skill entry point
├── references/
│   ├── audit-matrix.md          # Engineering audit matrix
│   ├── document-patterns.md     # Documentation and lesson promotion
│   └── sources.md               # Public research sources
├── evals/
│   └── evals.json               # Reusable evaluation scenarios
├── README.md                    # Chinese README
├── README.en.md                 # English README
├── CONTRIBUTING.md
└── LICENSE
```

## Evaluation and contributing

The repository includes eight [evaluation scenarios](evals/evals.json):

- **Desktop application audit:** distinguish policy requirements, CI configuration, and actual verification evidence.
- **Small Python CLI bootstrap:** reuse existing documentation rather than introduce unnecessary governance processes.
- **Lesson promotion:** distinguish duplicate reports, independent recurrences, ineffective existing rules, and serious incidents.
- **Concise CLI audit:** consolidate related findings and avoid repetitive reporting.
- **Minimal documentation patch:** link to authoritative source files instead of duplicating implementation and test details.
- **Revert verification:** distinguish "tests pass" from evidence that the test fails without the fix.
- **Feedback and decision closure:** report the released version, explain rejections, and require owner confirmation before reversing an existing trade-off.
- **Post-merge retrospective:** derive candidate lessons from review of merged work; check enforcement first when a rule already exists.

The initial skill passed manual assessment of the first three independent agent simulation scenarios. A subsequent end-to-end test installed the skill from GitHub and exercised Audit, Bootstrap, and Learn with Codex on a local Python CLI demo. The final two regression scenarios address findings from that test. The revert-verification, feedback-closure, and post-merge retrospective scenarios come from the analysis of Magpie's public practice and have not yet been run as independent agent evaluations. Large-project validation and cross-model benchmarks have not yet been completed.

Contributions to the audit matrix, rule-writing guidance, and evaluation scenarios are welcome. See the [contribution guide](CONTRIBUTING.md) before submitting changes (currently in Chinese).

## Acknowledgments and license

Thanks to [yetone](https://github.com/yetone) for sharing Magpie's engineering practices, particularly its [code standards](https://github.com/yetone/magpie/blob/main/docs/code-standards.md), [subsystem design references](https://github.com/yetone/magpie/blob/main/docs/subsystems/README.md), and [LESSONS.md](https://github.com/yetone/magpie/blob/main/LESSONS.md). See the [research sources and adaptation notes](references/sources.md) for more detail.

This is an independent skill. It is not affiliated with the official Magpie project and does not require Magpie to be installed.

[MIT License](LICENSE)
