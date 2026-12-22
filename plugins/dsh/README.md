# 全局智能体行为约束（DSH bundle）

**定位**：DSH bundle 说明，规定 bundle 的 skill 提供者、约束注入、提醒与展示资源；防止重复注入、安装后未启用或资源缺失。

本 bundle 必须适用于 DSH 0.2.3-alpha.3 与 0.3.0-alpha.1 及以上兼容版本；必须以 skill 提供者注册 14 个编码 skill，通过 `systemPrompt.section()` 注入全局智能体行为约束；用户级 `AGENTS.md` 已含同内容时必须按 sha256 去重。

每条用户消息进入时，必须追加包在 `<system-reminder>` 中的 `Finish every in-scope step before replying; stop only at enumerated critical decision points after completing all work that does not depend on the decision, with questions batched once. Never violate **global agent behavior constraints**; red-line violations that are not recognized and corrected fail the task.` 提醒。

`locale/en.json` 与 `locale/zh.json` 必须提供标题、描述和 `meta.detail`；`icon.svg` 必须经 `package.json` 的 `exports` 导出，`docs/DETAIL*.md` 与 `docs/preview.svg` 必须随 `files` 发布。Plugins 页面必须用它们显示 bundle 的标题、描述、图标与详情文档（详情图必须为 `docs/preview.svg`）。

## 组件

| 组件 | 说明 |
|---|---|
| 全局智能体行为约束 section | `rules/global-agent-behavior-constraints.md` |
| 用户消息提醒 | 监听 `agent/inbox/inserted`；每条 `source.kind = user` 的消息必须注入一次固定提醒，文本必须包在 `<system-reminder>` 中并声明 `source.form = instructions` |
| skill 提供者 | 必须提供 14 个编码 skill 的索引与按需读取 |
| 展示资源 | 必须包含中英 locale、`icon.svg`、单图详情文档 `docs/DETAIL*.md`（`docs/preview.svg`） |

## 安装

必须通过 pnpm 安装到 `web` profile：

```bash
pnpm dsh plugin --profile web add @snowcore8/global-agent-behavior-constraints-dsh@<version>
```

本地目录安装必须执行：

```bash
pnpm dsh plugin --profile web add ./global-agent-behavior-constraints-dsh
```

安装后必须选中 bundle 才能生效：必须在 DSH 左侧栏打开 **Plugins** 页，找到 `@snowcore8/global-agent-behavior-constraints-dsh` 并点击启用；或在智能体会话中使用 `plugin_manager install_bundle` 工具：

```
plugin_manager install_bundle
  target: "@snowcore8/global-agent-behavior-constraints-dsh@<version>"
```

运行版 DSH 必须满足 `engines.dsh`（`^0.2.3-alpha.3 || ^0.3.0-alpha.1`，支持 DSH 0.3）。

## 安装后确认

必须在 Plugins 页启用 bundle 后开新会话，确认全局智能体行为约束与用户消息提醒已注入。

## 验收

- 安装后必须核对 `exports`、`files`、`locale`、`DETAIL*.md` 与 `preview.svg` 全部存在于包内且结构合法。
- 必须验证 14 个编码 skill 按名称排序加载，且用户级 `AGENTS.md` 同内容时按 sha256 去重。
- 新会话必须确认系统提示词 section 与每条用户消息提醒均已出现，关闭插件后三者一并移除。
