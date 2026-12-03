# Agent Native Engineering

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

一个面向 AI Agent 参与软件研发的工程规范 Skill。受 [Magpie](https://github.com/yetone/magpie) 的研发实践启发，帮助团队检查项目规范、补齐必要文档，并将真实失败经验转化为可以复用、验证的工程规则。

**目标不是让 Agent 发更多版本，而是让每次交付更可靠，让已经解决的问题不再反复出现。**

## 能做什么

| 模式 | 用途 | 示例指令 |
| --- | --- | --- |
| Audit（默认） | 只读检查项目规范、证据和执行机制，提供优先级建议 | 检查当前项目的 Agent 研发规范，给出改进建议 |
| Bootstrap | 基于真实仓库增量补齐必要的规范文档 | 参考 Magpie 研发思想，帮我补齐项目规范 |
| Learn | 检查实际失败与返工记录，建议经验如何合并、晋升或转化为检查 | 检查 LESSONS，哪些经验应该进入正式规范？ |

检查覆盖 Agent 上下文、产品判断、架构、变更范围、回归测试、真实环境、审查与交付、并行隔离、发布门禁、反馈、贡献治理、经验沉淀和效果衡量，共 13 个维度。详见[检查矩阵](references/audit-matrix.md)。

## 安装

本项目遵循 [Agent Skills](https://agentskills.io/) 的目录约定，无额外运行时依赖。将整个仓库目录复制到所用 Agent 的技能目录中，保留 `SKILL.md` 和 `references/` 的相对位置。

例如，在目标软件项目根目录中执行（将 `SOURCE` 替换为本仓库的实际路径）：

```bash
SOURCE="$HOME/Desktop/claw-projects/agent-native-engineering"
DEST=".agents/skills/agent-native-engineering"
# 使用尚未存在的目标路径，避免覆盖已有技能。
if [ ! -e "$DEST" ]; then
  mkdir -p "$DEST"
  cp "$SOURCE/SKILL.md" "$DEST/"
  cp -R "$SOURCE/references" "$DEST/"
fi
```

Claude Code 项目技能可将 `DEST` 换成 `.claude/skills/agent-native-engineering`；个人级安装则使用相应客户端支持的用户技能目录。不同客户端的发现和调用方式可能不同。如果没有技能发现功能，直接请 Agent 阅读本仓库的 `SKILL.md` 并遵循其中指引。

## 快速开始

在希望检查的软件项目中打开 Agent，发出以下指令之一：

- **只读评估：** 使用 `agent-native-engineering` 检查当前项目，列出有证据的规范缺口和 P0/P1/P2 改进建议，不修改文件。
- **补齐规范：** 使用 `agent-native-engineering` 完善当前仓库的研发规范，优先保留并复用已有文档。
- **经验复盘：** 使用 `agent-native-engineering` 分析已有失败记录，找出重复发生的错误，建议哪些规则应该晋升，哪些需要变成可验证的检查。

Audit 会区分文档描述、配置实现与真实运行证据，并明确列出未知项。Bootstrap 仅在明确授权时修改规范文档；不自动修改 CI、执行发布或发送消息。

## 核心原则

1. **上下文按需加载：** 简短的 Agent 指令入口按任务链接到真实的设计与工程约定。
2. **规则有证据：** 每条建议依据现有代码、文档、配置或实际任务记录，不凭空制定产品政策。
3. **验证真实行为：** 区分构建、自动测试、实际运行和用户验收，明确未验证项。
4. **文档与门禁分开：** 能够机械判断的质量要求，优先建议用测试或检查来验证，而不是仅增加提示词。
5. **经验持续积累：** 从真实失败提炼候选规则；重复发生时再评估晋升。有规则却反复出错时，优先改善执行机制。

## 文档组织

Skill 会结合项目规模与风险裁剪规范，不强制创建所有文件。小型 CLI 可以只保留 `AGENTS.md` 和已有开发指南；大型系统则按模块职责组织子系统文档、产品决策、测试与发行规范、失败经验等。详见[文档结构与写法](references/document-patterns.md)。

## 仓库结构

```text
agent-native-engineering/
├── SKILL.md                     # 技能入口
├── references/
│   ├── audit-matrix.md          # 13 个检查维度
│   ├── document-patterns.md     # 文档组织、规则写法与经验晋升
│   └── sources.md               # 公开研究依据及适用边界
├── evals/
│   └── evals.json               # 可复用评估场景
├── README.md
├── CONTRIBUTING.md
└── LICENSE
```

## 验证与贡献

[评估用例](evals/evals.json)包含桌面应用只读审计、小型 Python CLI 规范补齐、历史失败经验晋升三个场景。原始 Skill 已通过这三个独立 Agent 模拟场景的人工评估；这不是生产环境端到端认证，也不代表不同模型或客户端一定产生相同结果。

欢迎提交新的真实工程场景、检查维度改进和评估用例。请遵循[贡献指南](CONTRIBUTING.md)。

## 致谢与许可证

受 yetone 开源项目 Magpie 的公开研发实践启发。原始依据及适配边界见 [sources.md](references/sources.md)。本项目是独立的 Skill，并非 Magpie 官方组件，也不需要安装 Magpie。

使用 [MIT License](LICENSE) 开源。
