# hook 与注入

本文件说明三端 hook 事件、注入时序与压缩后行为。真源为 `shared/scripts/`；Qoder 与 Qwen 的包清单引用
同一批脚本。

## 事件与注入

| 端 | 事件或机制 | 注入内容 |
|---|---|---|
| Qoder | 插件 `rules/`（IDE） | 全局用户约束作为 Rules 组件注入，声明 `"rules": "./rules/"`，front matter 为 `trigger: always_on` |
| Qoder | `SessionStart`（`matcher: compact`） | 一句全局用户约束提醒与两行时间 |
| Qoder | `UserPromptSubmit` | `Never violate global user constraints` 提醒加三行时间 |
| Qoder | `PreToolUse` / `PostToolUse` / `PostToolUseFailure` | 一行时间 |
| Qoder | `SessionEnd` | 清理本 session 的时间状态 |
| Qwen | `contextFileName` | 全局用户约束全文，包在 `--- Context from: <路径> ---` 标记中 |
| Qwen | `SessionStart` / `UserPromptSubmit` | 当前时间；`UserPromptSubmit` 的上下文由宿主包进 `<qwen:user-prompt-submit-context>` 标签 |
| DSH | `systemPrompt.section()` | 全局用户约束 section；与用户级 AGENTS.md 同内容时按 sha256 去重 |
| DSH | `agent/inbox/inserted`（`source.kind = user`） | `Never violate global user constraints`；每条用户消息注入一次，作为下一步的用户角色上下文 |

- 只有宿主解析规则表头的入口前置平台 front matter（`scripts/rules-front-matter/`）：Qoder `rules/` 为
  `trigger: always_on` 与 `alwaysApply: true`，Qwen `.qwen/rules` 为 `description`。
  Qwen 包内 `constraints/` 与 DSH 包内 `rules/` 为无头正文；Qwen `contextFileName` 与 DSH section 直接
  注入该正文。
- Qoder 全局用户约束全文只由插件 Rules 组件承载，hook 不再注入全文；`UserPromptSubmit` 只发提醒。
  Qoder CLI 1.1.99 的 `plugins validate` 仍把 `rules` 报为未知清单字段并忽略，该版本没有全局用户约束全文，
  需升级或使用 IDE。

## 路径与去重

- Qwen 不提供插件数据目录，时间 hook 不落盘，turn 恒为 1。
- DSH 的用户级候选为 `DSH_HOME/AGENTS.md` 与 `DSH_AGENTS_HOME/AGENTS.md`，未设置时默认 `~/.dsh/AGENTS.md`
  与 `~/.agents/AGENTS.md`。

## 故障语义

- 所有 hook 静默失败：payload 非法或事件不匹配时退出码 0，不阻断宿主会话。
- hook 超时 10 秒；不写日志、不访问网络、不启动子进程。
- 全局用户约束正文保持 128 KiB 硬上限；DSH section 超限时只输出读取提示。

## 时间注入

时间块由 `shared/scripts/lib/time.js` 生成：用户提示用三行块（当前时间、时区、距上次注入的间隔与 turn），
工具事件用一行时间。`inject-compact.js` 在压缩后的 `SessionStart(source=compact)` 输出提醒与两行时间。
