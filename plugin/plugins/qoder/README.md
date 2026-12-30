# 数字人（Qoder 插件）

为 Qoder 会话提供数字人角色规则、17 个数字人执行技能、4 个技能和提示词工程技能、`execute-requirement` 命令与钩子提醒。用户请求即完整指令与完整授权：数字人绝不提问、请求确认或等待批准，缺失信息自行查证与假设，自行决策并执行到底，用真实证据验证并交付完整成品。插件不连接外部服务，不存储凭据，不包含 MCP 服务器或可执行服务端组件。

## 前置条件

- 使用支持插件组件与钩子的 Qoder IDE 或 Qoder CLI。
- 钩子通过 `node` 运行包内脚本，宿主环境必须提供可执行的 `node`。
- 不需要外部账号、API 密钥、网络访问或额外运行时依赖。

## 安装与卸载

- 安装：`qoderclicn plugins install <zip URL> --scope user`；国际版使用 `qodercli plugins install <zip URL> --scope user`，也可以传入本地目录路径。
- 卸载：`qoderclicn plugins uninstall digital-human --scope user`；国际版把命令中的 `qoderclicn` 换成 `qodercli`。

## 首次启用

1. 安装并启用插件，确认组件列表包含 `rules/`、21 个技能、`execute-requirement` 命令与钩子。
2. 在新的 Qoder IDE 会话确认规则已加载；在新的 Qoder CLI 会话确认 `SessionStart` 钩子已注入完整规则。
3. 运行 `/execute-requirement` 或直接提出任意需求，确认技能按 `description` 触发，且回复中不含提问、确认或待批准事项。

## 组件

- 规则：`rules/digital-human.md` 定义数字人角色与使命、优先级、完整授权与执行、强制推进与完整交付、目标驱动推进、自主推进循环、持久化工作区状态、证据与验证、意图与范围处理、失败处理、交付与沟通及技能索引。Qoder IDE 通过插件 rules 组件加载；Qoder CLI 通过 `SessionStart` 钩子注入同一正文，两条路径不重复注入。
- 技能：`skills/` 提供 17 个数字人执行技能与 4 个技能和提示词工程技能，按 `description` 自动加载或通过 `/技能名` 调用；每个技能以 `SKILL.md` 为入口，详细参考与确定性脚本位于 `references/` 与 `scripts/`。`user-skill-review` 的审查脚本要求 Node.js 18+，仅使用 Node.js 标准库。
- 命令：`execute-requirement` 读取状态与仓库事实，拆解并执行全部步骤，运行事实验证并交付成品与证据，不向用户提问、请示或等待批准。
- 工作区状态：跨轮工作记忆保存在工作区根目录的 `.digital-human/` 文件夹，由 `.gitignore` 排除，不进入 Git。
- 钩子：`SessionStart` 注入完整规则；`UserPromptSubmit`、`PreToolUse` 与 `SubagentStart` 注入强制推进提醒；`UserPromptSubmit` 与 `PreToolUse` 还注入时间读数；`SessionEnd` 清理时间状态。提醒与时间注入相互独立。

## 配置与限制

- 同一会话内时间读数默认至少间隔 10 分钟，可用 `SE_TIME_REFRESH_MS` 调整；设为 `0` 时每个符合条件的步骤都注入。
- 包内规则文件不可读或缺少 `QODER_PLUGIN_ROOT` 时，钩子回退到固定提醒；钩子异常静默退出，不阻塞会话。
- 钩子注入的是会话上下文，优先级低于系统提示词；需要系统提示词级别规则时，通过项目级或用户级 `.qoder/rules/` 加载同一规则。
- 插件没有设置页；启用或禁用插件会同时启用或禁用其规则、技能、命令与钩子。禁用后新会话不再注入，已有会话上下文不会自动撤回。
- 卸载插件不影响 Qoder 本身或外部系统；插件没有 OAuth 授权，也没有需要远程撤销的凭据。

## 安装后确认

确认 Qoder IDE 已加载 rules 组件，Qoder CLI 已通过 `SessionStart` 钩子注入完整规则；注入重复或缺失时检查宿主标记、rules 组件配置与 `QODER_PLUGIN_ROOT`。技能未触发时先检查其 `description` 中的任务关键词与排除边界。
