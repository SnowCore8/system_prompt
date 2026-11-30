# MCP 用法

`@snowcore8/se-mcp` 是套件的 MCP 服务器（stdio），提供 9 个工具。安装方式分三端。

## 工具

| 工具 | 参数 | 输出 |
|---|---|---|
| `constraints_check` | `text` | 命中的章程条款编号与标题，附启发式审查免责声明 |
| `risk_classify` | `files?`、`shared?`、`production?`、`irreversible?` | R0/R1/R2 与依据 |
| `gate_record` | `gate`、`decision`、`evidence`、`conditions?`、`owner?`、`nextGate?` | 门禁记录模板 |
| `gate_check` | `gate`、`decision`、`evidence[]`、`conditions?`、`owner?`、`due?`、`closureEvidence?` | 缺失证据、未知键、条件字段缺失与 `ready_for_go` |
| `list_skills` | 无 | 24 个 skill 的名称与触发描述 |
| `lifecycle_stage` | `kind`（question/requirement/design/build/verify/release/operate/retire） | 建议阶段、门禁与最低证据 |
| `change_assessment` | `baseline`、`change`、`reason` | 变更请求与影响评估模板 |
| `release_checklist` | 无 | G5 发布检查单 |
| `retrospective` | 无 | G7 复盘模板 |

审查类输出是启发式静态匹配，不构成人工审查结论。`gate_check` 的证据键按 G0–G7 的最低证据表定义（如 G4
的 `test_output`、`security_compliance`、`performance_concurrency`、`acceptance_conclusion`、
`independent_review`），未知键会被单独报告。

## Qoder

插件安装即注册：Qoder 插件包内置单文件服务器 `mcp/se-mcp.mjs`，清单以
`"mcpServers": "./.mcp.json"` 声明，`.mcp.json` 通过 `${QODER_PLUGIN_ROOT}` 指向包内文件，
运行时不下载依赖。CN 版与国际版共用同一插件包。

需要独立使用（旧版本插件、其他客户端或自行管理版本）时，可手动注册：

```json
{
  "mcpServers": {
    "se-governance": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@snowcore8/se-mcp@<version>"]
    }
  }
}
```

CN 版配置在 `~/.qoder-cn/settings.json`，国际版在 `~/.qoder/settings.json`；项目级服务器写入 `.mcp.json`。
两版也可分别用 `qoderclicn mcp add` 与 `qodercli mcp add` 注册同一命令（`--scope user` 写入用户级配置）。

## Qwen Code

扩展安装即注册：`qwen-extension.json` 以 `"mcpServers"` 声明服务器，`args` 使用
`${extensionPath}${/}mcp${/}se-mcp.mjs` 指向包内文件，运行时不下载依赖。

需要独立使用（旧版本扩展或其他场景）时，可在 `~/.qwen/settings.json` 注册：

```json
{
  "mcpServers": {
    "se-governance": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@snowcore8/se-mcp@<version>"]
    }
  }
}
```

或使用 `qwen mcp add` 添加。

## DSH

DSH 经 `dsh-mcp-client` 挂载 MCP 服务器；本套件的 DSH bundle 内置打包后的单文件 `mcp/server.mjs`
（含 SDK 与 zod），把服务器挂到 `dsh-mcp-client` 的配置，command 指向包内 `mcp/server.mjs`。

## 本地冒烟

```bash
node mcp/server.mjs
```

用 MCP inspector 或任意 MCP 客户端连接 stdio 即可；仓库自带 `tests/mcp/stdio.test.mjs` 做握手与工具
调用冒烟。
