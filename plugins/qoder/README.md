# 全局智能体行为约束（Qoder 插件）

**定位**：Qoder 插件说明，规定插件提供的 rules、hooks、命令与 14 个编码 skill 的行为和安装确认；防止宿主注入路径混淆或重复注入。

本插件必须适用于 Qoder IDE 与 Qoder CLI；必须通过插件 `rules/`（Qoder IDE）与 `SessionStart` hook（Qoder CLI）按宿主提供全局智能体行为约束全文；必须在用户提交与每次工具调用前注入提醒与时间读数，子代理启动时注入提醒；必须随包提供 14 个编码 skill 与编码约束审查命令。

## Rules

- 插件清单必须声明 `"rules": "./rules/"`；Qoder IDE 必须把包内 `rules/global-agent-behavior-constraints.md` 作为 Rules 组件注入系统提示词，front matter 的 `trigger: always_on` 必须使其始终生效。
- Qoder CLI 必须不加载插件 rules 组件，全文必须改由 `SessionStart` hook 读取同一文件并注入会话上下文，`inject-constraints.js` 必须去掉 front matter 后输出正文；必须仅在宿主带 `QODER_CLI`/`QODERCN_CLI` 标记（即 CLI 环境）时注入，Qoder IDE 不得重复注入。
- hook 注入进的是会话上下文，优先级必须低于系统提示词；需要系统提示词级注入时，必须把带 `scripts/rules-front-matter/qoder.yml` 表头的规则文件（组装产物中的 `.qoder/rules/global-agent-behavior-constraints.md`）放入项目 `.qoder/rules/` 或 `~/.qoder/rules/`。
- 包内 rules 文件读取失败时必须退回固定提醒，不得阻断会话。

## 事件与注入

| 事件 | 注入内容 | 作用 |
|---|---|---|
| `SessionStart` | 全局智能体行为约束全文（`inject-constraints.js` 读取包内 rules，去掉 front matter） | 会话启动与压缩后恢复时注入全文，仅 CLI 环境；Qoder IDE 由 rules 组件加载，必须跳过 |
| `UserPromptSubmit` | `Finish every in-scope step before replying; stop only at enumerated critical decision points after completing all work that does not depend on the decision, with questions batched once. Never violate **global agent behavior constraints**; red-line violations that are not recognized and corrected fail the task.` 提醒（`inject-constraints.js`）；三行时间读数（`inject-clock.js`），分两条注入 | 首轮思考前重申全局智能体行为约束与时间基准 |
| `PreToolUse` | 同一提醒；同一三行读数，分两条注入 | 每次工具调用前重申，覆盖工具结果返回后的下一次思考 |
| `SubagentStart` | 同一提醒（`inject-constraints.js`） | 子代理会话启动时重申；时间读数不得进入子代理 |
| `SessionEnd` | 清理本 session 的时间状态 | 收尾时必须不留残留状态 |

- hook 必须用 `node`，超时必须为 10 秒；payload 非法或事件不支持时必须静默退出 0。
- 约束提醒与时间注入必须相互独立：提醒脚本不得输出时间，时间脚本不得输出提醒。
- 时间读数必须与 DSH `time-context` 一致：三行文本、turn 与 step、两种耗时基线；同一会话默认必须至少间隔 600000 毫秒（10 分钟），`SE_TIME_REFRESH_MS=0` 时每个合格步骤都必须注入。

## 命令

`constraints-check` 必须读取包内全局智能体行为约束，审查当前请求、方案或待执行命令；只审查，不得执行被审查对象。

## 安装后确认

必须确认 Qoder IDE 加载 Rules 组件且 Qoder CLI 由 `SessionStart` hook 注入全局智能体行为约束全文；重复注入或未注入时必须检查宿主标记与 rules 组件配置。

## 验收

- 安装后必须核对插件清单的 `rules`、`skills` 与 `hooks` 字段可解析，且 hooks 引用的脚本全部存在于包内。
- 必须验证 UserPromptSubmit、PreToolUse、SubagentStart 注入提醒，SessionStart 仅 CLI 注入全文，SessionEnd 清理时间状态。
- 必须验证 `constraints-check` 只审查不执行，并核对 14 个编码 skill 可被加载。
