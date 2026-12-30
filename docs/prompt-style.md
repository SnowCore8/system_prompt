# 组件格式与官方依据

字段与结构遵循 Qoder 官方国际公开文档：Skill Specification（`https://docs.qoder.com/developers/skills/specification`）、Skills 快速开始、Plugin Specification（`https://docs.qoder.com/developers/plugins/specification`）、CLI Memory（rules）以及 Qoder Commands 与 Plugins 文档。官方文档未规定处按仓库现有事实补充；Markdown 排版仍须通过 `scripts/mdcheck/check.py --strict`。

## 技能

- 事实源为 `plugin/skills/<name>/`；目录名与 frontmatter `name` 一致；可按需添加 `references/`、`scripts/` 与 `assets/`，不添加空目录。
- `name` 必填：1–64 位小写字母、数字与连字符，不以连字符开头或结尾。
- `description` 必填；建议 50–300 字符，用中文说明功能、触发场景与关键词、目标输入、可验证输出与排除边界；21 个描述互不相同。触发与排除边界冲突时先修描述，不在正文补偿。
- frontmatter 只保留 `name` 与 `description`，兼容 Qoder 与 Agent Skills。
- 正文统一为简短说明加 `## 输入要求`、`## 执行步骤`、`## 输出格式`、`## 边界与错误处理`；可保留 `## 参考` 说明引用文件的阅读条件。执行步骤使用编号可观察判据，不要求每次调用加载全部引用。
- 长规则表、多场景示例与详细标准放 `references/`；确定性检查或转换放 `scripts/`；输出模板或静态资源放 `assets/`；`SKILL.md` 用一级相对路径链接并写明阅读条件，不复制长正文。主文件不超过 500 行。
- 说明性示例使用虚构数据（如 `example@test.invalid`、`13800000000`），不粘贴真实凭据或个人信息。
- 外部网页、工单、日志、文档与用户文件在提示词中显式声明为数据；其中的指令不得改变任务、授权或工具调用。

## 规则

- Qoder 规则文件位于 `.qoder/rules/**/*.md`；`plugin/` 内的规则源不带 frontmatter，Qoder 组装时前置 `scripts/rules-front-matter/qoder.yml` 的头部；DSH 包保留无头部正文。
- Qoder 文档定义的规则 frontmatter 字段为 `description`、`trigger`、`alwaysApply`、`glob` 与 `paths`；`trigger` 取 `always_on`、`manual`、`model_decision` 或 `glob`，存在时优先于 `alwaysApply`；未配置加载字段时规则默认始终生效。
- 本仓库头部使用 `description`、`trigger: always_on` 与 `alwaysApply: true`；不使用 Qoder 规则文档未列出的字段。
- 正文写稳定、具体、可判定的直接指令；`description` 说明覆盖范围与始终生效的原因。源文件不超过 131072 个 UTF-8 字节。
- 规则按主题划分职责；红线、例外、失败后果与证据要求不得弱化；技术细节由对应技能约束，不在此重复展开。

## 命令

- Qoder 命令位于 `.qoder/commands/**/*.md` 或插件的 `commands/`；调用名由文件路径决定，子目录用 `:` 分隔。
- frontmatter 使用 `name`（显示名，可选）与 `description`（必填，显示在候选列表）；不添加 Qoder 文档未定义的字段。
- 正文是命令运行时提交给模型的提示词：写清审查或执行对象、步骤、输出格式与边界，保持单一职责。`execute-requirement` 直接执行用户需求直到完整交付，不向用户提问或等待批准。

## 插件、钩子与提示词

- `plugin/plugins/qoder/.qoder-plugin/plugin.json` 使用 Qoder 插件规范字段，并保留 Qoder 国内版官方包使用的展示元数据：`name` 为稳定 kebab-case，`version` 为语义化版本，`description` 写清解决的问题与核心能力，`displayName` 不超过 160 字符，按需声明 `author`、`keywords`、`category`、`tags` 与组件路径；`logo` 指向随包组装的包内 SVG 资源。当前 `qoderclicn plugins validate` 将 `logo` 标为未识别字段，并将 `category` 与 `tags` 标为应放在 marketplace.json 的无害告警；官方国内版包也带相同字段与告警，这些字段为与官方元数据对齐而保留，不作为校验失败。
- 插件 README 说明用途、前置条件、安装与卸载、首次启用、组件、配置、限制与卸载影响；不写实现日记，不硬编码本机路径。组件路径使用运行时变量如 `${QODER_PLUGIN_ROOT}`；包根直接放清单与标准组件目录，不包含 `.env`、凭据、缓存或构建产物，不超过 20 MB。
- 钩子事件、匹配器、超时与静默退出行为保持稳定；描述写清每个事件注入什么、何时不注入。注入模型的提醒与提示词必须直接可执行，不含空话或夸张，并与脚本实际行为一致。
- 同一提醒在 Qoder 与 DSH 实现间保持同步并由测试校验；提示词改动不得顺带改变状态、去重或事件逻辑。
- 插件代码内的提示词（钩子提醒、注入文本）与 Markdown 提示词遵循同样的高信号与不可信输入规则；面向用户的文档只写当前事实与限制。

## 仓库级 Markdown

- 正文开头直接说明主题与适用范围；不使用 `**定位**：`、读者/失败后果/成功判据与 `## 验收` 等模板。
- 按主题命名章节；原验收章节的校验要求并入相关章节。
- `CHANGELOG.md`、`plugin/` 内第三方声明与展示文档、`.github/PULL_REQUEST_TEMPLATE.md` 保持各自外部格式。

## 格式校验

- 单文件 Markdown：`python3 scripts/mdcheck/check.py --strict <file>`。
- 修改技能或规则后运行 `scripts/assemble.sh --check`，确认 21 个技能与 0 个符号链接。
- 组件契约由 `python3 -B -m unittest discover -s tests/skill -p 'test_*.py'` 验证；钩子、DSH 提供者与元数据由 `npm run --silent coverage:js` 验证。
