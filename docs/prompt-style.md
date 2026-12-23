# 提示词与 spec 写法

**定位**：规定本仓库规则、skill、references、命令与文档的写法；防止规则缺少可执行约束、文档与实现脱节，或机械套用模板把说明写成空话。

本文件适用于 `rules/`、`skills/`、`shared/commands/`、`AGENTS.md`、`CONTRIBUTING.md`、`GOVERNANCE.md`、`SECURITY.md` 以及 `docs/` 中除 `DETAIL*.md` 外的文档。README、插件与 npm 说明、术语表和派生索引按说明与索引体例书写，不强制套用定位或验收模板；`CHANGELOG.md`、`THIRD-PARTY-NOTICES.md`、`docs/DETAIL*.md`、`.github/PULL_REQUEST_TEMPLATE.md`、`locale/*.json` 与清单保持各自的外部格式。规则语义以 [rules/global-agent-behavior-constraints.md](../rules/global-agent-behavior-constraints.md) 为准。

## 规范文档

- 规范文档开头用 `**定位**：` 写明对象与要防止的失败后果，并在首段或 `## 适用范围` 写清适用范围、排除项与效力关系。
- 规范要求按主题小节组织，使用自然祈使句或陈述句；只在真正设定义务、禁止、例外与许可时使用「必须 / 不得 / 应当 / 可以」。不得为了凑格式给每条列表项强行加情态动词，也不得把原有建议升格为强制要求。
- 每条规则写清触发条件、义务、必要例外、证据或失败后果；禁止项与关键失败后果用粗体，不整段加粗。
- 规范文档末尾保留 `## 验收`，`SKILL.md` 在 `## 核心规则` 末尾保留 `### 验收`；验收写成可复核的检查项、命令或证据，不写自指、重复正文或无法判定的条目。
- 规则、skill 与仓库文档不得写来源、取证日期、历史沿革、新旧对照或迁移说明；`CHANGELOG.md` 与 `docs/release.md` 的迁移、回滚步骤可以写当前流程要求。

## skill 与 references

- skill 真源为 `skills/<name>/SKILL.md` 与 `references/`；frontmatter 只保留 `name` 与 `description`，`name` 与目录名一致；`description` 写明管辖范围与触发条件，包含「当……时必须加载本 skill」，按 UTF-8 计不超过 1024 字节，14 条互不相同。
- `SKILL.md` 按 `# 标题` → 概述 → `## 何时使用` → `## 核心规则`（`###` 主题小节，末尾 `### 验收`）→ 可选 `## 工作流程` → `## 参考资料` 组织。概述用一到三句说明该 skill 防止的失败后果，不复述 description。
- `## 何时使用` 列触发条件，不重复 frontmatter；`## 参考资料` 逐行列出本 skill 的全部 `references/*.md`，每个文件一句话说明阅读时机。
- references 每个文件以 `# 标题` 开头，首段用 `**定位**：` 写明范围与失败后果；正文按主题 `##` 分组，规则以自然祈使句或陈述句列出，关键禁止项与失败后果加粗；不再强制每条列表项含情态动词。
- references 自包含，不指向仓库脚本或外部深层链接；同 skill 内可以引用兄弟 references 文件。不得跨 skill 复制正文；正文与 references 之间、跨 skill 之间不得出现超过 80 字符的逐字重复块。
- 每个 references 文件末尾保留 `## 验收`，写该文件领域内可执行的检查，不写与正文重复或无法判定的句子。

## 规则文件

- `rules/global-agent-behavior-constraints.md` 保持无 frontmatter、UTF-8 字节不超过 131072；导语写明不变量组成、红线优先与违反即失败的判定。
- 平台规则表头只由 `scripts/rules-front-matter/qoder.yml` 在组装时前置，包含 `name`、`description`、`trigger`、`alwaysApply`；源规则文件与 DSH 包内 `rules/` 保持无头。skill 的 frontmatter 才限定为 `name` 与 `description` 两字段。
- 规则条目按主题小节组织，一条一个要点；被其他条目引用的规则用粗体标签开头；红线整条加粗，普通要求不加粗。
- 末尾保留 `## 验收`，列出交付前核对语义与适用性的检查项。
- 规则文件与 skill 面向任意项目，不写入本仓库专属的脚本、路径、版本号或校验设施；本仓库维护要求写在 AGENTS、CONTRIBUTING 与 `docs/`。

## 文档与命令

- 仓库文档必须与脚本、清单、测试、工作流和实际实现一致；平台侧无法由仓库验证的配置写成当前状态，不写成强制事实。
- 操作类文档把步骤写清顺序与命令；`CHANGELOG.md` 采用 Keep a Changelog 1.1.0，Release 说明由对应版本节生成。
- `shared/commands/constraints-check.md` 保留 frontmatter 的 `name`、`description` 与 `argument-hint`，写明审查步骤、输出与验收，只审查不执行。
- README、插件与 npm 说明、术语表、内容地图与提示词台账按各自读者书写，安装命令、包内容、版本范围与 skill 数量必须与实际清单一致，不强制添加 `**定位**：` 或 `## 验收`。

## 语言与格式

- **禁止废话文学**：不写空话、套话、同义反复、空洞背景与无信息量总结；**删除后不改变理解的内容不得保留**。
- 每个段落、列表项与引用块各占一行，段内不手工换行；不按字数折行，不拆断行内代码、链接、URL、表格与标识符。
- 标题、表格、代码、HTML 与 frontmatter 保持原结构；不使用 Tab，文件以单个换行结尾，遵循 `scripts/mdcheck/check.py --strict` 的格式要求。
- 加粗只用于关键结论、禁止项、失败后果与风险；文件名、命令与标识符使用行内代码。
- 重写时删除被替代的旧内容，不保留新旧两套；已确定不再使用的内容直接清理。

## 校验

- 单文件 Markdown：`python3 scripts/mdcheck/check.py --strict <文件>`。
- 修改 skill 或 rules 后运行 `scripts/assemble.sh --check`；仅在需要两端项目级入口联调时运行 `dev`，用后清理生成目录。
- 代码块示例须与正文规则一致：

```text
- **不得将密码、私钥、机密 API key、会话令牌或含凭据的连接串写入输出、日志、提交或错误报告**；公钥与可发布密钥经核实确属公开的，可以共享。
```

## 验收

- 全部规范文档通过 `python3 -B -m unittest discover -s tests/skill -p 'test_*.py'`，包括定位、验收节位置、无条文编号与 skill 契约。
- 全部 Markdown 通过 `scripts/check.sh` 内的逐文件 `mdcheck --strict` 检查。
- 修改 rules 或 skills 后通过 `scripts/assemble.sh --check`，并确认 skill 数量为 14、规则字节不超过 131072。
- 人工核对每条规范要求具备触发条件、义务、必要例外与失败后果；对照实际代码、清单与工作流确认文档事实无漂移。
