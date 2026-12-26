# Agent Native Engineering

简体中文 · [English](README.en.md) · [MIT](LICENSE) · [贡献指南](CONTRIBUTING.md)

**让 Agent 根据项目已有的设计、测试和交付记录，判断一条工程规范是否真的管用。**

比如，修复 PR 写着“37 个测试全部通过”。新增的测试能重现用户遇到的崩溃吗？发布的版本包含这次修复吗？用户收到验证结果了吗？这个 [Agent Skill](https://agentskills.io/specification) 会沿着这些问题查证，指出还缺哪条证据，以及怎样验收。

默认只读。明确要求补齐或更新规范时，才会修改目标项目的 Markdown 文档。

## 快速开始

在要检查的项目根目录运行以下命令，按 [skills CLI](https://github.com/vercel-labs/skills) 提示选择客户端。使用 `npx` 需要安装兼容该 CLI 的 Node.js 和 npm。

```bash
npx skills add yugasun/agent-native-engineering --skill agent-native-engineering
```

在该项目中打开支持 Agent Skills 的客户端，例如 Codex 或 Claude Code，试着发出第一条请求。

```text
使用 agent-native-engineering 做一次只读审计。选一条关键用户路径，
对照项目指南、实现、测试和 CI，按风险列出有证据的问题和最小验收条件。
区分已核实与未确认的事项，不修改文件。
```

<details>
<summary>全局安装、SSH 和本地试用</summary>

全局安装可供多个项目使用。

```bash
npx skills add yugasun/agent-native-engineering --skill agent-native-engineering -g
```

已配置 GitHub SSH 的用户也可以使用仓库地址。

```bash
npx skills add git@github.com:yugasun/agent-native-engineering.git --skill agent-native-engineering
```

如果本地已检出本仓库，在旁边的目标项目中安装工作副本即可试用未发布的改动。按实际位置调整路径。

```bash
npx skills add ../agent-native-engineering --skill agent-native-engineering
```

手动安装时，将 `SKILL.md`、`references/` 和 `LICENSE` 一起放入客户端技能目录下的 `agent-native-engineering/`。使用技能无需运行本仓库的 Python 检查脚本。

</details>

## 选择任务

用自然语言说明目标和范围即可。指定单条需求、PR 或反馈时，Skill 会聚焦相关证据。

| 模式 | 可以直接这样问 | 交付 |
| --- | --- | --- |
| **Audit · 审计** | 对照旧 ADR，判断新供应商的降价是否足以改变接入决策。 | 原取舍、变化的事实、待核实成本和需要负责人确认的选项 |
| **Bootstrap · 补齐** | 给这个个人 CLI 补齐修复验收要求，直接更新现有开发指南。 | 最小文档改动、检查结果和未验证项。保留现有命令与入口 |
| **Learn · 复盘** | 复查最近返工的 PR 和 LESSONS，只建议哪些经验值得写进规范。 | 独立事件、原因、已有规则为何失效、晋升建议和验证办法 |

只要要求“预览补丁”或“只给建议”，任何模式都保持只读。没有仓库访问权限时，可以直接提供脱敏材料，结论会注明证据范围。

## 一份审计结果长什么样

假设桌面应用的 `test.yml` 只在 PR 时跑测试，`release.yml` 在推送标签时发布。某次修复已随 v2.1 发布，原 Issue 已关闭，缺少运行结果和用户回复。下面是示例摘录。

| 优先级 | 发现与证据 | 最小验收条件 |
| --- | --- | --- |
| P1 | 发布流程未显示对测试的依赖。远端保护规则未知 | 核实门禁覆盖发布提交。在隔离环境验证测试失败会阻止发行 |
| P1 | PR 只给出通过数，无法判断回归测试能否捕获原缺陷 | 保留测试，仅撤掉修复，记录因目标行为失败的测试名与输出。恢复后同一测试通过，审查者在对应提交复现 |
| P2 | 原帖没有可用版本、验证结果或用户确认记录 | 向原帖说明 v2.1 已可用、验证结果尚未提供、需要补测的场景，并请用户确认 |

编译失败、测试跳过和环境故障都不能证明回归测试有效。个人工具可以保留自验记录并注明独立复核状态。已有评审要求继续生效。

## 如何适配你的项目

- **先找权威来源。** 从 `AGENTS.md` 或 `CLAUDE.md` 按任务定位设计文档与历史讨论。新需求涉及旧取舍时，比较约束和持续维护成本，把未确认的决定交给负责人。
- **沿反馈追到交付。** 社区和社交渠道的同一问题合并跟踪，保留每个原帖。分别核对合并提交、实际可用版本、验证结果和用户确认。
- **从返工提炼规则。** 默认在三个不同日期出现同因独立失败时建议晋升，优先采用项目自己的阈值。同一事故的多次转述只计一次。已有规则反复失效时先查执行机制，严重风险立即提示。

[检查矩阵](references/audit-matrix.md)覆盖 14 个维度。小项目会合并同源问题，复杂或高风险项目会展开适用维度。[文档指南](references/document-patterns.md)给出入口、行为契约、验收记录和经验晋升的写法。

## 权限与验证范围

Skill 只检查现有证据并提出验收要求。它不执行目标项目代码、不撤改工作区、不改 CI 或权限，不启动监听、发消息、合并、部署或发布。建议的实跑步骤由获授权的团队执行。使用前请确认客户端的文件访问和模型数据处理设置，分享样本前移除凭据与私人信息。

仓库提供 [13 个评估场景](evals/evals.json)，包括缺失验证记录、跨渠道反馈和自定义晋升规则。提交检查覆盖元数据、文档链接和用例结构。行为评估需单独运行，方法见[贡献指南](CONTRIBUTING.md)。

## 背景与许可

本项目源于 Yuga Sun 的文章[《11 天发了 1028 个版本，Magpie 是怎么让 AI 自主研发的？》](https://yugasun.com/post/magpie-agent-native-software-development)。感谢 [yetone](https://github.com/yetone) 和 [Magpie](https://github.com/yetone/magpie) 分享工程实践。详见[来源与适配说明](references/sources.md)。

本项目独立维护，使用时无需安装 Magpie。采用 [MIT 许可证](LICENSE)。
