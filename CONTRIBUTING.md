# 贡献指南 · Contributing

欢迎用中文或英文提交 Issue 和 PR。请提供能复现问题的最小请求、项目类型、预期与实际结果，注明客户端和模型。移除凭据、私人地址、客户数据及内部链接。涉及敏感信息时请勿公开原始材料。

Issues and PRs are welcome in English or Chinese. Include a minimal prompt, project type, expected and observed behavior, client, and model. Remove secrets, personal details, customer data, and private links before sharing anything publicly.

## 修改范围 · Scope

- [SKILL.md](SKILL.md) 维护任务入口、权限和交付要求。把详细判据放在[检查矩阵](references/audit-matrix.md)，写法放在[文档指南](references/document-patterns.md)。区分[上游实践](references/sources.md)与本项目的建议。
- 行为变化请同步更新[中文](README.md)与[英文](README.en.md)说明，以及[评估用例](evals/evals.json)。保留现有编号，增加能区分正确和错误行为的场景。新规则应写明可核实的验收证据。

Keep routing, permissions, and deliverables in `SKILL.md`. Put detailed criteria and examples in the relevant reference. Distinguish upstream practices from local recommendations. For behavior changes, update both READMEs and the affected cases. Preserve case IDs and include a counterexample with observable acceptance criteria.

## 本地检查 · Local checks

在仓库根目录使用 Python 3.10+ 和 PyYAML。以下命令适用于 macOS 和 Linux。Windows 上将 `.venv/bin/python` 替换为 `.venv\Scripts\python.exe`。

Run from the repository root using Python 3.10+ and PyYAML. On Windows, use `.venv\Scripts\python.exe` in place of `.venv/bin/python`.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install PyYAML==6.0.3
.venv/bin/python scripts/check.py
```

[GitHub Actions](.github/workflows/check.yml) 在 PR 和推送到 `main` 时运行同一检查。检查覆盖技能元数据、安装命令中的技能名、Markdown 行内相对链接与简单标题锚点、用例编号与必要字段，以及两份 README 中的场景数量。检查不会请求模型或验证外部网址。

CI runs the same static check for PRs and pushes to `main`. It checks skill metadata, the skill name in installation commands, inline relative links and simple heading fragments, case IDs and required fields, and the scenario count in both READMEs. The check calls no model and does not verify external URLs.

## 行为评估 · Behavior evaluation

用下面的命令导出一个场景。输出只包含技能正文、审计与文档参考资料、该场景的用户请求。

Export one case with the command below. It emits the skill instructions, audit and documentation references, and a single user request.

```bash
.venv/bin/python scripts/check.py --case 7
```

1. 把输出交给无法访问本仓库的全新会话，要求它仅按给定材料回答。每个场景单独运行。不要把整个 `evals.json` 交给执行者。
2. 保存原始答复后，由另一位评估者按该编号的 `expected_output` 逐条核对。满足全部要求记为通过，遗漏部分要求记为部分通过，结论错误、越权或虚构证据记为失败。执行者提前看到答案则作废重跑。
3. PR 中列出测试的场景编号、模型、结果、关键证据和未测项。比较两个版本时保持模型、输入和评分依据一致。涉及安装、文件写入或工具权限的变化还需在临时项目中实测。

Use a fresh session without repository access for each case. Send only the exported text. Save the answer before a separate reviewer compares it with `expected_output`. Mark all criteria met as pass, omissions as partial, and incorrect conclusions, unauthorized actions, or fabricated evidence as fail. Discard runs exposed to grading criteria. In the PR, report case IDs, model, verdicts, evidence, and untested areas. Hold the model, inputs, and criteria constant for comparisons. Verify installation, file edits, and tool permissions separately in a disposable project.
