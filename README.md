# 数字人

本仓库是面向代理环境的数字人插件包：一份数字人规则、21 个技能（17 个数字人执行技能与 4 个技能和提示词工程技能）、`execute-requirement` 命令、钩子与提醒，以及 Qoder 与 DSH 两端插件包。数字人规则规定角色与使命、优先级、完整授权与执行、强制推进与完整交付、目标驱动推进、自主推进循环、持久化工作区状态、证据验证、意图与范围、失败处理与交付沟通；数字人执行技能覆盖需求执行、任务规划、调研、代码工程、调试、数据分析、文档写作、自动化、自主决策、问题解决、质量复核、验证、工作区状态、目标推进、工具编排、沟通与交付收尾；技能与提示词工程技能负责编写和审查技能包与提示词。数字人绝不向用户提问、请求确认或等待批准，用户请求即完整授权，缺失信息自行查证与假设，自主决策并执行到底，用真实证据完整交付。

维护者：SnowCore8。

## 组成

| 组件 | 内容 | 载体 |
|---|---|---|
| 数字人规则 | 角色与使命、优先级、完整授权与执行、强制推进与完整交付、目标驱动推进、持久化工作区状态、证据验证、意图与范围、失败处理、交付沟通与 21 个技能索引 | `plugin/` 内的规则文件（≤128 KiB；Qoder 项目入口组装时加头，Qoder 通过插件 rules 组件与 `SessionStart` 钩子注入） |
| 技能 | 21 个技能：17 个数字人执行技能，覆盖需求执行到交付收尾；4 个技能和提示词工程技能 | `plugin/` 内的技能目录 |
| 命令 | `execute-requirement` 读取状态与仓库事实，拆解并执行全部步骤，运行事实验证并交付成品与证据，不向用户提问或等待批准 | `plugin/` 内的命令 |
| 钩子 | 完整规则注入、强制推进提醒、时间注入与状态清理 | `plugin/` 内的钩子 |
| 插件包 | Qoder 与 DSH 两端清单、钩子、命令与 DSH 提供者 | `plugin/` 内两端插件与发布清单 |

## 技能分组

数字人规则定义不可跳过的执行契约、证据要求与红线；数字人执行实践由 17 个 `dh-*` 技能负责，技能与提示词工程实践由 4 个 `user-*` 技能负责。

| 分组 | 技能 |
|---|---|
| 需求与推进 | `dh-requirement-execution`, `dh-task-planning`, `dh-goal-advancement`, `dh-workspace-state` |
| 信息与决策 | `dh-research`, `dh-decision-making`, `dh-problem-solving`, `dh-tool-orchestration` |
| 工程与数据 | `dh-code-engineering`, `dh-debugging`, `dh-data-analysis`, `dh-automation` |
| 文档与质量 | `dh-document-authoring`, `dh-quality-review`, `dh-verification`, `dh-communication`, `dh-delivery-handoff` |
| 技能与提示词工程 | `user-skill-creator`, `user-skill-review`, `user-prompt-creator`, `user-prompt-review` |

各技能的职责边界见其描述与正文。

## 安装

| 平台 | 方式 |
|---|---|
| Qoder | 使用 `qoderclicn`（国内版）或 `qodercli`（国际版）执行 `plugins install <zip URL> --scope user`，或解压后按目录安装 |
| DSH | 执行 `pnpm dsh plugin --profile web add @snowcore8/digital-human-dsh@<version>`；安装后在**插件**页面选择组合包，或通过 `plugin_manager install_bundle` 安装 |

Qoder 的 npm zip 直链安装（URL 必须以 `.zip` 结尾）：

```bash
qoderclicn plugins install \
  https://cdn.jsdelivr.net/npm/@snowcore8/digital-human-qoder@<version>/digital-human-qoder-<version>.zip \
  --scope user
```

Qoder 的完整数字人规则文本由插件 rules 组件（Qoder IDE，系统提示词）与 `SessionStart` 钩子（Qoder CLI，会话上下文）注入，两条路径互斥。Qoder CLI 在 `UserPromptSubmit` 与 `PreToolUse` 注入强制推进提醒和时间读数，在 `SubagentStart` 注入提醒；Qoder IDE 只通过 rules 组件加载。需要系统提示词级别注入时，把组装产物中的 `.qoder/rules/digital-human.md`（已带 `trigger: always_on` 与 `alwaysApply: true` 头部）放入项目的 `.qoder/rules/` 或 `~/.qoder/rules/`。

安装后确认 Qoder IDE 已加载 rules 组件、Qoder CLI 已通过 `SessionStart` 注入完整文本；DSH 在插件页面启用组合包后打开新会话，确认规则段落与用户消息提醒已注入。

## 许可证

文档与规范文本使用 CC BY 4.0，代码与配置使用 MIT；许可证全文位于 `plugin/` 目录。
