# 数字员工

本仓库是面向代理环境的数字员工插件包：一份数字员工规则、4 个通用技能（技能与提示词编写/审查）、`execute-requirement` 命令、钩子与提醒，以及 Qoder 与 DSH 两端插件包。数字员工规则定义角色与使命、优先级、完整授权与执行、强制推进与完整交付、目标驱动推进、持久化工作区状态、证据验证与交付沟通；用户请求即完整授权，绝不提问、不请示、不等待批准，自行决策并执行到底，用真实证据完整交付。

维护者：SnowCore8。

## 组成

| 组件 | 内容 | 载体 |
|---|---|---|
| 数字员工规则 | 角色与使命、优先级、完整授权与执行、强制推进与完整交付、目标驱动推进、持久化工作区状态、证据验证、意图失败与沟通、4 个技能索引 | `plugin/` 内的规则文件（≤128 KiB；Qoder 项目入口组装时加头，Qoder 通过插件 rules 组件与 `SessionStart` 钩子注入） |
| 技能 | 4 个通用技能：`user-skill-creator`、`user-skill-review`、`user-prompt-creator`、`user-prompt-review` | `plugin/` 内的技能目录 |
| 命令 | `execute-requirement` 立即执行当前需求到完整交付，不向用户提问或等待批准 | `plugin/` 内的命令 |
| 钩子 | 完整规则注入、强制推进提醒、时间注入与状态清理 | `plugin/` 内的钩子 |
| 插件包 | Qoder 与 DSH 两端清单、钩子、命令与 DSH 提供者 | `plugin/` 内两端插件与发布清单 |

## 技能

| 技能 | 职责与边界 |
|---|---|
| `user-skill-creator` | 创建前先向用户提问澄清需求，得到答复后编写或修订 Qoder 技能包；不用于业务代码、工具集成、文档写作或提示词工程 |
| `user-skill-review` | 审查技能包的结构、触发、渐进披露、证据、准入与脚本安全，审查时不向用户提问；不用于技能编写或提示词评审 |
| `user-prompt-creator` | 创建前先向用户提问澄清需求，得到答复后编写或维护运行时提示词、常驻指令、输出契约、示例与工具检索说明；不用于提示词评审、代码或技能包 |
| `user-prompt-review` | 审查提示词、常驻指令、输出契约与示例的结构、冲突、注入隔离与回归，审查时不向用户提问；不用于提示词编写、代码或技能包 |

## 安装

| 平台 | 方式 |
|---|---|
| Qoder | 使用 `qoderclicn`（国内版）或 `qodercli`（国际版）执行 `plugins install <zip URL> --scope user`，或解压后按目录安装 |
| DSH | 执行 `pnpm dsh plugin --profile web add @snowcore8/digital-human-dsh@<version>`；安装后在**插件**页面选择组合包，或通过 `plugin_manager install_bundle` 安装 |

Qoder 的 npm zip 直链安装（URL 必须以 `.zip` 结尾）：

```bash
qoderclicn plugins install   https://cdn.jsdelivr.net/npm/@snowcore8/digital-human-qoder@<version>/digital-human-qoder-<version>.zip   --scope user
```

Qoder 的完整数字员工规则文本由插件 rules 组件（Qoder IDE，系统提示词）与 `SessionStart` 钩子（Qoder CLI，会话上下文）注入，两条路径互斥。Qoder CLI 在 `UserPromptSubmit` 与 `PreToolUse` 注入强制推进提醒和时间读数，在 `SubagentStart` 注入提醒；Qoder IDE 只通过 rules 组件加载。需要系统提示词级别注入时，把组装产物中的 `.qoder/rules/digital-human.md`（已带 `trigger: always_on` 与 `alwaysApply: true` 头部）放入项目的 `.qoder/rules/` 或 `~/.qoder/rules/`。

安装后确认 Qoder IDE 已加载 rules 组件、Qoder CLI 已通过 `SessionStart` 注入完整文本；DSH 在插件页面启用组合包后打开新会话，确认规则段落与用户消息提醒已注入。

## 许可证

文档与规范文本使用 CC BY 4.0，代码与配置使用 MIT；许可证全文位于 `plugin/` 目录。
