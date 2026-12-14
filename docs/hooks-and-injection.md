# hook 与注入

三端 hook 事件、注入时序与压缩后行为。真源为 `shared/scripts/`；Qoder 与 Qwen 的包清单引用同一批脚本。

## 事件与注入

| 端 | 事件或机制 | 注入内容 |
|---|---|---|
| Qoder | 插件 `rules/`（IDE） | 全局用户约束作为 Rules 组件注入系统提示词，声明 `"rules": "./rules/"`，front matter 为 `trigger: always_on` |
| Qoder | `SessionStart`（仅 CLI） | 全局用户约束全文，由 `inject-constraints.js` 读取包内 `rules/global-user-constraints.md`（去掉 front matter）注入；宿主带 `QODER_CLI`/`QODERCN_CLI` 标记才注入，IDE 由 rules 组件加载不重复 |
| Qoder | `UserPromptSubmit` | 提醒（`inject-constraints.js`）；时间读数（`inject-clock.js`），分两条注入 |
| Qoder | `PreToolUse` | 同一提醒；同一时间读数，分两条注入 |
| Qoder | `SubagentStart` | 同一提醒，注入子代理会话；不注入时间 |
| Qoder | `SessionEnd` | 清理本 session 的时间状态 |
| Qwen | `contextFileName` | 全局用户约束全文，包在 `--- Context from: <路径> ---` 标记中 |
| Qwen | `UserPromptSubmit` | 提醒（`inject-constraints.js`）；时间读数（`inject-clock.js`），分两条注入；上下文由宿主包进 `<qwen:user-prompt-submit-context>` 标签 |
| DSH | `systemPrompt.section()` | 全局用户约束 section；与用户级 AGENTS.md 同内容时按 sha256 去重 |
| DSH | `agent/inbox/inserted`（`source.kind = user`） | 包在 `<system-reminder>` 中的 `Proceed within the task scope and workspace without asking; stop only at critical decision points. Never violate **global user constraints**; red-line violations that are not recognized and corrected fail the task.`（`source.form = instructions`）；每条用户消息注入一次，作为下 一步的用户角色上下文 |

- 只有宿主解析规则表头的入口前置平台 front matter（`scripts/rules-front-matter/`）：
    - Qoder `.qoder/rules` 与包内 `rules/` 为 `trigger: always_on` 与 `alwaysApply: true`；包内 `rules/` 由 `inject-constraints.js` 读取时去掉表头。
    - Qwen `.qwen/rules` 为 `description`；包内 `constraints/` 为无头正文，由 `contextFileName` 直接注入。
    - DSH 包内 `rules/` 为无头正文，由 section 直接注入。
- DSH 的用户消息提醒按宿主注入上下文的标准结构包在 `<system-reminder>` 中，并声明 `source.form = instructions`；section 注入保持无头原文，不额外加外框。
- Qoder 全局用户约束全文：IDE 由插件 Rules 组件注入系统提示词；CLI 由 `SessionStart` hook 注入会话上下文（CLI 不加载插件 rules 组件；hook 仅在 `QODER_CLI`/`QODERCN_CLI` 标记存在时注入）。两路互斥。
- 提醒由 `UserPromptSubmit`、`PreToolUse`、`SubagentStart` 输出；时间由 `inject-clock.js` 另行输出，两者不共用同一段文本。
- `Stop` 不支持 `additionalContext`，不能作为提醒注入点。

## 路径与去重

- Qwen 的约束全文由 `contextFileName` 每请求提供，提醒由 `UserPromptSubmit` 的 `inject-constraints.js` 输出；两者不共用同一段文本。
- Qwen 不提供插件数据目录，时间 hook 不落盘、不做节流，turn 恒为 1、耗时为 `unavailable`。
- DSH 的用户级候选为 `DSH_HOME/AGENTS.md` 与 `DSH_AGENTS_HOME/AGENTS.md`，未设置时默认 `~/.dsh/AGENTS.md` 与 `~/.agents/AGENTS.md`。

## 故障语义

- 所有 hook 静默失败：payload 非法或事件不匹配时退出码 0，不阻断宿主会话。
- hook 超时 10 秒；不写日志、不访问网络、不启动子进程。

## 时间注入

`inject-clock.js` 按 DSH `time-context` 的读数与调度实现，三行文本与 DSH 一致：

- 第一行 `Time sampled while preparing turn <turn>, step <step>: <时间戳>`；时间戳精确到秒，带数字偏移与 IANA 时区。
- 第二行 `Browser time zone for this request: <zone>.` 后接 `Interpret otherwise-unqualified dates and times in this zone.`；Qoder 与 Qwen 不提供浏览器时区，按本机时区解析为 `resolved`。
- 第三行 `Elapsed since the preceding model-visible message: <耗时>` 或 `... step context: <耗时>`；step 1 以本轮用户消息（刚提交，即当前时刻）为基线，后续 step 以本轮上一次读数为基线，无基线时报告 `unavailable`。

- 读数只在 `UserPromptSubmit`（新一轮的 step 1）与 `PreToolUse`（下一步）出现；工具结果事件不在注入点内。
- 同一会话两次读数默认至少相隔 600000 毫秒，`SE_TIME_REFRESH_MS` 可覆盖；设为 `0` 时每个合格步骤都注入。
- Qoder 用 `QODER_PLUGIN_DATA` 按 session 保存 turn、step 与两次读数时间；无状态宿主不做节流。
- 读数正文与 DSH 一致；`<system-reminder>` 外框由 DSH 宿主添加，Qoder 与 Qwen 由 `additionalContext` 承载。
