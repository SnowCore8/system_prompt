# 全局智能体行为约束（DSH bundle）

为 DSH 会话提供全局智能体行为约束、14 个编码 skill 与每条用户消息的完成纪律提醒。约束以系统提示 section 进入每次模型请求；提醒包在 `<system-reminder>` 中，不额外发起模型请求，也不保存凭据或访问网络。

## 前置条件

- 使用支持 bundle 与 skill 提供者的 DSH 环境。
- 通过 pnpm 或本地目录安装；安装后需在 Plugins 页启用 bundle。

## 首次启用

1. 按下方命令安装 bundle。
2. 在 **Plugins** 页找到 `@snowcore8/global-agent-behavior-constraints-dsh` 并启用，或使用 `plugin_manager install_bundle`。
3. 新开会话，确认约束 section、14 个 skill 与用户消息提醒均出现；关闭 bundle 后新会话不再注入。

## 组件

- 全局行为约束：以 `systemPrompt.section()` 注入包内 `rules/global-agent-behavior-constraints.md`。若用户级 `AGENTS.md` 规范化（去 BOM、统一换行、去首尾空白）后内容相同，则跳过注入以避免重复。
- skills：通过 skill 提供者注册 14 个编码 skill 的索引并按需读取 `SKILL.md`。
- 提醒：监听 `agent/inbox/inserted`，对每条 `source.kind = user` 的消息注入一次固定提醒，文本包在 `<system-reminder>` 中并声明 `source.form = instructions`。
- 展示资源：`locale/en.json` 与 `locale/zh.json` 提供标题、描述和详情路径；`icon.svg` 经 `package.json` 的 `exports` 导出，`docs/DETAIL*.md` 与 `docs/preview.svg` 随 `files` 发布。

## 安装

```bash
pnpm dsh plugin --profile web add @snowcore8/global-agent-behavior-constraints-dsh@<version>
```

本地目录安装：

```bash
pnpm dsh plugin --profile web add ./global-agent-behavior-constraints-dsh
```

或使用：

```text
plugin_manager install_bundle
  target: "@snowcore8/global-agent-behavior-constraints-dsh@<version>"
```

## 限制与卸载

- bundle 没有设置页，不发起网络请求，也不保存凭据。
- 停用或卸载 bundle 后，新会话不再注入 section、skill 与提醒；已进入上下文的内容不会自动撤回。
- 时间由 DSH 自身注入，本 bundle 不重复注入。

## 安装后确认

在 Plugins 页启用 bundle 后开新会话，确认全局行为约束 section 与用户消息提醒已注入；若用户级 `AGENTS.md` 已有规范化后相同内容，section 会按设计跳过。
