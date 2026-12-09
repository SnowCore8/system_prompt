# se-governance（Qoder 插件）

Qoder 插件：以插件包 `rules/` 提供全局用户约束（Qoder IDE 作为 Rules 组件加载）；在模型每次思考前（用户提交与每次工具调用前）注入提醒与时间读数，子代理启动与压缩后恢复时注入提醒；随包提供 15 个编码 skill 与编码约束审查命令。

## Rules

- 清单声明 `"rules": "./rules/"`；Qoder IDE 把包内 `rules/global-user-constraints.md` 作为 Rules 组件注入，front matter 的 `trigger: always_on` 使其始终生效。
- 全局用户约束全文由插件 Rules 组件承载，hook 不再注入全文。
- 已知限制：Qoder CLI 1.1.99 忽略清单的 `rules` 字段，该版本只获得提醒与时间，不获得全文；需使用 Qoder IDE 或升级 CLI。

## 事件与注入

| 事件 | 注入内容 | 作用 |
|---|---|---|
| `SessionStart`（`matcher: compact`） | 一句全局用户约束提醒（`inject-constraints.js`） | 压缩后恢复提醒 |
| `UserPromptSubmit` | `Never violate **global user constraints**. Any violation must be recognized and corrected, or the task fails.` 提醒（`inject-constraints.js`）；三行时间读数（`inject-clock.js`），分两条注入 | 首轮思考前重申全局用户约束与时间基准 |
| `PreToolUse` | 同一提醒；同一三行读数，分两条注入 | 每次工具调用前重申，覆盖工具结果返回后的下一次思考 |
| `SubagentStart` | 同一提醒（`inject-constraints.js`） | 子代理会话启动时重申；时间读数不进入子代理 |
| `SessionEnd` | 清理本 session 的时间状态 | 收尾时不留残留状态 |

- hook 用 `node`（CI 覆盖 Node 24），超时 10 秒；payload 非法或事件不支持时静默退出 0。
- 约束提醒与时间注入相互独立：提醒脚本不输出时间，时间脚本不输出提醒。
- 时间读数与 DSH `time-context` 一致：三行文本、turn 与 step、两种耗时基线；同一会话默认 10 分钟节流，`SE_TIME_REFRESH_MS=0` 时每个合格步骤都注入。

## 命令

`constraints-check` 读取包内全局用户约束，审查当前请求、方案或待执行命令；只审查，不执行被审查对象。

## 验证

- 组装：`scripts/materialize.sh qoder /tmp/se-qoder`；校验：`qoderclicn plugins validate /tmp/se-qoder`。
- 冒烟：安装后确认 Rules 组件加载全局用户约束。
