# 全局智能体行为约束

本套件面向编码智能体，提供一份全局智能体行为约束、17 个 skill，以及 hooks 与 Qoder、DSH 两端插件包。全局智能体行为约束管授权、保密、不可逆、诚实、意图、表达与交互；skill 管代码、接口、数据、测试、构建制品、文档与 skill 工程。

维护者：SnowCore8。

## 组成

| 组件 | 内容 | 载体 |
|---|---|---|
| 全局智能体行为约束 | 保密、授权、不可逆、诚实与意图五组不变量，加表达与交互规则、编码约束总则与 17 个 skill 索引 | `plugin/` 内的规则文件（≤128 KiB；Qoder 项目入口前置表头；Qoder 由插件 rules 与 `SessionStart` hook 注入） |
| skill | 17 个 skill，覆盖代码、契约、质量、安全、文档与 skill 工程 | `plugin/` 内的 skill 目录 |
| hooks | 约束全文注入、提醒、时间注入与状态清理 | `plugin/` 内的 hooks |
| 插件包 | Qoder、DSH 两端清单、hooks 与 DSH 提供者 | `plugin/` 内的两端插件与发布清单 |

## skill 分组

全局智能体行为约束只保留不可跳过的判定与证据要求；编码细节与 skill 工程由 17 个 skill 管辖。

| 分组 | skill |
|---|---|
| 结构与契约 | `user-architecture-design`、`user-project-structure`、`user-api-data` |
| 代码质量 | `user-code-style`、`user-naming`、`user-comments`、`user-implementation` |
| 质量属性 | `user-concurrency`、`user-performance`、`user-testing-quality`、`user-debugging` |
| 交付文档 | `user-documentation` |
| 智能体工程 | `user-prompt-creator`、`user-prompt-review`、`user-mcp-engineering` |
| Skill 工程 | `user-skill-creator`、`user-skill-review` |

每个 skill 的职责边界见其描述与正文。

## 安装

| 平台 | 方式 |
|---|---|
| Qoder | 使用 `qoderclicn`（CN）或 `qodercli`（国际版）执行 `plugins install <zip URL> --scope user`，或解压后按目录安装 |
| DSH | 使用 `pnpm dsh plugin --profile web add @snowcore8/global-agent-behavior-constraints-dsh@<version>`；安装后在 **Plugins** 页或 `plugin_manager install_bundle` 中选中 bundle |

Qoder 的 npm zip 直链（URL 必须以 `.zip` 结尾）：

```bash
qoderclicn plugins install \
  https://cdn.jsdelivr.net/npm/@snowcore8/global-agent-behavior-constraints-qoder@<version>/global-agent-behavior-constraints-qoder-<version>.zip \
  --scope user
```

Qoder 的全局智能体行为约束全文由插件 rules 组件（Qoder IDE，系统提示词）与 `SessionStart` hook（Qoder CLI，会话上下文）注入，两路互斥。Qoder CLI 在 `UserPromptSubmit` 与 `PreToolUse` 注入提醒与时间读数，在 `SubagentStart` 注入提醒；Qoder IDE 只由 rules 组件加载。需要系统提示词级注入时，把组装产物中的 `.qoder/rules/global-agent-behavior-constraints.md`（已带 `trigger: always_on` 与 `alwaysApply: true` 表头）放入项目 `.qoder/rules/` 或 `~/.qoder/rules/`。

安装后确认 Qoder IDE 已加载 Rules 组件、Qoder CLI 由 `SessionStart` 注入全文；DSH 在 Plugins 页启用 bundle 后开新会话确认约束 section 与用户消息提醒已注入。

## 许可

文档与规范正文采用 CC BY 4.0，代码与配置采用 MIT；许可证文本位于 `plugin/` 目录。
