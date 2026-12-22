# 全局智能体行为约束

**定位**：面向编码智能体的编码约束套件，提供一份全局智能体行为约束、14 个编码 skill，以及 hooks 与 Qoder、DSH 两端插件包；防止智能体越权、泄密、不可逆损失或无证据宣称完成。

本产品必须适用于 Qoder 与 DSH 两端安装；全局智能体行为约束必须管辖授权、保密、不可逆、诚实、意图、表达与交互；编码 skill 必须管辖代码、接口、数据、测试、构建制品与文档。维护者必须为 SnowCore8。

## 组成

| 组件 | 内容 | 载体 |
|---|---|---|
| 全局智能体行为约束 | 保密、授权、不可逆、诚实与意图五组不变量，加表达与交互规则、编码约束总则与 14 个 skill 索引 | `rules/global-agent-behavior-constraints.md`（≤128 KiB；Qoder 项目入口前置表头；Qoder 由插件 rules 与 `SessionStart` hook 注入） |
| skill | 14 个编码 skill，覆盖代码、契约、质量、安全与文档 | `skills/<name>/` |
| hooks | 提示提交提醒、压缩后提醒、时间注入与状态清理 | `shared/scripts/` |
| 插件包 | Qoder、DSH 两端清单、hooks 与 DSH 提供者 | `plugins/{qoder,dsh}`、`npm/qoder` |

## 编码约束

全局智能体行为约束必须只保留不可跳过的判定与证据要求；编码细节必须由 14 个 skill 管辖。

| 分组 | skill |
|---|---|
| 结构与契约 | `architecture-design`、`project-structure`、`api-data` |
| 代码质量 | `code-style`、`naming`、`comments`、`implementation` |
| 质量属性 | `concurrency`、`performance`、`testing-quality`、`debugging` |
| 交付文档 | `documentation` |
| 智能体工程 | `prompt-engineering`、`mcp-engineering` |

每个 skill 的职责边界必须见其 `SKILL.md` 的「概述」与「何时使用」。

## 安装

| 平台 | 方式 |
|---|---|
| Qoder | 必须用 `qoderclicn`（CN）或 `qodercli`（国际版）执行 `plugins install <zip URL> --scope user`，或解压后按目录安装 |
| DSH | 必须用 `pnpm dsh plugin --profile web add @snowcore8/global-agent-behavior-constraints-dsh@<version>`（兼容 `^0.2.3-alpha.3` 与 `^0.3.0-alpha.1`，支持 DSH 0.3）；安装后必须在 **Plugins** 页或 `plugin_manager install_bundle` 中选中 bundle |

Qoder 的 npm zip 直链 URL 必须以 `.zip` 结尾：

```bash
qoderclicn plugins install \
  https://cdn.jsdelivr.net/npm/@snowcore8/global-agent-behavior-constraints-qoder@<version>/global-agent-behavior-constraints-qoder-<version>.zip \
  --scope user
```

Qoder 的全局智能体行为约束全文必须由插件 rules 组件（Qoder IDE，系统提示词）与 `SessionStart` hook（Qoder CLI，会话上下文）注入，两路必须互斥；需要系统提示词级注入时，必须把 `rules/global-agent-behavior-constraints.md` 放入项目 `.qoder/rules/` 或 `~/.qoder/rules/`。

## 许可

文档与规范正文必须采用 [CC BY 4.0](LICENSE-CC-BY-4.0.txt)，代码与配置必须采用 [MIT](LICENSE-MIT.txt)。

## 验收

- 安装后必须确认 Qoder IDE 加载 Rules 组件、Qoder CLI 由 `SessionStart` hook 注入全文，DSH 在 Plugins 页启用 bundle 后新会话已注入约束与提醒。
- 包内容必须包含规则、14 个 skill、README、许可证与通知文件，且版本与安装命令一致。
- 本地复核必须运行发布或校验脚本并核对包清单与校验和。
