# Magpie 设计依据

本 Skill 是独立的项目工程规范诊断方法，非 Magpie 官方 Skill。基于 2026 年 11 月至 12 月的公开研究，将项目特定做法提炼为可迁移的文档与工程质量原则。

| 来源 | 提炼内容 |
| --- | --- |
| [11 天发了 1028 个版本，Magpie 是怎么让 AI 自主研发的？](https://yugasun.com/post/magpie-agent-native-software-development) | 本项目的背景文章：历史决策、三类工作循环、回退验证与经验晋升；发版数量是案例背景，不是本 Skill 的质量目标。 |
| [作者公开工作流](https://x.com/yetone/status/2109855710444237018) | 反馈处理、社交反馈与已合并代码的定期复查相互独立；经验来自实际交付与返工，而非监听本身。此 Skill 只检查相关文档和证据，不运行自动化 Loop。 |
| [作者关于产品决策的说明](https://x.com/yetone/status/2109872805668147561) | 历史产品讨论与设计文档共同支持新需求判断。Decide 将这一做法用于本地开发，查找项目可访问的记录，比较旧前提、新事实和适用范围。作者私人记忆未公开。 |
| [AGENTS.md](https://github.com/yetone/magpie/blob/main/AGENTS.md) | 简短指令入口，按任务读取相关文档。 |
| [子系统设计索引](https://github.com/yetone/magpie/blob/main/docs/subsystems/README.md) | 真实职责、运行路径、行为契约与变更证据。 |
| [工程规范](https://github.com/yetone/magpie/blob/main/docs/code-standards.md) | 可验证的行为、修复必须附回退失败的测试、审查者实际运行并绑定被审查提交；自动化检查优先于提示词。 |
| [LESSONS.md](https://github.com/yetone/magpie/blob/main/LESSONS.md) | 失败经验由规则、原因和证据构成；不同日期反复出现后晋升。 |
| [贡献规范](https://github.com/yetone/magpie/blob/main/docs/contributors.md) | 第三方贡献需要审查，明确维护者决策边界。 |
| [三端环境说明](https://x.com/yetone/status/2109856834010132602) | 通过实际运行环境确认产品行为，不仅依赖静态检查。 |
| [测试工作流](https://github.com/yetone/magpie/blob/main/.github/workflows/test.yml)、[发行工作流](https://github.com/yetone/magpie-releases/blob/main/.github/workflows/release.yml) | 区分文档规定、配置所显示的门禁和真实执行记录。仅凭公开配置不能证明每一次发行都通过强制门禁。 |
| [Issue #8171](https://github.com/yetone/magpie/issues/8171) 和 [v0.1.5086](https://github.com/yetone/magpie-releases/releases/tag/v0.1.5086) | 根据背景文章，维护者先回复版本号，随后发布，用户再确认。回复、版本实际可用与用户确认是三个独立事件。 |
| [审查记录 #1311](https://github.com/yetone/magpie/pull/1311) | 回退检查作为审查项：撤掉修复后测试以真实 `FAIL` 失败，而不是编译错误。 |

适配说明：检查矩阵、优先级、独立复发去重、项目分级裁剪、人工批准边界、审计报告格式均为本 Skill 的设计建议，并非 Magpie 对外承诺的规则。不要直接复制 Magpie 的产品偏好、测试命令、验收步骤、发布通知渠道、晋升阈值或内部基础设施。引用的上游文档会变化，审计目标项目时以其实际证据为准。
