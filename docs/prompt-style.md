# 组件格式与官方依据

本文件说明本仓库 rules、commands 与 skills 的元数据字段和正文组织方式，供维护与审查这些组件的维护者核对。字段以 Agent Skills 规范与 Qoder 官方文档为准；官方未规定正文模板，组件正文不使用额外的仓库体例。Markdown 排版仍须通过 `scripts/mdcheck/check.py --strict`。

## skills

- 真源为 `plugin/skills/<name>/SKILL.md`，可选 `references/`，目录名与 frontmatter `name` 一致。
- `name` 必填，1–64 个字符，仅小写字母、数字与连字符，不以连字符开头或结尾。
- `description` 必填，非空且不超过 1024 字符，说明 skill 做什么与何时使用；14 个 skill 的 description 互不相同。
- frontmatter 只保留 `name` 与 `description`；Agent Skills 规范允许的可选字段（`license`、`compatibility`、`metadata`、`allowed-tools`）不启用，以兼容 Qoder 文档。
- 正文按官方推荐组织：用途与触发时机、指令（可分主题小节）、输入输出示例、常见边界情况；不强制固定章节名或节序。
- `SKILL.md` 不超过 500 行；详细材料放在 `references/`，在 `SKILL.md` 中用相对路径链接引用，引用保持一级深度。
- 说明性示例使用虚构数据（如 `example@test.invalid`、`13800000000`），不粘贴真实凭据或个人信息。

## rules

- Qoder 规则文件位于 `.qoder/rules/**/*.md`；本仓库源文件 `plugin/rules/global-agent-behavior-constraints.md` 保持无 frontmatter，Qoder 组装时由 `scripts/rules-front-matter/qoder.yml` 前置表头，DSH 包内保持无头。
- Qoder 文档定义的 rules frontmatter 字段为 `description`、`trigger`、`alwaysApply`、`glob`、`paths`；`trigger` 取 `always_on`、`manual`、`model_decision`、`glob`，存在时优先于 `alwaysApply`；未配置加载字段时默认始终生效。
- 本仓库表头使用 `description`、`trigger: always_on`、`alwaysApply: true`；不使用 Qoder rules 文档未列出的字段。
- 正文为普通 Markdown 指令，官方未规定正文结构；保持简洁、可判定并给出必要示例。源文件 UTF-8 字节不超过 131072。

## commands

- Qoder 命令位于 `.qoder/commands/**/*.md` 或插件 `commands/`；调用名由文件路径决定，子目录使用 `:` 分隔。
- frontmatter 使用 `name`（TUI 显示名，可选）与 `description`（必填）；本仓库 `plugin/shared/commands/constraints-check.md` 同时给出两者。
- 正文是执行命令时提交给模型的提示词，写直接指令、步骤与输出要求；不套用仓库模板。

## 全仓 Markdown

- 正文开头直接说明主题与适用范围，不写 `**定位**：`、读者/失败后果/成功判据或 `## 验收` 模板。
- 按主题命名的小节组织内容；原验收中的校验要求并入相关小节。
- `CHANGELOG.md`、`plugin/THIRD-PARTY-NOTICES.md`、`plugin/docs/DETAIL*.md` 与 `.github/PULL_REQUEST_TEMPLATE.md` 保持各自外部格式。

## 格式校验

- 单个 Markdown：`python3 scripts/mdcheck/check.py --strict <文件>`。
- 修改 skill 或 rules 后运行 `scripts/assemble.sh --check`，确认 14 个 skill 与 0 个软链。
- 组件契约由 `python3 -B -m unittest discover -s tests/skill -p 'test_*.py'` 校验。
