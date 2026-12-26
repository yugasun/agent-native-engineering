# Agent Native Engineering

[简体中文](README.md) · English · [MIT](LICENSE) · [Contributing](CONTRIBUTING.md)

**Check whether your engineering standards hold up against the designs, tests, and delivery records in your repository.**

A pull request says all 37 tests passed. Would the new test catch the crash the user reported? Did the released build include the fix? Did the reporter hear what was verified? This [Agent Skill](https://agentskills.io/specification) traces the evidence, identifies gaps, and suggests concrete acceptance criteria.

The default is read-only. The skill edits Markdown in the target project only when explicitly asked to create or update standards or lessons.

## Quick start

From the root of the project you want to check, run the command below and select your client when prompted. Use a version of Node.js and npm compatible with the [skills CLI](https://github.com/vercel-labs/skills).

```bash
npx skills add yugasun/agent-native-engineering --skill agent-native-engineering
```

Open the project in an Agent Skills client such as Codex or Claude Code. The instructions and reference material are in Chinese. You can request an English report.

```text
Use agent-native-engineering for a read-only audit in English. Trace one critical
user journey through the project guide, implementation, tests, and CI. Rank
findings by risk, cite evidence, and give a minimal acceptance check for each.
Flag what you couldn't verify. Leave files unchanged.
```

<details>
<summary>Global installation, SSH, and local development</summary>

To use the skill across projects, install it globally.

```bash
npx skills add yugasun/agent-native-engineering --skill agent-native-engineering -g
```

If you use GitHub over SSH, you can install from the Git URL.

```bash
npx skills add git@github.com:yugasun/agent-native-engineering.git --skill agent-native-engineering
```

To try unpublished changes from a local checkout, run the following in a sibling project. Adjust the path to your checkout as needed.

```bash
npx skills add ../agent-native-engineering --skill agent-native-engineering
```

For manual installation, copy `SKILL.md`, `references/`, and `LICENSE` together into `agent-native-engineering/` under your client's skills directory. Using the skill requires no Python scripts.

</details>

## Choose a task

Describe the outcome and scope in plain language. For a single request, PR, or report, the skill focuses on the relevant evidence.

| Mode | Example request | What you get |
| --- | --- | --- |
| **Audit** | Check whether a vendor price cut changes the decision in our ADR. | Original trade-offs, changed facts, outstanding costs, and options for the decision owner |
| **Bootstrap** | Add fix verification to the existing developer guide for my personal CLI. | Minimal documentation edits, checks performed, and any unverified items. Existing commands and entry points stay in place |
| **Learn** | Review reworked PRs and LESSONS. Only recommend which lessons to promote. | Independent incidents, causes, evidence of enforcement gaps, and ways to verify improvements |

Asking for a preview or advice keeps every mode read-only. If repository access is unavailable, provide redacted excerpts. The report will state the limits of that evidence.

## Sample audit

Imagine a desktop app where `test.yml` runs on PRs and `release.yml` publishes on tags. A fix shipped in v2.1. The issue is closed, with no runtime results or reporter confirmation. An excerpt from the report might look like this.

| Priority | Evidence and finding | Minimum acceptance check |
| --- | --- | --- |
| P1 | The release workflow shows no test dependency. Remote protections are unknown. | Verify that the gate covers the release commit. Show in isolation that a failing test blocks publication. |
| P1 | The PR gives only a passing count. The regression test's ability to catch the defect remains unknown. | Keep the test and remove only the fix. Record the test name and the failure caused by the reported behavior. Restore the fix and show the same test passing. Have a reviewer reproduce it on the reviewed commit. |
| P2 | The original thread lacks the version, verification results, and user confirmation. | Tell the reporter that v2.1 is available, specify which results are missing and what needs checking, and request confirmation. |

Build errors, skipped tests, and environment failures cannot establish regression coverage. Solo projects can record self-checks and indicate whether anyone independently verified the result. Existing review requirements still apply.

## How it adapts to your repository

- **Find the authoritative source.** Follow task-specific links from `AGENTS.md` or `CLAUDE.md` to designs and past discussions. Compare changed constraints and ongoing maintenance costs before asking an owner to revisit a decision.
- **Trace feedback through delivery.** Link duplicate community and social reports while retaining each original thread. Track the merge, available release, verification results, and user confirmation separately.
- **Learn from rework.** By default, independent failures with the same cause on three distinct dates qualify a lesson for consideration. Project thresholds take precedence. Count repeated accounts of an incident once. Investigate enforcement when a rule already exists and flag serious risks immediately.

The [audit matrix](references/audit-matrix.md) covers 14 dimensions. Small projects get related findings grouped together. Complex or high-risk projects get a detailed assessment. The [documentation guide](references/document-patterns.md) covers entry points, behavioral contracts, acceptance records, and lesson promotion.

## Permissions and evaluation

The skill reviews existing evidence and recommends acceptance checks. It does not run target code, revert a workspace, edit CI or permissions, start monitoring, send messages, merge, deploy, or publish. Authorized project members perform the suggested runtime checks. Review your client's file access and model data settings. Remove credentials and private information from shared examples.

The repository includes [13 evaluation scenarios](evals/evals.json) covering missing verification records, cross-channel reports, project-specific promotion rules, and more. Static checks cover metadata, documentation links, and case structure. See [Contributing](CONTRIBUTING.md) to run a separate behavior evaluation.

## Background and license

Yuga Sun's [article about Magpie's engineering workflow](https://yugasun.com/post/magpie-agent-native-software-development) describes the practices behind this project. Thanks to [yetone](https://github.com/yetone) and [Magpie](https://github.com/yetone/magpie) for sharing their work. See the [sources and adaptation notes](references/sources.md).

This independent project requires no Magpie installation. Released under the [MIT License](LICENSE).
