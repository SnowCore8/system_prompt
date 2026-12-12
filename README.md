# se-governance：软件工程编码约束套件

**面向编码智能体的编码约束套件**：一份全局用户约束、15 个编码 skill，以及 hooks 与 Qoder、Qwen Code、DSH 三端插件包。全局用户约束管授权、保密、不可逆、诚实、意图、表达与交互；编码 skill 管代码、接口、数据、测试、构建制品与文档。

维护者：SnowCore8。

## 组成

| 组件 | 内容 | 载体 |
|---|---|---|
| 全局用户约束 | 保密、授权、不可逆、诚实与意图五组不变量，加表达与交互规则、编码约束总则与 15 个 skill 索引 | `rules/global-user-constraints.md`（≤128 KiB；Qoder/Qwen 项目入口前置表头；Qoder 由插件 rules 与 `SessionStart` hook 注入，Qwen 由 `contextFileName` 注入） |
| skill | 15 个编码 skill，覆盖代码、契约、质量、安全与文档 | `skills/<name>/` |
| hooks | 提示提交提醒、压缩后提醒、时间注入与状态清理 | `shared/scripts/` |
| 插件包 | Qoder、Qwen Code、DSH 三端清单、hooks 与 DSH 提供者 | `plugins/{qoder,qwen,dsh}`、`npm/{qoder,qwen}` |

## 编码约束

全局用户约束只保留不可跳过的判定与证据要求；编码细节由 15 个 skill 管辖。

| 分组 | skill |
|---|---|
| 结构与契约 | `architecture-design`、`project-structure`、`api-data` |
| 代码质量 | `code-style`、`naming`、`comments`、`implementation` |
| 质量属性 | `concurrency`、`performance`、`security-compliance`、`testing-quality`、`debugging` |
| 交付文档 | `documentation` |
| 智能体工程 | `prompt-engineering`、`mcp-engineering` |

每个 skill 的职责边界见其 `SKILL.md` 的「概述」与「何时使用」。

## 安装

| 平台 | 方式 |
|---|---|
| Qoder | `qoderclicn`（CN）或 `qodercli`（国际版）执行 `plugins install <zip URL> --scope user`，或解压后按目录安装 |
| Qwen Code | 下载 zip 后 `qwen extensions install se-governance-qwen-<version>.zip` |
| DSH | `pnpm dsh plugin --profile web add @snowcore8/se-dsh@<version>`（兼容 `^0.2.3-alpha.3` 与 `^0.3.0-alpha.1`，支持 DSH 0.3）；安装后在 **Plugins** 页或 `plugin_manager install_bundle` 中选中 bundle |

Qoder 的 npm zip 直链（URL 必须以 `.zip` 结尾）：

```bash
qoderclicn plugins install \
  https://cdn.jsdelivr.net/npm/@snowcore8/se-qoder@<version>/se-governance-qoder-<version>.zip \
  --scope user
```

Qoder 的全局用户约束全文由插件 rules 组件（Qoder IDE，系统提示词）与 `SessionStart` hook（Qoder CLI，会话上下文）注入，两路互斥；需要系统提示词级注入时，把 `rules/global-user-constraints.md` 放入项目 `.qoder/rules/` 或 `~/.qoder/rules/`。

Qwen 的 zip 从同前缀 npm 包下载后安装：

```bash
curl -fLO https://cdn.jsdelivr.net/npm/@snowcore8/se-qwen@<version>/se-governance-qwen-<version>.zip
qwen extensions install se-governance-qwen-<version>.zip
```

## 许可

文档与规范正文采用 [CC BY 4.0](LICENSE-CC-BY-4.0.txt)，代码与配置采用 [MIT](LICENSE-MIT.txt)。
