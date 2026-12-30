# 贡献与维护约定

本约定不进入模型上下文；代理项目说明见 [AGENTS.md](AGENTS.md)，两者独立。本约定与宿主加载的代理规则冲突时以代理规则为准。维护者：SnowCore8（仓库所有者）；评审与发布授权按 [GOVERNANCE.md](GOVERNANCE.md)。

## 范围与优先级

- 只修改被请求的内容；仓库是单一事实源，不保留副本。
- 规则、技能、提示词与文档正文统一使用中文；代码标识符、命令、路径与 frontmatter 键名保持原样；第三方引入代码保留原注释。
- 开发入口由 `scripts/assemble.sh` 生成到 `.dsh` 与 `.qoder`；生成目录不提交，不依赖符号链接。

## 事实源与组装

| 内容 | 事实源 | 生成物 |
|---|---|---|
| 数字人规则 | `plugin/` 内的规则文件 | 两端入口与包内 `rules/`；Qoder 项目入口前置头部，DSH `rules/` 无头部；头部见 `scripts/rules-front-matter/` |
| 技能 | `plugin/` 内的技能目录 | `.dsh/skills`、`.qoder/skills`、包内 `skills/` |
| 钩子 | `plugin/` 内的钩子 | 仅 Qoder 包的 `scripts/`（由 `scripts/materialize.sh qoder` 复制） |
| 包清单 | `plugin/` 内 Qoder、DSH 与 npm 载体清单 | 由 `scripts/materialize.sh` 组装的安装包 |

## 仓库结构

| 路径 | 用途 |
|---|---|
| `plugin/` | 插件包事实源：数字人规则、17 个数字人执行技能、4 个技能和提示词工程技能、命令、钩子、两端清单与发布资源 |
| `scripts/` | 组装、打包、校验、版本同步、基准与 Markdown 校验器 |
| `docs/` | 仓库维护文档：内容地图、提示词清单与风格、钩子与注入、威胁模型、发布手册 |
| `tests/`、`.github/` | 测试与 CI/发布工作流 |
| `AGENTS.md`、`CONTRIBUTING.md`、`package.json` | 代理项目说明、人工贡献约定与仓库开发工具链清单 |

## 变更流程

| 步骤 | 本仓库动作 | 证据 |
|---|---|---|
| 接受 | 重述变更对象、期望结果、不做什么与停止条件 | 变更说明 |
| 规划 | 固定范围与验收标准，说明受影响技能、文档与回滚方式 | 计划或任务清单、验收句 |
| 实现 | 只改事实源，小步提交；每个逻辑单元完成并通过相关验证后立即提交；生成目录由脚本重建 | 源文件差异、组装结果 |
| 校验 | 按改动范围运行相关用例；跨模块、共享配置、依赖或构建系统改动或发布前运行 `scripts/check.sh`；人工检查规则语义 | 校验输出、退出码、检查结论 |
| 提交 | 按逻辑单元拆分提交，粘贴真实输出 | 提交信息、PR 记录 |
| 发布 | 遵循 [docs/release.md](docs/release.md) | 发布记录、校验和 |

- 不得跳过校验；未运行的验证写明"未运行"；不得粘贴未亲眼看到的输出。
- 交付先给结论与状态，再给证据。
- **默认按逻辑单元拆分提交，无需许可、不推送**：每个逻辑单元完成并通过相关验证后立即提交，不等用户要求；一个提交只承载一个逻辑单元；同一逻辑单元的源码、测试与必要文档同批提交；不同逻辑单元分别提交；默认不推送，推送需要明确同意。跨侧改动按 AGENTS.md 拆成两个连续提交，插件包侧在前、仓库侧在后。
- 同一问题连续两轮返工仍未解决时升级：重估范围、方法或目标。

## 新增或重命名技能

1. 在 `plugin/` 下创建技能目录，包含 `SKILL.md` 与必要的 `references/`、`scripts/`、`assets/`；frontmatter `name` 与目录名一致。
2. 按 [AGENTS.md](AGENTS.md) 的技能编写章节与 [docs/prompt-style.md](docs/prompt-style.md) 组织：frontmatter 只保留 `name` 与 `description`，正文按输入要求、执行步骤、输出格式、边界与错误处理组织；主文件最多 500 行；详细材料放 `references/`，确定性检查放 `scripts/`，模板放 `assets/`；使用一级相对路径并写明阅读条件。
3. 更新 [docs/content-map.md](docs/content-map.md)、[docs/prompt-inventory.md](docs/prompt-inventory.md) 与 README 分组表。
4. 全仓库搜索旧技能数量（当前 21），同步所有硬编码断言与描述，包括脚本断言、包清单、插件描述、仓库文档与测试；至少检查 `scripts/dist.sh`、`scripts/check.sh`、`scripts/install-local.sh`、`scripts/assemble.sh`、`plugin/` 下的包清单与描述、`README.md`、`docs/threat-model.md`、`SECURITY.md` 与 `tests/dsh/provider.test.mjs`。
5. 运行 `scripts/assemble.sh --check` 校验两端组装；只在需要两端项目级入口做本地集成时运行 `dev`，集成后清理生成目录；运行 `scripts/materialize.sh <package> <directory>` 校验安装包。
6. 运行 `scripts/check.sh`；涉及分发时按 [docs/release.md](docs/release.md) 打包并检查 zip 内容。

## 文档变更

- 根 README 与各包 README 中的安装命令、包名、路径与平台差异必须与实际清单一致；不得编造命令或行为；根 README 不进入发布包。
- **禁止空话写作**：文档不得写空话、套话、同义反复或无信息量总结；**删除后不改变理解的内容不得保留**。
- 文档中的技能数量保持 21；数字人规则上限保持 128 KiB（131,072 字节）。
- 改写规则、技能或文档时删除被替换的旧规则、旧路径、旧数量与旧示例；**确定不再使用的内容可自行清理，无需逐项确认**；不得让新旧内容并存；历史信息写进 CHANGELOG 或提交信息。
- 每段、每个列表项与引用块占一行；段内不手动换行，不按字符数折行；不打断行内代码、链接、URL、表格与标识符；标题、表格、代码、HTML 与 frontmatter 保持原有结构。
- 相对链接指向存在的文件；不使用制表符；文件以单个换行结尾。
- 组件格式遵循 [docs/prompt-style.md](docs/prompt-style.md)；其他文档按读者与目的组织，不套统一模板。

## 校验与打包

本地环境需要 `python3`、`node`、`npm` 与 `git`；CI 在 Python 3.12/3.14 与 Node 24 组合上运行校验。

```bash
python3 -m pip install --require-hashes -r requirements-dev.txt
npm ci
scripts/assemble.sh --check
scripts/check.sh
```

需要在 Qoder/DSH 项目级入口做本地集成时运行 `scripts/assemble.sh dev`，集成后清理生成目录。

`scripts/check.sh` 覆盖：

- 数字人规则大小（≤128 KiB）、严格 Markdown 校验、21 个技能与组件的官方格式契约。
- 钩子/校验器测试、JS lint 与格式（Biome）、JS 覆盖率。
- shellcheck、ruff、依赖审计、Python 覆盖率、JSON 校验与敏感文件检查。
- 零符号链接、组装与两端包清单及资源一致性。

缺少 `shellcheck` 或 `qoderclicn` 时对应章节输出"skipped"；缺少必需工具时脚本直接以 2 退出。CI 还包含 Windows 校验、跨时区可复现构建、钩子冷启动预算与 CodeQL；发布流程附带 npm provenance 与构建来源证明，见 [docs/release.md](docs/release.md)。

- 依赖安装：`requirements-dev.txt` 由 `pip-compile --generate-hashes --allow-unsafe` 从 `requirements-dev.in` 生成，使用最低支持版本 Python 3.12 重新生成；JS 工具链用 `npm ci` 安装。
- 单文件 Markdown 校验：`python3 scripts/mdcheck/check.py --strict <file>`。
- 单独运行测试：`python3 -B -m unittest discover -s tests/mdcheck -p 'test_*.py'`、`python3 -B -m unittest discover -s tests/skill -p 'test_*.py'`、`npm run --silent check:js`、`npm run --silent coverage:js`。
- 性能预算：`npm run --silent bench:hooks`（钩子冷启动 p95 < 500ms）。
- 包内容检查：`scripts/materialize.sh dsh /tmp/digital-human-dsh`、`scripts/materialize.sh qoder /tmp/digital-human-qoder`；Qoder 包额外运行 `qoderclicn plugins validate /tmp/digital-human-qoder`。

## 安全与变更

- 漏洞报告与安全职责见 [SECURITY.md](SECURITY.md)；威胁模型见 [docs/threat-model.md](docs/threat-model.md)。
- 可观察变化记录在 [CHANGELOG.md](CHANGELOG.md)。

## 分支与评审

- 分支模型为主干开发：单人维护，直接提交到 `master`，不强制 PR。
- `.github/CODEOWNERS` 将全部路径分配给仓库所有者；PR 模板要求粘贴 `scripts/check.sh` 的真实输出与退出码。
- 安全、凭据与不可逆操作变更必须获得独立评审；结论不得由执行者自行批准；发布变更授权以维护者明确打标签并推送、且推送前 `scripts/check.sh` 通过为依据；可获得时进行独立评审，不作为发布阻塞门禁。分支保护与发布授权按 [GOVERNANCE.md](GOVERNANCE.md)。
- 交付前确认改动只落在事实源与必要文档，生成目录未变，提交按主题与跨侧边界拆分；跨模块、共享配置、依赖或构建系统变更运行 `scripts/check.sh` 并通过，未运行项写"未运行"并粘贴真实输出。
- 新增或重命名技能时确认 21 个数量、内容地图、提示词清单、README 与测试断言同步；组件通过官方格式契约测试。
