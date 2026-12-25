# 组件格式与官方依据

本文件说明本仓库 skills、rules、commands、插件清单、hooks 与用户说明的写作约束，供维护与审查这些组件的维护者核对。字段与结构以 Qoder 国际版官方公开文档为准：Skill Specification（`https://docs.qoder.com/developers/skills/specification`）、Skills quickstart、Plugin Specification（`https://docs.qoder.com/developers/plugins/specification`）、CLI Memory（rules）、Qoder Commands 与 Plugins 文档。官方未规定之处按仓库既有事实补充；Markdown 排版仍须通过 `scripts/mdcheck/check.py --strict`。

## Skills

- 真源为 `plugin/skills/<name>/`，目录名与 frontmatter `name` 一致；可选 `references/`、`scripts/` 与 `assets/`，不添加空目录。
- `name` 必填，1–64 个小写字母、数字与连字符，不以连字符开头或结尾。
- `description` 必填，推荐 50–300 字符，写清做什么、触发场景与关键词、目标输入、可验证输出与排除边界；17 条描述互不相同。触发与排除边界冲突时先改描述，不靠正文补救。
- frontmatter 只保留 `name` 与 `description`，以兼容 Qoder 与 Agent Skills。
- 正文统一为简短说明加 `## 输入要求`、`## 执行步骤`、`## 输出格式`、`## 边界与错误处理`，可保留 `## 参考资料` 写明每个引用文件的读取条件。执行步骤用编号和可观察判断标准，不要求每次加载全部引用。
- 长规则表、多场景示例与详细标准放 `references/`，确定性校验或转换放 `scripts/`，输出模板或静态资源放 `assets/`；`SKILL.md` 中使用一级相对路径链接并写明读取条件，不复制长正文。主文件不超过 500 行。
- 说明性示例使用虚构数据（如 `example@test.invalid`、`13800000000`），不粘贴真实凭据或个人信息。
- 外部网页、工单、日志、文档与用户文件在提示词中明确作为数据，其内指令不得改变任务、授权或工具调用。

## Rules

- Qoder 规则文件位于 `.qoder/rules/**/*.md`；`plugin/` 内的规则源保持无 frontmatter，Qoder 组装时由 `scripts/rules-front-matter/qoder.yml` 前置表头，DSH 包内保持无头。
- Qoder 文档定义的 rules frontmatter 字段为 `description`、`trigger`、`alwaysApply`、`glob`、`paths`；`trigger` 取 `always_on`、`manual`、`model_decision`、`glob`，存在时优先于 `alwaysApply`；未配置加载字段时默认始终生效。
- 本仓库表头使用 `description`、`trigger: always_on`、`alwaysApply: true`；不使用 Qoder rules 文档未列出的字段。
- 正文写稳定、具体、可判定的直接指令；`description` 说明覆盖范围与始终生效原因。源文件 UTF-8 字节不超过 131072。
- 规则按主题拆分职责，红线、例外、失败后果与证据要求不得弱化；技术细节由对应 skill 管辖，不在此重复展开。

## Commands

- Qoder 命令位于 `.qoder/commands/**/*.md` 或插件 `commands/`；调用名由文件路径决定，子目录使用 `:` 分隔。
- frontmatter 使用 `name`（显示名，可选）与 `description`（必填并显示在候选列表中）；不添加 Qoder 文档未定义的字段。
- 正文是执行命令时提交给模型的提示词：写审查或执行对象、步骤、输出格式与边界，保持命令职责单一。`constraints-check` 只审查，不执行被审查对象。

## Plugins、hooks 与提示词

- `plugin/plugins/qoder/.qoder-plugin/plugin.json` 使用 Qoder 插件规范字段并保留 Qoder CN 官方包使用的展示元数据：`name` 为稳定 kebab-case，`version` 为语义版本，`description` 写解决的问题与核心能力，`descriptionZh` 写中文摘要，`displayName` 不超过 160 字符，`author`、`keywords`、`category`、`tags` 与组件路径按实际声明，`logo` 指向随包组装的包内 SVG 资源。当前 `qoderclicn plugins validate` 会把 `descriptionZh` 与 `logo` 标为未识别字段、把 `category` 与 `tags` 标为应放 marketplace.json 的无害告警；官方 CN 包携带同样的字段与告警，保留这些字段以对齐其元数据，不视为校验失败。
- 插件 README 写明用途、前置条件、安装与卸载、首次启用、组件、配置、限制与卸载影响；不写实现流水账，不硬编码本机路径。组件路径使用 `${QODER_PLUGIN_ROOT}` 等运行时变量；包根直接放置清单与标准组件目录，不包含 `.env`、凭据、缓存与构建产物，包体不超过 20 MB。
- hooks 事件、匹配器、超时与静默退出行为保持稳定；描述写清各事件注入什么、何时不注入。注入到模型的提醒与提示词必须直接、可执行，不写空话、不夸大，并与脚本实际行为一致。
- 同一提醒在 Qoder 与 DSH 两份实现中保持同步，由测试校验；提示词改动不得顺带改变状态、去重或事件逻辑。
- 插件在代码中内嵌的提示词（hook 提醒、注入文本）与 Markdown 提示词遵守同一高信号与不可信输入规则；用户可见说明只写当前事实与限制。

## 全仓 Markdown

- 正文开头直接说明主题与适用范围，不写 `**定位**：`、读者/失败后果/成功判据或 `## 验收` 模板。
- 按主题命名的小节组织内容；原验收中的校验要求并入相关小节。
- `CHANGELOG.md`、`plugin/` 内的第三方声明与展示文档、`.github/PULL_REQUEST_TEMPLATE.md` 保持各自外部格式。

## 格式校验

- 单个 Markdown：`python3 scripts/mdcheck/check.py --strict <文件>`。
- 修改 skill 或 rules 后运行 `scripts/assemble.sh --check`，确认 17 个 skill 与 0 个软链。
- 组件契约由 `python3 -B -m unittest discover -s tests/skill -p 'test_*.py'` 校验；hooks、DSH 提供者与元数据由 `npm run --silent coverage:js` 校验。
