# Agent Native Engineering

简体中文 | [English](README.en.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-blue)](https://agentskills.io/)

**让 Agent 理解你项目的研发规范，并帮助团队持续改进这些规范。**

一个受 [Magpie](https://github.com/yetone/magpie) 研发实践启发的 Agent Skill，适用于新项目的工程规范建设，也适用于已有项目的规范检查和研发复盘。

## 为什么需要这个 Skill？

Agent 写代码越来越快，但在实际研发中，我们仍然经常遇到这些问题：

- 每次开启新会话，都要重新解释项目背景和一些早已确定的设计原则。
- `AGENTS.md` 越写越长，Agent 却不知道修改某个模块前该看哪份文档。
- 测试全部通过，用户实际遇到的问题却没有解决。
- 同一类错误反复出现，之前的返工经验没有被后续任务利用。
- 文档里要求测试通过才能发版，实际的 CI 配置却未必执行了这项要求。
- 修复 PR 只写“测试通过”，没有任何证据表明测试能抓住这个错误。

这些问题很难只靠更强的模型解决。Agent 同样需要清晰的项目知识、可验证的工程约束，以及来自实际研发的反馈。

Agent Native Engineering 帮助团队从现有仓库出发，把这些基础工作做好，而不是机械地复制其他项目的规范。

## 快速开始

### 1. 安装 Skill

本项目遵循 [Agent Skills](https://agentskills.io/) 规范，推荐使用 [skills CLI](https://github.com/vercel-labs/skills) 安装（需要 Node.js 22.20 或更高版本）。

在目标项目根目录执行：

```bash
npx skills add yugasun/agent-native-engineering --skill agent-native-engineering
```

按提示选择使用的 Agent，例如 Claude Code、Codex 或 Cursor。默认安装到当前项目；如需跨项目共享，使用全局安装：

```bash
npx skills add yugasun/agent-native-engineering --skill agent-native-engineering -g
```

也可以通过 SSH 地址安装：

```bash
npx skills add git@github.com:yugasun/agent-native-engineering.git --skill agent-native-engineering
```

更多客户端和安装选项见 [skills CLI 文档](https://github.com/vercel-labs/skills/blob/main/docs/commands.md#skills-add)。

### 2. 在项目中使用

打开对应项目，向 Agent 发出以下指令：

```text
使用 agent-native-engineering 检查当前项目的研发规范，
分析现有文档、测试、CI 与实际代码是否一致，
按优先级给出改进建议和验收条件。先不要修改文件。
```

根据任务需要选择三种模式：

| 模式 | 适合什么时候使用 | 示例指令 |
| --- | --- | --- |
| **Audit · 规范审计** | 已有项目，希望找出规范缺口和执行机制中的问题 | 检查当前项目的 Agent 研发规范 |
| **Bootstrap · 规范补齐** | 新项目或准备引入 Agent 研发，希望完善必要文档 | 帮我补齐项目规范，优先复用已有文档 |
| **Learn · 工程复盘** | 经常返工或发现重复错误，希望改善长期规则 | 检查 LESSONS，建议哪些经验应该进入正式规范 |

Audit 是默认模式，只读。只有明确要求补齐或更新规范时，Skill 才修改相应的 Markdown 文档。

## 实际会输出什么？

以一个支持 macOS 和 Windows 的桌面应用为例，假设仓库中的 `AGENTS.md` 要求发版前测试通过，但测试只在 PR 工作流里运行，发行工作流没有显示测试前置条件。

依据这些静态证据，Skill 可以给出类似下面的审计结果：

| 优先级 | 发现与证据 | 建议 | 验收条件 |
| --- | --- | --- | --- |
| P1 | `release.yml` 未体现对测试成功的依赖，外部门禁未知 | 核实发行门禁，并绑定测试与待发行版本 | 未满足必要测试条件时不能发布 |
| P1 | README 声明支持两个平台，但没有实际运行记录 | 按变更影响补充真实环境验证要求 | 记录实际运行的平台、版本、结果及未测项 |
| P1 | 修复 PR 只记录“测试通过”，没有撤掉修复后的失败证据 | 把回退验证写成验收条件 | 撤掉修复后目标测试真实失败并点名行为，恢复后通过，审查者复现 |
| P2 | `AGENTS.md` 只有笼统的质量要求 | 链接已有架构和开发指南，明确任务验收方式 | Agent 能定位相关约定、检查入口及验收要求 |

这是模拟示例，不是对任何实际项目的审计结论。小型项目默认采用轻量报告，集中呈现需要行动的问题和验收条件；大型或高风险项目使用完整检查矩阵。两者均检查适用维度、说明证据边界和文档补齐建议。

Skill 会区分**已满足、部分满足、缺失、冲突、未确认、不适用**。不会因为存在某个规范文件就认定规则已落实，也不会将无法取得证据的远端配置判断为不存在。

## 修复必须能被回退验证

Magpie 的工程规范要求，每一次修复都附带一个“没有这次修复就会失败”的测试。验收时把旧代码放回去，目标测试必须以点名具体行为的真实 `FAIL` 失败；编译错误和跳过的测试都不算。恢复修复后确认通过，并把测试名和失败信息写进提交。

这一步决定了测试是在守着这段逻辑，还是根本没走到。只跑一遍绿灯，和没有测试的差别没有想象中大。Skill 在审计时会检查修复是否留下了这类证据，在补齐规范时会把回退验证写成验收条件。

## 检查哪些方面？

[完整检查矩阵](references/audit-matrix.md)包含 14 个维度，可按项目实际特点裁剪：

| 领域 | 检查维度 |
| --- | --- |
| 项目知识 | Agent 上下文、产品判断与范围、子系统设计 |
| 工程实现 | 修改范围、测试与回归、修复验证、真实环境 |
| 协作交付 | 审查与交付证据、并行隔离、发布与质量门禁 |
| 用户协作 | 反馈处理、贡献与风险 |
| 持续改进 | 复盘与知识、效果衡量 |

## 补齐哪些规范文档？

Skill 不要求每个项目都采用相同的目录结构。它会先识别现有权威文档，再根据实际缺口决定补充或新增哪些内容。

| 文档建议 | 用途 |
| --- | --- |
| `AGENTS.md` 或 `CLAUDE.md` | Agent 指令入口，按任务指向相应规范 |
| `docs/code-standards.md` | 代码修改、回归测试、审查和验收要求 |
| `docs/subsystems/` | 模块职责、运行路径、关键行为契约 |
| 产品文档或 ADR | 已确认的产品取舍、设计原因和重新评估条件 |
| `LESSONS.md` | 有证据的失败经验、候选规则及晋升记录 |
| `CONTRIBUTING.md` | 反馈处理、贡献审查和维护者决策边界 |
| 发行或验收指南 | 支持环境、验证状态与发行审批要求 |

例如，一个内部小型 CLI 已有 `AGENTS.md` 和 `docs/dev-guide.md`，可能只需增量完善开发指南，不需要再创建上述全部文件。

详细写法见[规范文档组织指南](references/document-patterns.md)。

## 让规范从真实研发中生长

Magpie 特别值得借鉴的一点，是它把日常返工中发现的问题记录在 `LESSONS.md`，并将反复出现的经验纳入工程规范。

```mermaid
flowchart TD
    A[研发任务] --> B[验证与审查]
    B --> C[失败与返工证据]
    C --> D[候选经验]
    D --> E{是否已有对应规则}
    E -->|已有| F[检查规则的执行与验证机制]
    E -->|没有| G{是否满足晋升条件}
    G -->|否| H[保留候选经验]
    G -->|是| I[建议更新正式规范]
    F --> J[建议可验证的改进]
    I --> J
    J --> K[后续任务检查复发情况]
    K --> A
```

Skill 借鉴了这一方法，并采用三个不同日期的独立失败作为默认的候选晋升条件，允许沿用项目已有的阈值。同一次事故被记录多次不会增加独立复发次数；已有规范反复失效时，优先调查执行机制；严重问题则应立即提醒维护者处置。

能通过测试或自动化检查判断的规则，优先建议转化为可验证的工程约束，而不是一味增加提示词。规则数量、提交数量和发版频率都不是质量改善的证据。

## 使用边界

这是一个工程规范诊断与文档维护 Skill，不是自动研发或发布系统。它不会自动启动持续监听、执行不受信任的外部代码、修改 CI 或权限、合并代码、部署、发布或发送消息。涉及这些事项时，只提供建议和验收条件，由项目负责人另行决定。

未经确认的产品决策、环境能力及审批政策不会被编造成项目现行规范；未执行的测试也不会被描述为通过。

## 仓库结构

```text
agent-native-engineering/
├── SKILL.md                     # 技能入口
├── references/
│   ├── audit-matrix.md          # 工程检查矩阵
│   ├── document-patterns.md     # 文档组织与经验晋升
│   └── sources.md               # 公开研究依据
├── evals/
│   └── evals.json               # 可复用评估用例
├── README.md
├── README.en.md                 # 英文 README
├── CONTRIBUTING.md
└── LICENSE
```

## 评估与贡献

目前提供八个[评估场景](evals/evals.json)：

- 桌面应用规范审计：区分文档要求、CI 配置和真实验证证据。
- 小型 Python CLI 规范补齐：复用既有文档，不引入不适用的治理流程。
- 历史经验晋升：区分重复记录、独立复发、已有规则失效和严重问题。
- 小型 CLI 轻量审计：合并相关发现，减少重复报告。
- 最小规范补丁：以权威文件链接代替重复的实现和测试说明。
- 回退验证：区分“测试通过”和“撤掉修复后测试真实失败”的修复证据。
- 反馈与决策闭环：发布后回告版本，拒绝说明理由，推翻既有取舍需负责人确认。
- 合并后复盘：从已合并交付的复查中提炼候选经验，已有规则先查执行机制。

初始版本通过了前三个独立 Agent 模拟场景的人工评估。随后在本地 Python CLI Demo 中使用 Codex 实际安装并运行 Audit、Bootstrap 和 Learn 三种模式，均完成端到端验证。后两个回归场景来自该次实测发现；回退验证、反馈闭环与合并后复盘三个场景来自对 Magpie 公开实践的分析，尚未运行独立 Agent 评估。尚未验证大型项目或进行跨模型基准测试。

欢迎改进检查矩阵、规则写法和评估用例。提交贡献前请阅读[贡献指南](CONTRIBUTING.md)。

## 致谢与许可证

感谢 [yetone](https://github.com/yetone) 分享 Magpie 的研发实践，以及项目中的 [工程规范](https://github.com/yetone/magpie/blob/main/docs/code-standards.md)、[子系统设计文档](https://github.com/yetone/magpie/blob/main/docs/subsystems/README.md) 和 [LESSONS.md](https://github.com/yetone/magpie/blob/main/LESSONS.md)。更多来源与适配边界见[研究依据](references/sources.md)。

本项目是独立的 Skill，与 Magpie 官方项目无隶属关系，也不要求安装 Magpie。

[MIT License](LICENSE)
