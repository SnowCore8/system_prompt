# 全局智能体行为约束（Qoder 插件）

为 Qoder 会话提供一份常驻行为约束、17 个 skill、`constraints-check` 审查命令与 hooks 提醒。插件不连接外部服务，不保存凭据，不包含 MCP 服务器或可执行的服务端组件。

## 前置条件

- 使用支持插件组件与 hooks 的 Qoder IDE 或 Qoder CLI。
- hooks 通过 `node` 运行包内脚本，宿主环境需提供可执行的 `node`。
- 无需外部账号、API key、网络访问或额外运行时依赖。

## 安装与卸载

- 安装：`qoderclicn plugins install <zip URL> --scope user`；国际版使用 `qodercli plugins install <zip URL> --scope user`，也可传入本地目录路径。
- 卸载：`qoderclicn plugins uninstall global-agent-behavior-constraints --scope user`；国际版将命令中的 `qoderclicn` 换成 `qodercli`。

## 首次启用

1. 安装并启用插件，确认组件列表中包含 `rules/`、17 个 skill、`constraints-check` 命令与 hooks。
2. 在 Qoder IDE 新会话中确认规则已加载；在 Qoder CLI 新会话中确认 `SessionStart` 已注入约束全文。
3. 运行一次 `/constraints-check` 或提一个普通编码请求，确认 skill 可按 `description` 触发且命令只审查不执行。

## 组件

- 规则：`rules/global-agent-behavior-constraints.md` 规定保密、授权、不可逆、诚实与意图红线，以及表达规则、编码总则与 skill 索引。Qoder IDE 通过插件 rules 组件加载；Qoder CLI 通过 `SessionStart` hook 注入同一正文，二者不重复注入。
- skills：`skills/` 提供 17 个 skill，按各自 `description` 自动或通过 `/skill-name` 加载；每个 skill 以 `SKILL.md` 为入口，详细规则与资源在 `references/`、`scripts/`、`assets/`。
- 命令：`constraints-check` 审查当前请求、方案或待执行命令，输出结论、命中规则、证据缺口与合规补救方式，不执行被审查对象。
- hooks：`SessionStart` 注入约束全文；`UserPromptSubmit`、`PreToolUse` 与 `SubagentStart` 注入完成纪律提醒；`UserPromptSubmit` 与 `PreToolUse` 另注入时间读数；`SessionEnd` 清理时间状态。提醒与时间注入相互独立。

## 配置与限制

- 时间读数默认同一会话至少间隔 10 分钟，可用 `SE_TIME_REFRESH_MS` 调整，设为 `0` 时每个合格步骤都注入。
- 包内 rules 文件读取失败或无 `QODER_PLUGIN_ROOT` 时，hook 退回固定提醒；任何 hook 异常静默退出，不阻断会话。
- hook 注入的是会话上下文，优先级低于系统提示词；需要系统提示词级规则时，使用项目或用户级 `.qoder/rules/` 加载同一规则。
- 插件没有设置页；启用或停用插件会同时启用或停用其 rules、skills、命令与 hooks。停用后新会话不再注入，已有会话中的上下文不会自动撤回。
- 卸载插件不会影响 Qoder 本身或外部系统；本插件不签发 OAuth 授权，也不存在需要远端吊销的凭据。

## 安装后确认

确认 Qoder IDE 加载 Rules 组件、Qoder CLI 由 `SessionStart` hook 注入约束全文；若重复注入或未注入，检查宿主标记、rules 组件配置与 `QODER_PLUGIN_ROOT`。若 skill 未触发，先核对 `description` 中的任务关键词与排除边界。
