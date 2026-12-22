# hook 与注入

**定位**：两端 hook 事件、注入时序与压缩后行为的规范说明；防止注入重复、漏注入、越权读取或把故障暴露给宿主会话。

本文件必须适用于 Qoder 与 DSH 两端 hook 与注入路径的核对；真源必须为 `shared/scripts/`，Qoder 的包清单必须引用同一批脚本。本文件不得替代插件清单或宿主行为；实际行为冲突时必须按 `shared/scripts/` 与宿主配置修正文档。

## 事件与注入

| 端 | 事件或机制 | 注入内容 |
|---|---|---|
| Qoder | 插件 `rules/`（IDE） | 全局智能体行为约束作为 Rules 组件注入系统提示词，声明 `"rules": "./rules/"`，front matter 为 `trigger: always_on` |
| Qoder | `SessionStart`（仅 CLI） | 全局智能体行为约束全文，由 `inject-constraints.js` 读取包内 `rules/global-agent-behavior-constraints.md`（去掉 front matter）注入；宿主带 `QODER_CLI`/`QODERCN_CLI` 标记才注入，IDE 由 rules 组件加载不重复 |
| Qoder | `UserPromptSubmit` | 提醒（`inject-constraints.js`）；时间读数（`inject-clock.js`），分两条注入 |
| Qoder | `PreToolUse` | 同一提醒；同一时间读数，分两条注入 |
| Qoder | `SubagentStart` | 同一提醒，注入子代理会话；不注入时间 |
| Qoder | `SessionEnd` | 清理本 session 的时间状态 |
| DSH | `systemPrompt.section()` | 全局智能体行为约束 section；与用户级 AGENTS.md 同内容时按 sha256 去重 |
| DSH | `agent/inbox/inserted`（`source.kind = user`） | 包在 `<system-reminder>` 中的 `Finish every in-scope step before replying; stop only at enumerated critical decision points after completing all work that does not depend on the decision, with questions batched once. Never violate **global agent behavior constraints**; red-line violations that are not recognized and corrected fail the task.`（`source.form = instructions`）；每条用户消息注入一次，作为下一步的用户角色上下文 |

- 只有宿主解析规则表头的入口可以前置平台 front matter（`scripts/rules-front-matter/`）：
    - Qoder `.qoder/rules` 与包内 `rules/` 必须为 `trigger: always_on` 与 `alwaysApply: true`；包内 `rules/` 由 `inject-constraints.js` 读取时必须去掉表头。
    - DSH 包内 `rules/` 必须为无头正文，由 section 直接注入。
- DSH 的用户消息提醒必须按宿主注入上下文的标准结构包在 `<system-reminder>` 中，并必须声明 `source.form = instructions`；section 注入必须保持无头原文，不额外加外框。
- Qoder 全局智能体行为约束全文必须遵守：IDE 由插件 Rules 组件注入系统提示词；CLI 由 `SessionStart` hook 注入会话上下文（CLI 不加载插件 rules 组件；hook 仅在 `QODER_CLI`/`QODERCN_CLI` 标记存在时注入）。两路必须互斥。
- 提醒必须由 `UserPromptSubmit`、`PreToolUse`、`SubagentStart` 输出；时间必须由 `inject-clock.js` 另行输出，两者不得共用同一段文本。
- `Stop` 不支持 `additionalContext`，不得作为提醒注入点。

## 路径与去重

- DSH 的用户级候选必须为 `DSH_HOME/AGENTS.md` 与 `DSH_AGENTS_HOME/AGENTS.md`，未设置时必须默认 `~/.dsh/AGENTS.md` 与 `~/.agents/AGENTS.md`。
- 用户级 `AGENTS.md` 与注入内容字节相同（按 sha256）时必须去重跳过 section，不得重复注入。

## 故障语义

- 所有 hook 必须静默失败：payload 非法或事件不匹配时必须退出码 0，不得阻断宿主会话。
- hook 超时必须为 10 秒；不得写日志、访问网络或启动子进程。

## 时间注入

`inject-clock.js` 必须按 DSH `time-context` 的读数与调度实现，三行文本必须与 DSH 一致：

- 第一行必须为 `Time sampled while preparing turn <turn>, step <step>: <时间戳>`；时间戳必须精确到秒，带数字偏移与 IANA 时区。
- 第二行必须为 `Browser time zone for this request: <zone>.` 后接 `Interpret otherwise-unqualified dates and times in this zone.`；Qoder 不提供浏览器时区时必须按本机时区解析为 `resolved`。
- 第三行必须为 `Elapsed since the preceding model-visible message: <耗时>` 或 `... step context: <耗时>`；step 1 必须以本轮用户消息（刚提交，即当前时刻）为基线，后续 step 必须以本轮上一次读数为基线，无基线时必须报告 `unavailable`。
- 读数必须只在 `UserPromptSubmit`（新一轮的 step 1）与 `PreToolUse`（下一步）出现；工具结果事件不得在注入点内。
- 同一会话两次读数默认必须至少相隔 600000 毫秒（10 分钟），`SE_TIME_REFRESH_MS` 可以覆盖；设为 `0` 时每个合格步骤都必须注入。
- Qoder 必须用 `QODER_PLUGIN_DATA` 按 session 保存 turn、step 与两次读数时间；无状态宿主不得做节流。
- 读数正文必须与 DSH 一致；`<system-reminder>` 外框必须由 DSH 宿主添加，Qoder 必须由 `additionalContext` 承载。

## 验收

- 交付前必须核对事件表与 `plugins/qoder/hooks/hooks.json`、DSH 提供者源码一致，且提醒与时间文本逐字匹配测试预期。
- 必须验证 SessionStart 仅在 CLI 标记存在时注入、IDE 不重复注入，且压缩后恢复时重新注入全文。
- 必须验证畸形 payload 退出码为 0、hook 超时 10 秒、时间节流为 600000 毫秒且 `SE_TIME_REFRESH_MS=0` 时每步注入。
