# 全局智能体行为约束（DSH bundle）

DSH bundle：以 skill 提供者注册 14 个编码 skill，通过 `systemPrompt.section()` 注入全局智能体行为约束，并在每条用户消息进入时注入提醒。

运行版 DSH 需满足 `engines.dsh`：`^0.2.3-alpha.3 || ^0.3.0-alpha.1`（覆盖 DSH 0.2.3+ 与 0.3.0 预发布/正式版）。

每条用户消息进入时追加包在 `<system-reminder>` 中的提醒：

`Finish every in-scope step you can before replying; stop only at enumerated critical decision points or when context, tool time limits, or platform limits prevent completion, after completing all work that does not depend on the decision, with questions batched once. Never violate **global agent behavior constraints**; red-line violations that are not recognized and corrected fail the task.`

全局智能体行为约束 section 读取包内 `rules/global-agent-behavior-constraints.md`。与用户级 AGENTS.md 比较前会规范化文本（去 BOM、统一换行、去首尾空白）再按 sha256 去重；内容相同则跳过 section 注入。`locale/en.json` 与 `locale/zh.json` 提供标题、描述和 `meta.detail`；`icon.svg` 经 `package.json` 的 `exports` 导出，`docs/DETAIL*.md` 与 `docs/preview.svg` 随 `files` 发布。Plugins 页面用这些资源显示标题、描述、图标与详情图。

## 组件

| 组件 | 说明 |
|---|---|
| 全局智能体行为约束 section | `rules/global-agent-behavior-constraints.md` |
| 用户消息提醒 | 监听 `agent/inbox/inserted`；每条 `source.kind = user` 的消息注入一次固定提醒，文本包在 `<system-reminder>` 中并声明 `source.form = instructions` |
| skill 提供者 | 14 个编码 skill 的索引与按需读取 |
| 展示资源 | 中英 locale、`icon.svg`、单图详情文档 `docs/DETAIL*.md`（`docs/preview.svg`） |

## 安装

通过 pnpm 安装到 `web` profile：

```bash
pnpm dsh plugin --profile web add @snowcore8/global-agent-behavior-constraints-dsh@<version>
```

本地目录安装：

```bash
pnpm dsh plugin --profile web add ./global-agent-behavior-constraints-dsh
```

安装后需要在 **Plugins** 页找到 `@snowcore8/global-agent-behavior-constraints-dsh` 并启用；或在智能体会话中使用 `plugin_manager install_bundle`：

```
plugin_manager install_bundle
  target: "@snowcore8/global-agent-behavior-constraints-dsh@<version>"
```

## 安装后确认

在 Plugins 页启用 bundle 后开新会话，确认全局智能体行为约束 section 与用户消息提醒已注入；关闭 bundle 后，新会话不再注入。若用户级 `AGENTS.md` 已有规范化后相同内容，section 会按设计跳过。
