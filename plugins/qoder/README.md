# 全局智能体行为约束（Qoder 插件）

Qoder 插件：随包提供 `rules/`、hooks、`constraints-check` 命令与 14 个编码 skill。Qoder IDE 通过插件 rules 组件加载全局智能体行为约束全文；Qoder CLI 通过 `SessionStart` hook 注入同一文件。用户提交、工具调用前与子代理启动时注入提醒，用户提交与工具调用前另注入时间读数。

## Rules

- 插件清单声明 `"rules": "./rules/"`；Qoder IDE 把包内 `rules/global-agent-behavior-constraints.md` 作为 Rules 组件注入系统提示词，包内文件的 front matter 为 `trigger: always_on` 与 `alwaysApply: true`。
- Qoder CLI 不加载插件 rules 组件，全文由 `SessionStart` hook 的 `inject-constraints.js` 读取同一文件并去掉 front matter 后注入会话上下文。仅宿主带 `QODER_CLI` 或 `QODERCN_CLI` 标记（CLI 环境）时注入；Qoder IDE 不重复注入。
- hook 注入的是会话上下文，优先级低于系统提示词。需要系统提示词级注入时，把组装产物中的 `.qoder/rules/global-agent-behavior-constraints.md`（已由 `scripts/rules-front-matter/qoder.yml` 生成表头）放入项目 `.qoder/rules/` 或 `~/.qoder/rules/`。
- 包内 rules 文件读取失败时退回固定提醒，不阻断会话。

## 事件与注入

| 事件 | 注入内容 | 作用 |
|---|---|---|
| `SessionStart` | 全局智能体行为约束全文（`inject-constraints.js` 读取包内 rules，去掉 front matter） | 会话启动与压缩后恢复时注入全文，仅 CLI 环境；Qoder IDE 由 rules 组件加载并跳过 |
| `UserPromptSubmit` | `Finish every in-scope step you can before replying; stop only at enumerated critical decision points or when context, tool time limits, or platform limits prevent completion, after completing all work that does not depend on the decision, with questions batched once. Never violate **global agent behavior constraints**; red-line violations that are not recognized and corrected fail the task.` 提醒（`inject-constraints.js`）；三行时间读数（`inject-clock.js`），分两条注入 | 首轮思考前重申全局智能体行为约束与时间基准 |
| `PreToolUse` | 同一提醒；同一三行读数，分两条注入 | 每次工具调用前重申 |
| `SubagentStart` | 同一提醒（`inject-constraints.js`） | 子代理会话启动时重申；不注入时间 |
| `SessionEnd` | 清理本 session 的时间状态 | 收尾不留残留状态 |

- hook 使用 `node`，超时 10 秒；payload 非法或事件不支持时静默退出 0。
- 约束提醒与时间注入相互独立：提醒脚本不输出时间，时间脚本不输出提醒。
- 时间读数与 DSH `time-context` 一致：三行文本、turn 与 step、两种耗时基线；同一会话默认至少间隔 600000 毫秒（10 分钟），`SE_TIME_REFRESH_MS=0` 时每个合格步骤都注入。

## 命令

`constraints-check` 读取包内全局智能体行为约束，审查当前请求、方案或待执行命令；只审查，不执行被审查对象。

## 安装后确认

确认 Qoder IDE 加载 Rules 组件、Qoder CLI 由 `SessionStart` hook 注入全局智能体行为约束全文；若重复注入或未注入，检查宿主标记、rules 组件配置与 `QODER_PLUGIN_ROOT`。
