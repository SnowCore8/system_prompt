# se-governance（DSH bundle）

DSH bundle：以 skill 提供者注册 19 个 skill，通过 `systemPrompt.section()` 注入全局用户约束；用户级
`AGENTS.md` 已含同内容时按 sha256 去重。每条用户消息进入时追加
`Never violate global user constraints` 提醒。MCP 服务器随包提供（`mcp/server.mjs`），可经
`dsh-mcp-client` 挂载。

`locale/en.json` 与 `locale/zh.json` 提供标题、描述和 `meta.detail`；`icon.svg` 经
`package.json` 的 `exports` 导出，`docs/` 随 `files` 发布。Plugins 页面用它们显示 bundle 的
标题、描述、图标与详情文档（详情图是 `docs/preview.svg`）。

## 组件

| 组件 | 说明 |
|---|---|
| 全局用户约束 section | `rules/global-user-constraints.md`；超过 64 KiB 时只注入读取提示 |
| 用户消息提醒 | 监听 `agent/inbox/inserted`；每条 `source.kind = user` 的消息注入一次固定提醒 |
| skill 提供者 | 19 个 skill 的索引与按需读取 |
| 展示资源 | 中英 locale、`icon.svg`、单图详情文档 `docs/DETAIL*.md`（`docs/preview.svg`） |
| MCP | `mcp/server.mjs`（stdio），8 个工具；注册方式见仓库的 `docs/mcp-usage.md` |

## 安装

```bash
dsh plugin --profile PROFILE add @snowcore8/se-dsh@<version>
```

本地目录用 `dsh plugin --profile PROFILE add ./se-dsh`。运行版 DSH 必须满足
`engines.dsh`（`^0.2.3-alpha.3`）。

## 验证

- 测试：`npm run --silent coverage:js`（含 `tests/dsh/provider.test.mjs` 与 `tests/dsh/metadata.test.mjs`）。
- 组装：`scripts/materialize.sh dsh /tmp/se-dsh`，核对 19 个 skill、全局用户约束、MCP 文件与
  `locale/`、`docs/`、`icon.svg` 齐全。
