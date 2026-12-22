# 贡献与维护约定

**定位**：本文件是人类贡献者与维护者的仓库约定，规定变更范围、真源、流程、skill 维护与验证要求；防止人类改动偏离真源、跳过证据或混装包与仓库内容。

## 适用范围

- 本文件必须只约束本仓库的维护工作；与全局智能体行为约束冲突时，必须以全局智能体行为约束为准。
- 本文件不得进入模型上下文；智能体项目指令必须遵循 [AGENTS.md](AGENTS.md)，两者必须保持分离。
- 维护者必须为 SnowCore8（仓库所有者）；审查与发布授权必须遵循 [GOVERNANCE.md](GOVERNANCE.md)。

## 范围与优先级

- 必须只修改被请求的内容；仓库必须是唯一真源，不得另建副本。
- 代码注释与文档注释必须使用中文；第三方引入代码必须保留其原文注释。
- 开发入口必须由 `scripts/assemble.sh` 生成到 `.dsh`、`.qoder`；生成目录不得提交，不得依赖软链。

## 真源与组装

| 内容 | 真源 | 生成物 |
|---|---|---|
| 全局智能体行为约束 | `rules/global-agent-behavior-constraints.md` | 两端入口与包内 `rules/`；Qoder 项目入口前置表头，DSH `rules/` 无头；表头见 `scripts/rules-front-matter/` |
| skill | `skills/<name>/SKILL.md` 与 `references/` | `.dsh/skills`、`.qoder/skills`、包内 `skills/` |
| hooks | `shared/scripts/` | Qoder 包的 `scripts/` |
| 包清单 | `plugins/qoder/.qoder-plugin/plugin.json`、根 `package.json`、`npm/qoder/package.json` | 由 `scripts/materialize.sh` 组装的安装包 |

## 仓库结构

| 路径 | 作用 |
|---|---|
| `rules/`、`skills/`、`shared/` | 唯一真源：全局智能体行为约束、14 个编码 skill、hooks |
| `plugins/{qoder,dsh}` | 两端清单、hooks 与 DSH 提供者 |
| `npm/qoder` | 平台 zip 承载包清单 |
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

- 不得跳过验证；未运行的验证必须写“未运行”，不得粘贴未曾见到的输出。
- 交付时必须先给结论与状态，再给证据。
- **默认按主题拆分提交，无需询问**：一个提交必须只承载一个主题；同一主题的源码、测试与必要文档必须同批提交；跨主题改动必须分开提交；推送仍需明确同意。
- 同一问题连续两次返工未解决时，必须升级：重新评估范围、方案或目标。

## 新增或改名 skill

1. 必须在 `skills/<name>/` 建立 `SKILL.md` 与 `references/`；frontmatter 的 `name` 必须与目录名一致。
2. 必须按 [AGENTS.md](AGENTS.md) 的「skill 写法」组织：frontmatter 只留 `name` 与 `description`，正文按 概述 → 何时使用 → 核心规则（末尾含 `### 验收`）→ 参考资料 组织，references 首段以 `**定位**：` 开头、末尾含 `## 验收`，无条文编号、无逐字重复、无历史措辞。
3. 必须更新 [docs/content-map.md](docs/content-map.md)、[docs/prompt-inventory.md](docs/prompt-inventory.md) 与 README 分组表。
4. 必须同步计数：`scripts/dist.sh` 与 `tests/dsh/provider.test.mjs` 的数量断言（当前必须为 14）。
5. 必须运行 `scripts/assemble.sh --check` 校验两端组装；仅在需要两端项目级入口做本地联调时运行 `dev`，联调后必须清理生成目录；必须运行 `scripts/materialize.sh <包> <目录>` 验证安装包。
6. 必须运行 `scripts/check.sh`；涉及分发时必须按 [docs/release.md](docs/release.md) 出包并核对 zip 内容。

## 文档变更

- 根文档与包 README 属于分发材料：安装命令、包名、路径与平台差异必须与实际清单一致，不得虚构命令或行为。
- **禁止废话文学**：文档不得写空话、套话、同义反复与无信息量总结；**删除后不改变理解的内容不得保留**。
- 文档提到的 skill 数量必须保持 14；全局智能体行为约束上限必须保持 128 KiB（131,072 字节）。
- 重写规则、skill 或文档时，必须删除被替代的旧规则、旧路径、旧计数与旧示例；**只要已经确定不再使用，即可自行清理，无需逐项确认**；不得让新旧内容并存，历史信息必须写入 CHANGELOG 或提交消息。
- 每个段落、列表项与引用块必须各占一行，段内不得手工换行；不得按字数折行，不得拆断行内代码、链接、URL、表格与标识符；标题、表格、代码、HTML 与 frontmatter 必须保持原结构。
- 相对链接必须指向存在的文件；不得使用制表符，文件必须以单个换行结尾。
- 规范文档必须遵循 [docs/prompt-style.md](docs/prompt-style.md) 的 spec 体例，包含 `**定位**：`、适用范围、规范要求与 `## 验收`。

## 校验与打包

本地环境必须需要 `python3`、`node`、`npm` 与 `git`；CI 必须在 Python 3.12/3.14 与 Node 24 的组合上运行校验。

```bash
python3 -m pip install --require-hashes -r requirements-dev.txt
npm ci
scripts/assemble.sh --check
scripts/check.sh
```

需要 Qoder/DSH 项目级入口做本地联调时，必须运行 `scripts/assemble.sh dev`，并在联调后清理生成目录。

`scripts/check.sh` 必须覆盖：

- 必须检查全局智能体行为约束体积（≤128 KiB）、Markdown 严格校验与 14 个 skill 写法契约。
- 必须运行 hooks/校验器测试、JS lint 与格式（Biome）以及 JS 覆盖率检查。
- 必须运行 shellcheck、ruff、依赖审计、Python 覆盖率、JSON 校验与敏感文件检查。
- 必须检查零软链、组装与两端包清单及资源一致性。

缺少 `shellcheck` 或 `qoderclicn` 时对应段必须打印「跳过」；缺少必要工具时脚本必须直接退出 2。CI 必须另含 Windows 验证、跨时区可复现构建、hook 冷启动预算与 CodeQL；发布流程必须带 npm provenance 与构建来源证明，见 [docs/release.md](docs/release.md)。

- 依赖安装必须使用 `requirements-dev.txt`，它由 `pip-compile --generate-hashes --allow-unsafe` 从 `requirements-dev.in` 生成，并必须用最低支持的 Python 3.12 重新生成；JS 工具链必须用 `npm ci` 安装。
- 单文件 Markdown 校验必须运行：`python3 scripts/mdcheck/check.py --strict <文件>`。
- 单独运行测试必须运行：`python3 -B -m unittest discover -s tests/mdcheck -p 'test_*.py'`、`python3 -B -m unittest discover -s tests/skill -p 'test_*.py'`、`npm run --silent check:js`、`npm run --silent coverage:js`。
- 性能预算必须运行：`npm run --silent bench:hooks`（hook 冷启动 p95 必须小于 500ms）。
- 包内容核对必须运行：`scripts/materialize.sh dsh /tmp/global-agent-behavior-constraints-dsh`、`scripts/materialize.sh qoder /tmp/global-agent-behavior-constraints-qoder`；Qoder 包必须再运行 `qoderclicn plugins validate /tmp/global-agent-behavior-constraints-qoder`。

## 安全与变更

- 漏洞报告与安全责任必须遵循 [SECURITY.md](SECURITY.md)；威胁模型必须遵循 [docs/threat-model.md](docs/threat-model.md)。
- 可观察变更必须记录在 [CHANGELOG.md](CHANGELOG.md)。

## 分支与审查

- 分支模型必须为 trunk-based：单人维护，直接提交 `master`，不强制 PR。
- `.github/CODEOWNERS` 必须将全部路径指派给仓库所有者；PR 模板必须要求粘贴 `scripts/check.sh` 的真实输出与退出码。
- 安全、凭据、不可逆操作与发布变更必须取得独立审查；审查结论不得由执行者自批。分支保护与发布授权必须遵循 [GOVERNANCE.md](GOVERNANCE.md)。

## 验收

- 变更交付前必须确认修改只落在真源与必要文档，未改动生成目录，且提交按主题与跨侧边界拆分。
- 交付前必须运行相关测试与 `scripts/check.sh` 并通过，未运行项必须写明「未运行」并粘贴真实输出。
- 新增、改名 skill 时必须确认 14 个计数、内容地图、台账、README 与测试断言已同步；规范文档必须通过 spec 体例契约测试。
