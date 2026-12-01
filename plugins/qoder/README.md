# se-governance（Qoder 插件）

Qoder 插件：以插件包 `rules/` 提供治理章程（Qoder IDE 作为 Rules 组件加载）；提示提交时注入提醒与时间，
压缩后恢复提醒；随包提供 19 个 skill、内置单文件 MCP 服务器与门禁审查命令。

## Rules

- 清单声明 `"rules": "./rules/"`；Qoder IDE 把包内 `rules/global-user-constraints.md` 作为 Rules 组件
  注入，front matter 的 `trigger: always_on` 使其始终生效。
- 章程全文不再由 hook 注入。Qoder CLI 1.1.99 的 `plugins validate` 仍把 `rules` 报告为未知清单字段并
  忽略；该版本只有提醒与时间，没有章程全文，需升级 CLI 或使用 IDE。

## 事件与注入

| 事件 | 注入内容 | 生命周期作用 |
|---|---|---|
| `SessionStart`（`matcher: compact`） | 一句章程提醒与两行时间 | 压缩后恢复门禁判断依据 |
| `UserPromptSubmit` | `Never violate global user constraints` 提醒加三行时间 | 每轮请求重申章程与时间基准 |
| `PreToolUse` / `PostToolUse` / `PostToolUseFailure` | 一行时间 | 记录工具动作的时间基准 |
| `SessionEnd` | 清理本 session 的时间状态 | 收尾时不留残留状态 |

- hook 用 `node`（CI 覆盖 Node 22/24），超时 10 秒；payload 非法或事件不支持时静默退出 0。

## 命令

`constraints-check` 读取包内章程，审查当前请求、方案或待执行命令；只审查，不执行被审查对象。

## 验证

- 组装：`scripts/materialize.sh qoder /tmp/se-qoder`；校验：`qoderclicn plugins validate /tmp/se-qoder`。
  CLI 1.1.99 会对 `rules` 字段输出 unknown field 警告但仍判定包有效；IDE 侧按 Rules 组件加载。
- 冒烟：IDE 安装后确认 Rules 组件加载章程；CLI 1.1.99 仅验证提醒与时间。

## MCP

插件内置单文件 MCP 服务器：清单声明 `"mcpServers": "./.mcp.json"`，`.mcp.json` 以
`node ${QODER_PLUGIN_ROOT}/mcp/se-mcp.mjs` 启动。服务器由 esbuild 打包，包含 SDK 与 zod，
安装插件即注册，运行时不下载依赖。独立 npm 包 `@snowcore8/se-mcp` 仍可用于其他客户端，
见 [docs/mcp-usage.md](../../docs/mcp-usage.md)。
