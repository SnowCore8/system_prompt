# 数字员工（DSH 组合包）

为 DSH 会话提供数字员工角色规则、4 个通用技能，以及每条用户消息的工作提醒。收到需求即视为已接单：主动开工、从需求做到交付；工作区内按任务需要直接操作，工作区外操作必须有用户请求或明确授权。规则作为系统提示词段落进入每次模型请求，提醒包裹在 `<system-reminder>` 中，不产生额外模型请求，不存储凭据，不访问网络。

## 前置条件

- 使用支持组合包与技能提供者的 DSH 环境。
- 通过 pnpm 或本地目录安装；安装后在插件页面启用组合包。

## 首次启用

1. 使用下方命令安装组合包。
2. 在**插件**页面找到 `@snowcore8/digital-human-dsh` 并启用，或使用 `plugin_manager install_bundle`。
3. 打开新会话，确认规则段落、4 个技能与用户消息提醒均已出现；禁用后新会话不再注入。

## 组件

- 数字员工规则：通过 `systemPrompt.section()` 注入包内 `rules/digital-human.md`，包含岗位与职责、工作方式、交付与质量、操作边界、记忆与工作目录。用户级 `AGENTS.md` 经规范化后内容完全相同时跳过注入以避免重复。
- 技能：通过技能提供者注册 4 个通用技能的索引并按需读取 `SKILL.md`：`user-skill-creator` 与 `user-prompt-creator` 创建前先向用户提问澄清需求，得到答复后再创建；`user-skill-review` 与 `user-prompt-review` 直接审查，不向用户提问。`user-skill-review` 的审查脚本要求 Node.js 18+，仅使用 Node.js 标准库。
- 记忆与状态：保存在工作区的 `.digital-human/` 文件夹，由 `.gitignore` 排除，不进入 Git。
- 提醒：监听 `agent/inbox/inserted`，对每条 `source.kind = user` 的消息注入一次固定的数字员工工作提醒；文本包裹在 `<system-reminder>` 中并声明 `source.form = instructions`。
- 展示资源：`locale/en.json` 提供标题、描述与详情路径；`icon.svg` 通过 `package.json` 的 `exports` 导出；`docs/DETAIL.md` 提供面向用户的概述与 `docs/preview.svg` 配图，并通过 `files` 发布。

## 安装

```bash
pnpm dsh plugin --profile web add @snowcore8/digital-human-dsh@<version>
```

从本地目录安装：

```bash
pnpm dsh plugin --profile web add ./digital-human-dsh
```

或使用：

```text
plugin_manager install_bundle
  target: "@snowcore8/digital-human-dsh@<version>"
```

## 限制与卸载

- 组合包没有设置页，不发起网络请求，不存储凭据。
- 禁用或卸载组合包后，新会话不再注入规则段落、技能与提醒；已进入上下文的内容不会自动撤回。
- 时间由 DSH 自身注入；本组合包不重复注入时间。

## 安装后确认

在插件页面启用组合包后打开新会话，确认数字员工规则段落与用户消息提醒已注入；若用户级 `AGENTS.md` 已有规范化后完全相同的内容，规则段落按设计跳过。
