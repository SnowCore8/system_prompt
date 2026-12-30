# 钩子与注入

实际行为以 `plugin/` 中的实现与宿主配置为准。

## 事件与注入

| 端 | 事件或机制 | 注入内容 |
|---|---|---|
| Qoder | 插件 `rules/`（IDE） | 数字员工规则作为 Rules 组件注入系统提示词；清单声明 `"rules": "./rules/"`，包内规则文件带 `trigger: always_on` 与 `alwaysApply: true` 头部 |
| Qoder | `SessionStart`（仅 CLI） | 完整数字员工规则文本：`inject-persona.js` 读取包内 `rules/digital-human.md` 并去掉 front matter 后注入；仅在宿主带 `QODER_CLI` 或 `QODERCN_CLI` 标记时注入；Qoder IDE 通过 rules 组件加载，不重复注入 |
| Qoder | `UserPromptSubmit` | `inject-persona.js` 的数字员工工作提醒与 `inject-clock.js` 的三行时间读数，作为两条独立条目注入 |
| Qoder | `PreToolUse` | 同一条数字员工工作提醒与同一条三行时间读数，作为两条独立条目注入 |
| Qoder | `SubagentStart` | 同一条数字员工工作提醒，注入子代理会话；不注入时间 |
| Qoder | `SessionEnd` | `inject-clock.js` 清理本会话的时间状态 |
| DSH | `systemPrompt.section()` | 数字员工规则段落；与用户级 `AGENTS.md` 规范化内容完全相同时按 sha256 去重跳过 |
| DSH | `agent/inbox/inserted`（`source.kind = user`） | 包裹在 `<system-reminder>` 中的固定提醒（`source.form = instructions`）；每条用户消息注入一次，作为下一步的用户上下文 |

- 只有解析规则头部的入口会前置平台 front matter，来源为 `scripts/rules-front-matter/qoder.yml`：Qoder 的 `.qoder/rules` 与包内 `rules/` 带 `trigger: always_on` 与 `alwaysApply: true`；`inject-persona.js` 读取包内规则时去掉头部；DSH 包内 `rules/` 为无头部正文，由 section 直接注入。
- DSH 用户消息提醒按宿主注入上下文结构包裹在 `<system-reminder>` 中，并声明 `source.form = instructions`；section 注入保留无头部原文，不加额外外层包裹。
- Qoder 的两条完整文本注入路径互斥：IDE 使用插件 Rules 组件；CLI 不加载插件 rules 组件，由 `SessionStart` 钩子在宿主带 `QODER_CLI` 或 `QODERCN_CLI` 时注入。
- 提醒由 `UserPromptSubmit`、`PreToolUse` 与 `SubagentStart` 输出；时间由 `inject-clock.js` 单独输出，两者不共用文本。
- `Stop` 不支持 `additionalContext`，因此不作为提醒注入点。

## 路径与去重

- DSH 用户级候选文件为 `DSH_HOME/AGENTS.md` 与 `DSH_AGENTS_HOME/AGENTS.md`；环境变量未设置时默认 `~/.dsh/AGENTS.md` 与 `~/.agents/AGENTS.md`。
- DSH 去重由 `plugin/` 内 DSH 提供者的 `canonicalText` 处理：去掉 UTF-8 BOM、统一 CRLF/CR 为 LF、去掉首尾空白，再计算 sha256；包内规则与候选文件摘要一致时跳过 section 注入。候选文件缺失或不可读时继续检查下一个。

## 失败语义

- 所有钩子失败静默：payload 无效或事件不匹配时退出码为 0，不阻塞宿主会话。
- 钩子超时为 10 秒；不写日志、不访问网络、不启动子进程。
- 检查事件表与 Qoder 钩子列表、DSH 条目及 `plugin/` 内钩子实现一致，并确保提醒与三行时间文本与钩子测试断言一致。
- 验证 `SessionStart` 仅在 CLI 标记存在时注入完整文本、Qoder IDE 不重复注入、压缩恢复触发 `SessionStart` 重新注入完整文本。
- 验证畸形 payload 退出码为 0、钩子超时 10 秒、DSH 去重忽略 BOM/CRLF/首尾空白、时间节流默认 600000 毫秒，且 `SE_TIME_REFRESH_MS=0` 时每个步骤都注入。

## 时间注入

`inject-clock.js` 沿用 DSH `time-context` 的读数与调度实现，输出三行文本：

- 第 1 行 `Time sampled while preparing turn <turn>, step <step>: <timestamp>`；时间戳精确到秒，带数字偏移与 IANA 时区。
- 第 2 行 `Browser time zone for this request: <zone>.` 后接 `Interpret otherwise-unqualified dates and times in this zone.`；`time.js` 还为测试与复用实现 `mixed` 与 `missing` 分支（`missing` 输出 `unavailable` 文本）；当前 Qoder 钩子始终传入 `resolved`，DSH 不注入时间。
- 第 3 行 `Elapsed since the preceding model-visible message: <elapsed>` 或 `... step context: <elapsed>`；第 1 步以本轮用户消息（刚提交的当前时刻）为基线，后续步骤以本轮上一次读数为基线；没有基线时报告 `unavailable`。
- 时区依次取有效 `TZ`、Intl 系统时区与 `/etc/timezone`，最后回退到 UTC 整小时偏移（见 `plugin/` 内实现）。
- 读数只出现在 `UserPromptSubmit`（新一轮第 1 步）与 `PreToolUse`（下一步）；工具结果事件不触发注入。
- 同一会话内两次读数默认至少间隔 600000 毫秒（10 分钟）；`SE_TIME_REFRESH_MS` 可覆盖；设为 `0` 时每个符合条件的步骤都注入。
- Qoder 使用 `QODER_PLUGIN_DATA` 按会话保存轮次、步骤与两次读数时间；无状态宿主不做节流。
- 读数正文与 DSH 的三行格式一致；`<system-reminder>` 外层由 DSH 宿主添加，Qoder 通过 `additionalContext` 携带。
