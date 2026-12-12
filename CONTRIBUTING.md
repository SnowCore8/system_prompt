# 贡献与维护约定

**人类贡献者与维护者的约定**。每次变更先固定对象与验收，再修改、验证、提交与发布，并留下可核验证据。本约定不进入模型上下文；智能体项目指令见 [AGENTS.md](AGENTS.md)，两者分离。

维护者：SnowCore8（仓库所有者）。审查与发布授权见 [GOVERNANCE.md](GOVERNANCE.md)。

## 范围与优先级

- 本文件仅约束本仓库的维护工作；与全局用户约束冲突时，以全局用户约束为准。
- 只修改被请求的内容；仓库为唯一真源，不另建副本。
- 代码注释与文档注释使用中文；第三方引入代码保留其原文注释。
- 开发入口由 `scripts/assemble.sh` 生成到 `.dsh`、`.qoder`、`.qwen`；生成目录不提交，不依赖软链。

## 真源与组装

| 内容 | 真源 | 生成物 |
|---|---|---|
| 全局用户约束 | `rules/global-user-constraints.md` | 三端 `rules/` 入口与包内 `rules/`、`constraints/`；Qoder/Qwen 项目入口前置表头，Qwen `constraints/` 与 DSH `rules/` 无头；表头见 `scripts/rules-front-matter/` |
| skill | `skills/<name>/SKILL.md` 与 `references/` | `.dsh/skills`、`.qoder/skills`、`.qwen/skills`、包内 `skills/` |
| hooks | `shared/scripts/` | Qoder/Qwen 包的 `scripts/` |
| 包清单 | `plugins/qoder/.qoder-plugin/plugin.json`、`plugins/qwen/qwen-extension.json`、根 `package.json`、`npm/{qoder,qwen}/package.json` | 由 `scripts/materialize.sh` 组装的安装包 |

## 仓库结构

| 路径 | 作用 |
|---|---|
| `rules/`、`skills/`、`shared/` | 唯一真源：全局用户约束、15 个编码 skill、hooks |
| `plugins/{qoder,qwen,dsh}` | 三端清单、hooks 与 DSH 提供者 |
| `npm/{qoder,qwen}` | 平台 zip 承载包清单 |
| `scripts/` | 组装、出包、校验、版本同步、基准与 Markdown 校验器 |
| `docs/` | 内容地图、提示词台账与写法、hook 与注入、威胁模型、发布手册 |
| `tests/`、`.github/` | 测试与 CI/Release 工作流 |
| `AGENTS.md`、`CONTRIBUTING.md` | 智能体项目指令与人类贡献约定 |

## 变更流程

| 步骤 | 本仓库动作 | 证据 |
|---|---|---|
| 受理 | 复述变更对象、预期结果、不做什么与停止条件 | 变更说明 |
| 计划 | 固定范围与验收标准，写明受影响的 skill、文档与回滚方式 | 计划或任务清单、验收句 |
| 实施 | 只改真源，小步提交；生成目录由脚本重建 | 源文件 diff、组装结果 |
| 验证 | 运行相关用例，再跑 `scripts/check.sh`，人工核对规则语义 | 校验输出、退出码、核对结论 |
| 提交 | 按主题拆分提交，粘贴真实输出 | 提交消息、PR 记录 |
| 发布 | 按 [docs/release.md](docs/release.md) 走发布流程 | 发布记录、校验和 |

- 不得跳过验证；未运行的验证写“未运行”，不得粘贴未曾见到的输出。
- 交付时先给结论与状态，再给证据。
- **默认按主题拆分提交，无需询问**：一个提交只承载一个主题；同一主题的源码、测试与必要文档同批提交；跨主题改动分开提交；推送仍需明确同意。
- 同一问题连续两次返工未解决时升级：重新评估范围、方案或目标。

## 新增或改名 skill

1. 在 `skills/<name>/` 建立 `SKILL.md` 与 `references/`；frontmatter 的 `name` 必须与目录名一致。
2. 按 [AGENTS.md](AGENTS.md) 的「skill 写法」组织：frontmatter 只留 `name` 与 `description`，正文按 概述 → 何时使用 → 核心规则 → 参考资料 组织，无条文编号、无逐字重复、无历史措辞。
3. 更新 [docs/content-map.md](docs/content-map.md)、[docs/prompt-inventory.md](docs/prompt-inventory.md) 与 README 分组表。
4. 同步计数：`scripts/dist.sh` 与 `tests/dsh/provider.test.mjs` 的数量断言（当前 15）。
5. 运行 `scripts/assemble.sh --check` 校验三端组装；仅在需要三端项目级入口做本地联调时运行 `dev`，联调后清理生成目录；运行 `scripts/materialize.sh <包> <目录>` 验证安装包。
6. 运行 `scripts/check.sh`；涉及分发时按 [docs/release.md](docs/release.md) 出包并核对 zip 内容。

## 文档变更

- 根文档与包 README 属于分发材料：安装命令、包名、路径与平台差异必须与实际清单一致，不得虚构命令或行为。
- **禁止废话文学**：文档不写空话、套话、同义反复与无信息量总结；**删除后不改变理解的内容不得保留**。
- 文档提到的 skill 数量保持 15；全局用户约束上限保持 128 KiB（131,072 字节）。
- 重写规则、skill 或文档时，必须删除被替代的旧规则、旧路径、旧计数与旧示例；**只要已经确定不再使用，即可自行清理，无需逐项确认**；不得让新旧内容并存，历史信息写入 CHANGELOG 或提交消息。
- 每个段落、列表项与引用块各占一行，段内不手工换行；不按字数折行，不拆断行内代码、链接、URL、表格与标识符；标题、表格、代码、HTML 与 frontmatter 保持原结构。
- 相对链接必须指向存在的文件；不使用制表符，文件以单个换行结尾。

## 校验与打包

本地环境需要 `python3`、`node`、`npm` 与 `git`；CI 在 Python 3.12/3.14 与 Node 24 的组合上运行校验。

```bash
python3 -m pip install --require-hashes -r requirements-dev.txt
npm ci
scripts/assemble.sh --check
scripts/check.sh
```

需要 Qoder/Qwen/DSH 项目级入口做本地联调时，运行 `scripts/assemble.sh dev`，并在联调后清理生成目录。

`scripts/check.sh` 覆盖：

- 全局用户约束体积（≤128 KiB）、Markdown 严格校验与 15 个 skill 写法契约。
- hooks/校验器测试、JS lint 与格式（Biome）、JS 覆盖率。
- shellcheck、ruff、依赖审计、Python 覆盖率、JSON 校验与敏感文件检查。
- 零软链、组装与三端包清单及资源一致性。

缺少 `shellcheck` 或 `qoderclicn` 时对应段打印「跳过」；缺少必要工具时脚本直接退出 2。CI 另含 Windows 验证、跨时区可复现构建、hook 冷启动预算与 CodeQL；发布流程带 npm provenance 与构建来源证明，见 [docs/release.md](docs/release.md)。

- 依赖安装：`requirements-dev.txt` 由 `pip-compile --generate-hashes --allow-unsafe` 从 `requirements-dev.in` 生成，用最低支持的 Python 3.12 重新生成；JS 工具链用 `npm ci` 安装。
- 单文件 Markdown 校验：`python3 scripts/mdcheck/check.py --strict <文件>`。
- 单独运行测试：`python3 -B -m unittest discover -s tests/mdcheck -p 'test_*.py'`、`python3 -B -m unittest discover -s tests/skill -p 'test_*.py'`、`npm run --silent check:js`、`npm run --silent coverage:js`。
- 性能预算：`npm run --silent bench:hooks`（hook 冷启动 p95 < 500ms）。
- 包内容核对：`scripts/materialize.sh dsh /tmp/se-dsh`、`scripts/materialize.sh qoder /tmp/se-qoder`、`scripts/materialize.sh qwen /tmp/se-qwen`；Qoder 包再运行 `qoderclicn plugins validate /tmp/se-qoder`。

## 安全与变更

- 漏洞报告与安全责任见 [SECURITY.md](SECURITY.md)；威胁模型见 [docs/threat-model.md](docs/threat-model.md)。
- 可观察变更记录在 [CHANGELOG.md](CHANGELOG.md)。

## 分支与审查

- 分支模型为 trunk-based：单人维护，直接提交 `master`，不强制 PR。
- `.github/CODEOWNERS` 将全部路径指派给仓库所有者；PR 模板要求粘贴 `scripts/check.sh` 的真实输出与退出码。
- 安全、凭据、不可逆操作与发布变更必须取得独立审查；审查结论不得由执行者自批。分支保护与发布授权见 [GOVERNANCE.md](GOVERNANCE.md)。
