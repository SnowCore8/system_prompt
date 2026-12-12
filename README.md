# se-governance：软件工程编码约束套件

**面向编码智能体的编码约束套件**：一份全局用户约束、15 个编码 skill，以及 hooks、组装/出包/校验脚本与 CI。全局用户约束管授权、保密、不可逆、诚实与意图；编码 skill 管代码、接口、数据、测试、构建制品与文档。

维护者：SnowCore8。维护与发布见 [GOVERNANCE.md](GOVERNANCE.md) 与 [docs/release.md](docs/release.md)。

## 组成

| 组件 | 内容 | 载体 |
|---|---|---|
| 全局用户约束 | 保密、授权、不可逆、诚实与意图五组不变量，加编码约束总则与 15 个 skill 索引 | `rules/global-user-constraints.md`（≤128 KiB；Qoder/Qwen 项目入口前置表头；Qoder 由插件 rules 与 `SessionStart` hook 注入，Qwen 由 `contextFileName` 注入） |
| skill | 15 个编码 skill，覆盖代码、契约、质量、安全与文档 | `skills/<name>/` |
| hooks | 提示提交提醒、压缩后提醒、时间注入与状态清理 | `shared/scripts/` |
| scripts | 组装、出包、全量校验、版本同步、性能基准、Markdown 校验器 | `scripts/` |
| workflows | 版本矩阵、Windows、可复现构建、性能预算、CodeQL、provenance 发布 | `.github/workflows/` |

## 编码约束

全局用户约束只保留不可跳过的判定与证据要求；编码细节由 15 个 skill 管辖。

| 分组 | skill |
|---|---|
| 结构与契约 | `architecture-design`、`project-structure`、`api-data` |
| 代码质量 | `code-style`、`naming`、`comments`、`implementation` |
| 质量属性 | `concurrency`、`performance`、`security-compliance`、`testing-quality`、`debugging` |
| 交付文档 | `documentation` |
| 智能体工程 | `prompt-engineering`、`mcp-engineering` |

每个 skill 的职责边界见其 `SKILL.md` 的「概述」与「何时使用」；跨 skill 分工见 [docs/content-map.md](docs/content-map.md)。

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

## 开发与验证

开发与校验需要 `python3`、`node`、`npm` 与 `git`；CI 在 Python 3.12/3.14 与 Node 24 的组合上运行校验。

```bash
python3 -m pip install --require-hashes -r requirements-dev.txt
npm ci                       # 安装 Biome、c8 等开发依赖
scripts/assemble.sh --check  # 在临时目录校验三端组装（不落工作区）
scripts/check.sh             # 全量校验
```

需要 Qoder/Qwen/DSH 项目级入口做本地联调时，再运行 `scripts/assemble.sh dev`，并在联调后清理生成目录。

`scripts/check.sh` 覆盖：全局用户约束体积（≤128 KiB）、Markdown 严格校验、15 个 skill 写法契约、hooks/校验器测试、JS lint 与格式（Biome）、JS 覆盖率、shellcheck、ruff、依赖审计、Python 覆盖率、JSON、敏感文件、零软链、组装与三端包清单及资源一致性。CI 另含 Windows 验证、跨时区可复现构建、hook 冷启动预算与 CodeQL；发布流程带 npm provenance 与构建来源证明，见 [docs/release.md](docs/release.md)。

## 目录

| 路径 | 作用 |
|---|---|
| `rules/`、`skills/`、`shared/` | 唯一真源：全局用户约束、15 个编码 skill、hooks |
| `plugins/{qoder,qwen,dsh}` | 三端清单、hooks 与 DSH 提供者 |
| `npm/{qoder,qwen}` | 平台 zip 承载包清单 |
| `scripts/` | 组装、出包、校验、版本同步、基准与 Markdown 校验器 |
| `docs/` | 内容地图、提示词台账与写法、hook 与注入、威胁模型、发布手册 |
| `tests/`、`.github/` | 测试与 CI/Release 工作流 |
| `AGENTS.md`、`CONTRIBUTING.md` | 智能体项目指令与人类贡献约定 |

## 安全、许可与变更

- 漏洞报告与安全责任见 [SECURITY.md](SECURITY.md)；威胁模型见 [docs/threat-model.md](docs/threat-model.md)。
- 文档与规范正文采用 [CC BY 4.0](LICENSE-CC-BY-4.0.txt)，代码与配置采用 [MIT](LICENSE-MIT.txt)。
- 可观察变更记录在 [CHANGELOG.md](CHANGELOG.md)。
