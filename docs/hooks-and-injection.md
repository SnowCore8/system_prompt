# hook 与注入

本文件说明 Qoder 与 DSH 两端的 hook 事件、注入时序、去重与失败语义。

本文描述 `plugin/shared/scripts/` 的实现与 Qoder 包 `scripts/` 中的同一批脚本，适用于核对 `plugin/plugins/qoder/hooks/hooks.json`、DSH 提供者与文档中的注入行为；实际行为以 `plugin/shared/scripts/` 与宿主配置为准。

## 事件与注入

| 端 | 事件或机制 | 注入内容 |
|---|---|---|
| Qoder | 插件 `rules/`（IDE） | 全局智能体行为约束作为 Rules 组件注入系统提示词；清单声明 `"rules": "./rules/"`，包内规则文件带 `trigger: always_on` 与 `alwaysApply: true` 表头 |
| Qoder | `SessionStart`（仅 CLI） | 全局智能体行为约束全文，由 `inject-constraints.js` 读取包内 `rules/global-agent-behavior-constraints.md` 并去掉 front matter 后注入；仅在宿主带 `QODER_CLI` 或 `QODERCN_CLI` 标记时注入，Qoder IDE 由 rules 组件加载，不重复注入 |
| Qoder | `UserPromptSubmit` | `inject-constraints.js` 的提醒与 `inject-clock.js` 的三行时间读数，分两条注入 |
| Qoder | `PreToolUse` | 同一提醒与同一三行时间读数，分两条注入 |
| Qoder | `SubagentStart` | 同一提醒，注入子代理会话；不注入时间 |
| Qoder | `SessionEnd` | `inject-clock.js` 清理本 session 的时间状态 |
| DSH | `systemPrompt.section()` | 全局智能体行为约束 section；与用户级 `AGENTS.md` 规范化后内容相同时按 sha256 去重 |
| DSH | `agent/inbox/inserted`（`source.kind = user`） | 包在 `<system-reminder>` 中的固定提醒（`source.form = instructions`）；每条用户消息注入一次，作为下一步的用户上下文 |

- 只有解析规则表头的入口前置平台 front matter，来源为 `scripts/rules-front-matter/qoder.yml`：Qoder 的 `.qoder/rules` 与包内 `rules/` 带 `trigger: always_on`、`alwaysApply: true`，`inject-constraints.js` 读取包内规则时去掉表头；DSH 包内 `rules/` 为无头正文，由 section 直接注入。
- DSH 的用户消息提醒按宿主注入上下文的结构包在 `<system-reminder>` 中并声明 `source.form = instructions`；section 注入保持无头原文，不额外加外框。
- Qoder 的全文注入两路互斥：IDE 走插件 Rules 组件；CLI 不加载插件 rules 组件，由 `SessionStart` hook 在宿主带 `QODER_CLI` 或 `QODERCN_CLI` 时注入。
- 提醒由 `UserPromptSubmit`、`PreToolUse`、`SubagentStart` 输出；时间由 `inject-clock.js` 单独输出，两者不共用文本。
- `Stop` 不支持 `additionalContext`，不作为提醒注入点。

## 路径与去重

- DSH 的用户级候选文件为 `DSH_HOME/AGENTS.md` 与 `DSH_AGENTS_HOME/AGENTS.md`，环境变量未设置时默认 `~/.dsh/AGENTS.md` 与 `~/.agents/AGENTS.md`。
- DSH 去重由 `plugin/plugins/dsh/src/constraints.js` 的 `canonicalText` 处理：去掉 UTF-8 BOM、把 CRLF/CR 统一为 LF、去除首尾空白后再计算 sha256；包内规则与候选文件摘要相同时跳过 section 注入。候选文件缺失或不可读时继续检查下一个。

## 故障语义

- 所有 hook 静默失败：payload 非法或事件不匹配时退出码为 0，不阻断宿主会话。
- hook 超时为 10 秒；不写日志、不访问网络、不启动子进程。
- 核对事件表与 `plugin/plugins/qoder/hooks/hooks.json`、`plugin/plugins/dsh/src/index.js` 及 `plugin/shared/scripts/` 一致，提醒与三行时间文本匹配 hooks 测试断言。
- 验证 SessionStart 仅在 CLI 标记存在时注入全文、Qoder IDE 不重复注入、压缩后恢复触发 SessionStart 重新注入全文。
- 验证畸形 payload 退出码为 0、hook 超时 10 秒、DSH 去重忽略 BOM/CRLF/首尾空白、时间节流默认 600000 毫秒且 `SE_TIME_REFRESH_MS=0` 时每步注入。

## 时间注入

`inject-clock.js` 按 DSH `time-context` 的读数与调度实现，输出三行文本：

- 第一行 `Time sampled while preparing turn <turn>, step <step>: <时间戳>`；时间戳精确到秒，带数字偏移与 IANA 时区。
- 第二行 `Browser time zone for this request: <zone>.` 后接 `Interpret otherwise-unqualified dates and times in this zone.`；Qoder 不提供浏览器时区，按本机时区解析为 `resolved`。
- 第三行 `Elapsed since the preceding model-visible message: <耗时>` 或 `... step context: <耗时>`；step 1 以本轮用户消息（刚提交，即当前时刻）为基线，后续 step 以本轮上一次读数为基线，无基线时报告 `unavailable`。
- 时区依次取有效的 `TZ`、Intl 系统时区、`/etc/timezone`，最后用 UTC 整点偏移兜底（见 `plugin/shared/scripts/lib/time.js`）。
- 读数只在 `UserPromptSubmit`（新一轮的 step 1）与 `PreToolUse`（下一步）出现；工具结果事件不触发注入。
- 同一会话两次读数默认至少相隔 600000 毫秒（10 分钟），`SE_TIME_REFRESH_MS` 可覆盖；设为 `0` 时每个合格步骤都注入。
- Qoder 用 `QODER_PLUGIN_DATA` 按 session 保存 turn、step 与两次读数时间；无状态宿主不做节流。
- 读数正文与 DSH 一致；`<system-reminder>` 外框由 DSH 宿主添加，Qoder 由 `additionalContext` 承载。
