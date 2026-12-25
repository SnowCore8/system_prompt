# 贡献与维护约定

本文件是仓库的人类贡献者与维护者约定，规定变更范围、真源、流程、skill 维护与验证要求。本约定不进入模型上下文；智能体项目指令见 [AGENTS.md](AGENTS.md)，两者分离。

本文件只约束本仓库的维护工作；与全局智能体行为约束冲突时，以全局智能体行为约束为准。维护者为 SnowCore8（仓库所有者），审查与发布授权见 [GOVERNANCE.md](GOVERNANCE.md)。

## 范围与优先级

- 只修改被请求的内容；仓库为唯一真源，不另建副本。
- 代码注释与文档注释使用中文；第三方引入代码保留其原文注释。
- 开发入口由 `scripts/assemble.sh` 生成到 `.dsh`、`.qoder`；生成目录不提交，不依赖软链。

## 真源与组装

| 内容 | 真源 | 生成物 |
|---|---|---|
| 全局智能体行为约束 | `plugin/rules/global-agent-behavior-constraints.md` | 两端入口与包内 `rules/`；Qoder 项目入口前置表头，DSH `rules/` 无头；表头见 `scripts/rules-front-matter/` |
| skill | `plugin/skills/<name>/SKILL.md` 与 `references/` | `.dsh/skills`、`.qoder/skills`、包内 `skills/` |
| hooks | `plugin/shared/scripts/` | 仅 Qoder 包的 `scripts/`（`scripts/materialize.sh qoder` 复制） |
| 包清单 | `plugin/plugins/qoder/.qoder-plugin/plugin.json`、`plugin/package.json`、`plugin/npm/qoder/package.json` | 由 `scripts/materialize.sh` 组装的安装包 |

## 仓库结构

| 路径 | 作用 |
|---|---|
| `plugin/rules/`、`plugin/skills/`、`plugin/shared/` | 唯一真源：全局智能体行为约束、14 个编码 skill、hooks |
| `plugin/plugins/{qoder,dsh}` | 两端清单、hooks 与 DSH 提供者 |
| `plugin/npm/qoder` | 平台 zip 承载包清单 |
| `scripts/` | 组装、出包、校验、版本同步、基准与 Markdown 校验器 |
| `plugin/docs/` | 插件展示文档，仅 `DETAIL*.md` 与 `preview.svg`，由 `materialize.sh dsh` 复制进 DSH 包 |
| `docs/` | 仓库维护文档：内容地图、提示词台账与写法、hook 与注入、威胁模型、发布手册 |
| `tests/`、`.github/` | 测试与 CI/Release 工作流 |
| `AGENTS.md`、`CONTRIBUTING.md`、`package.json` | 智能体项目指令、人类贡献约定与仓库开发工具链清单 |

## 变更流程

| 步骤 | 本仓库动作 | 证据 |
|---|---|---|
| 受理 | 复述变更对象、预期结果、不做什么与停止条件 | 变更说明 |
| 计划 | 固定范围与验收标准，写明受影响的 skill、文档与回滚方式 | 计划或任务清单、验收句 |
| 实施 | 只改真源，小步提交；每个逻辑单元完成并通过相关验证后即时提交；生成目录由脚本重建 | 源文件 diff、组装结果 |
| 验证 | 按改动范围运行相关用例；跨模块、共享配置、依赖或构建系统变更或发布前运行 `scripts/check.sh`；人工核对规则语义 | 校验输出、退出码、核对结论 |
| 提交 | 按主题拆分提交，粘贴真实输出 | 提交消息、PR 记录 |
| 发布 | 按 [docs/release.md](docs/release.md) 走发布流程 | 发布记录、校验和 |

- 不跳过验证；未运行的验证写“未运行”，不粘贴未曾见到的输出。
- 交付时先给结论与状态，再给证据。
- **默认按主题拆分提交，无需询问**：每个逻辑单元完成并通过相关验证后立即提交，不等用户要求；一个提交只承载一个主题；同一主题的源码、测试与必要文档同批提交；跨主题改动分开提交；推送仍需明确同意。跨侧改动按 AGENTS.md 拆为插件包侧在前、仓库侧收尾的连续两个提交。
- 同一问题连续两次返工未解决时升级：重新评估范围、方案或目标。

## 新增或改名 skill

1. 在 `plugin/skills/<name>/` 建立 `SKILL.md` 与 `references/`；frontmatter 的 `name` 与目录名一致。
2. 按 [AGENTS.md](AGENTS.md) 的「skill 写法」与 [docs/prompt-style.md](docs/prompt-style.md) 组织：frontmatter 只留 `name` 与 `description`，正文写用途与触发时机、指令、输入输出示例与边界情况；主文件不超过 500 行，详细材料放 `references/` 并用一级相对路径链接引用。
3. 更新 [docs/content-map.md](docs/content-map.md)、[docs/prompt-inventory.md](docs/prompt-inventory.md) 与 README 分组表。
4. 全仓检索旧的 skill 数量（当前为 14）并同步所有硬编码断言与说明，包括脚本断言、包清单、插件说明、仓库文档与测试；至少核对 `scripts/dist.sh`、`scripts/check.sh`、`scripts/install-local.sh`、`scripts/assemble.sh`、`plugin/plugins/qoder/.qoder-plugin/plugin.json`、`plugin/package.json`、`plugin/plugins/{dsh,qoder}/README.md`、`README.md`、`docs/threat-model.md`、`SECURITY.md` 与 `tests/dsh/provider.test.mjs`。
5. 运行 `scripts/assemble.sh --check` 校验两端组装；仅在需要两端项目级入口做本地联调时运行 `dev`，联调后清理生成目录；运行 `scripts/materialize.sh <包> <目录>` 验证安装包。
6. 运行 `scripts/check.sh`；涉及分发时按 [docs/release.md](docs/release.md) 出包并核对 zip 内容。

## 文档变更

- 根 README 与各包 README 的安装命令、包名、路径与平台差异与实际清单一致，不虚构命令或行为；根 README 不进入发布包。
- **禁止废话文学**：文档不写空话、套话、同义反复与无信息量总结；**删除后不改变理解的内容不得保留**。
- 文档提到的 skill 数量保持 14；全局智能体行为约束上限保持 128 KiB（131,072 字节）。
- 重写规则、skill 或文档时删除被替代的旧规则、旧路径、旧计数与旧示例；**只要已经确定不再使用，即可自行清理，无需逐项确认**；不让新旧内容并存，历史信息写入 CHANGELOG 或提交消息。
- 每个段落、列表项与引用块各占一行，段内不手工换行；不按字数折行，不拆断行内代码、链接、URL、表格与标识符；标题、表格、代码、HTML 与 frontmatter 保持原结构。
- 相对链接指向存在的文件；不使用制表符，文件以单个换行结尾。
- 组件格式遵循 [docs/prompt-style.md](docs/prompt-style.md)；其它文档按各自读者与用途组织，不套用统一模板。

## 校验与打包

本地环境需要 `python3`、`node`、`npm` 与 `git`；CI 在 Python 3.12/3.14 与 Node 24 的组合上运行校验。

```bash
python3 -m pip install --require-hashes -r requirements-dev.txt
npm ci
scripts/assemble.sh --check
scripts/check.sh
```

需要 Qoder/DSH 项目级入口做本地联调时运行 `scripts/assemble.sh dev`，并在联调后清理生成目录。

`scripts/check.sh` 覆盖：

- 全局智能体行为约束体积（≤128 KiB）、Markdown 严格校验与 14 个 skill 及组件官方格式契约。
- hooks/校验器测试、JS lint 与格式（Biome）、JS 覆盖率。
- shellcheck、ruff、依赖审计、Python 覆盖率、JSON 校验与敏感文件检查。
- 零软链、组装与两端包清单及资源一致性。

缺少 `shellcheck` 或 `qoderclicn` 时对应段打印「跳过」；缺少必要工具时脚本直接退出 2。CI 另含 Windows 验证、跨时区可复现构建、hook 冷启动预算与 CodeQL；发布流程带 npm provenance 与构建来源证明，见 [docs/release.md](docs/release.md)。

- 依赖安装：`requirements-dev.txt` 由 `pip-compile --generate-hashes --allow-unsafe` 从 `requirements-dev.in` 生成，用最低支持的 Python 3.12 重新生成；JS 工具链用 `npm ci` 安装。
- 单文件 Markdown 校验：`python3 scripts/mdcheck/check.py --strict <文件>`。
- 单独运行测试：`python3 -B -m unittest discover -s tests/mdcheck -p 'test_*.py'`、`python3 -B -m unittest discover -s tests/skill -p 'test_*.py'`、`npm run --silent check:js`、`npm run --silent coverage:js`。
- 性能预算：`npm run --silent bench:hooks`（hook 冷启动 p95 < 500ms）。
- 包内容核对：`scripts/materialize.sh dsh /tmp/global-agent-behavior-constraints-dsh`、`scripts/materialize.sh qoder /tmp/global-agent-behavior-constraints-qoder`；Qoder 包再运行 `qoderclicn plugins validate /tmp/global-agent-behavior-constraints-qoder`。

## 安全与变更

- 漏洞报告与安全责任见 [SECURITY.md](SECURITY.md)；威胁模型见 [docs/threat-model.md](docs/threat-model.md)。
- 可观察变更记录在 [CHANGELOG.md](CHANGELOG.md)。

## 分支与审查

- 分支模型为 trunk-based：单人维护，直接提交 `master`，不强制 PR。
- `.github/CODEOWNERS` 将全部路径指派给仓库所有者；PR 模板要求粘贴 `scripts/check.sh` 的真实输出与退出码。
- 安全、凭据与不可逆操作变更须取得独立审查，结论不得由执行者自批；发布变更的授权以维护者显式打 tag 与推送、推送前 `scripts/check.sh` 通过为准，独立审查在可得时执行、不作为发布阻塞门禁。分支保护与发布授权见 [GOVERNANCE.md](GOVERNANCE.md)。
- 交付前确认修改只落在真源与必要文档，未改动生成目录，提交按主题与跨侧边界拆分；跨模块、共享配置、依赖或构建系统变更时运行 `scripts/check.sh` 并通过，未运行项写明「未运行」并粘贴真实输出。
- 新增、改名 skill 时确认 14 个计数、内容地图、台账、README 与测试断言已同步；组件通过官方格式契约测试。
