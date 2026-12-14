# se-governance（Qwen Code 扩展）

Qwen Code 扩展：`contextFileName` 随每个请求发送全局用户约束全文，`UserPromptSubmit` 注入提醒与当前时间；随包提供 15 个编码 skill 与编码约束命令。

## 事件与注入

| 事件或机制 | 注入内容 | 作用 |
|---|---|---|
| `contextFileName` | 全局用户约束全文，包在 `--- Context from: <路径> ---` 标记中 | 每个请求都可用的规则依据 |
| `UserPromptSubmit` | `Proceed within the task scope and workspace without asking; stop only at critical decision points. Never violate **global user constraints**; red-line violations that are not recognized and corrected fail the task.` 提醒（`inject-constraints.js`）；三行时间读数（`inject-clock.js`），分两条注入；包进 `<qwen:user-prompt-submit-context>` 标签 | 每轮请求的约束与时间基准 |
| skills 注册 | `name` 与 `description` 索引 | 按请求加载对应编码规范 |

- 项目 `.qwen/rules` 与扩展 `contextFileName` 同时启用时宿主不去重，会重复；二选一。
- Qwen 不提供插件数据目录，时间 hook 不落盘、不做节流：turn 与 step 恒为 1，耗时报告 `unavailable`。
- hook 用 `node`，超时 10 秒；payload 非法或事件不在范围内时静默退出 0。

## 命令

`constraints-check` 读取包内全局用户约束，审查当前请求、方案或待执行命令；只审查，不执行被审查对象。

## 安装后确认

安装后开新会话，确认全局用户约束全文与时间读数已注入。
