# 智能体项目指令

**定位**：本文件是仓库的智能体项目指令，规定仓库事实、真源与入口、编码变更、skill 写法、交互与校验要求；防止智能体混淆插件包与仓库内容、跳过验证或误改真源。

## 适用范围

- 本文件必须只适用于本仓库的智能体工作；全局智能体行为约束由宿主加载，两者冲突时必须以全局智能体行为约束为准。
- 人类的贡献、维护与发布流程必须遵循 [CONTRIBUTING.md](CONTRIBUTING.md)、[GOVERNANCE.md](GOVERNANCE.md) 与 [docs/release.md](docs/release.md)；本文件不得替代这些流程文件。

## 仓库是什么

- 本仓库必须是全局智能体行为约束插件包 **global-agent-behavior-constraints**：一份全局智能体行为约束 + 14 个编码 skill + hooks + scripts + workflows，一套真源，分发到 Qoder 与 DSH 两端。
- 全局智能体行为约束必须是唯一最高准则，见 [rules/global-agent-behavior-constraints.md](rules/global-agent-behavior-constraints.md)：保密、授权、不可逆、诚实与意图五组不变量，加表达与交互规则、编码约束总则与 14 个 skill 索引。
- 编码规则必须由 14 个 skill 唯一管辖；对应需求触发时必须强制加载对应 skill，不得跳过。仓库不得维护编码约束与工程工具之外的内容。
- 两端必须保持一致：同一真源必须经 `scripts/assemble.sh` 与 `scripts/materialize.sh` 分发，以 npm 包发布，带 provenance 与 SBOM，制品必须可复现、可验证。
- 工程标准必须为：校验先行，未经验证不得宣称完成；授权、不可逆、保密与诚实红线必须优先于进度；方案抉择必须按 正确性 → 功能完整 → 可维护性 → 可观测性 → 稳定性 → 性能 → 内存占用 → 兼容性 → 可回滚性 → 功耗 → 安全 依次权衡。
- **skill 与 rules 必须一律使用社区公认 Claude Code skill/rules 写法与统一 spec 体例**：frontmatter 只留 `name` 与 `description`、祈使句或统一情态要点、无条文编号、references 渐进披露，每个规范文档必须包含定位、规范要求与验收；不得引入项目私有编号、七节结构或其他变体。

## 真源与入口

- 唯一真源必须为：全局智能体行为约束 `rules/global-agent-behavior-constraints.md`；14 个编码 skill `skills/<name>/`；hooks `shared/scripts/`；包清单 `plugins/qoder/.qoder-plugin/plugin.json`、根 `package.json` 与 `npm/qoder/package.json`。
- 两端入口必须由 `scripts/assemble.sh` 从 `skills/`、`rules/` 生成：`.dsh/skills`、`.qoder/rules`、`.qoder/skills`；生成目录不得提交，不得手写第二份真源。
- 平台前置表头必须位于 `scripts/rules-front-matter/`：Qoder rules 必须有头；DSH `rules/` 必须为无头正文；源全局智能体行为约束必须保持无头。
- 发布包必须由 `scripts/materialize.sh` 从顶层真源组装；不得依赖或提交软链。
- **严禁将插件包与仓库内容混装，这是底线**：插件包侧（`rules/`、`skills/`、`plugins/`、`npm/`、`shared/`、`locale/`、根 `README.md` 与由 `scripts/materialize.sh` 复制进 DSH 包的 `docs/`）与仓库侧（`AGENTS.md`、`CONTRIBUTING.md`、`GOVERNANCE.md`、`SECURITY.md`、`GLOSSARY.md`、`tests/`、`scripts/`、`.github/`）同一提交必须只承载一侧，跨侧改动必须拆成独立提交；不得把项目规则写进插件包真源，也不得把插件规则写进项目指令。同主题跨侧改动必须拆为插件包侧在前、仓库侧收尾的两个连续提交，验证必须在最后统一执行，不要求中间提交单独通过全套校验，也不得因提交拆分停下询问。

## 编码变更

- 任务范围内工作必须连续执行到交付；只有命中全局智能体行为约束列举的关键决策点才可停下，且必须先完成其余不受阻工作后集中提问，不得只完成一部分就汇报。
- 每个变更必须先固定对象、范围与验收，再修改；计划和验收必须由智能体在任务内确定后立即实施，不得等待用户批准；涉及代码时必须保留基线提交、复现步骤与验证命令。
- 编码规则必须以对应 skill 为准；跨 skill 冲突必须按全局智能体行为约束的效力顺序裁定。
- 修改代码、配置、脚本或 skill 后，必须运行相关构建、测试与静态检查；未运行的验证必须写「未运行」。
- 跨文件、跨阶段或预计超过五步的多步操作必须先列出全部步骤并逐项跟踪，状态必须为未开始、进行中、完成，阻塞项必须保持进行中并标注“[阻塞]”；有专用待办工具时必须使用工具，没有时必须在回复中维护显式清单；清单是跟踪工具，不得作为等待批准的关卡，除关键决策点外必须照计划连续执行，不得以呈示计划或清单结束本轮；单项阻塞不得结束本轮，必须先完成其余未阻塞项再集中报告；最终回复前全部待办项必须已更新，存在未更新项不得交付；不得只在开始或结束时批量更新。
- 未取得用户明确同意的，不得推送、打 tag、发布、写生产数据、轮换凭据或执行其他不可逆操作。

## skill 写法

- 必须始终使用社区公认 Claude Code skill 写法与统一 spec 体例，本节即该写法的落地约定；新写或改写 skill 与 rules 均不得改用其他体例。
- skill 真源必须为 `skills/<name>/SKILL.md` 与其 `references/`；目录名与 frontmatter `name` 必须一致。
- frontmatter 必须只保留 `name` 与 `description`；`description` 必须写明管辖范围与触发条件，包含「当……时必须加载本 skill」，不超过 1024 字符；14 条必须互不相同。
- `SKILL.md` 正文必须按序组织：`# 标题` → 概述 → `## 何时使用` → `## 核心规则`（`###` 主题小节，末尾必须为 `### 验收`）→ `## 工作流程`（可选）→ `## 参考资料`。
- 规则必须一行一条祈使句或统一情态要点，禁止项与失败后果必须用粗体；不得编条文号。
- `references/` 文件必须自包含、无深链，首段必须以 `**定位**：` 开头，末尾必须有 `## 验收`；正文与 references 之间、跨 skill 之间不得有逐字重复段落。
- 不得写历史性措辞（来源、取证日期、版本基线、历史沿革、新旧对照、迁移说明）。
- 仓库必须共 14 个编码 skill。新增或改名 skill 时必须同步 README 分组表、[docs/content-map.md](docs/content-map.md)、[docs/prompt-inventory.md](docs/prompt-inventory.md)、`scripts/dist.sh` 与 `tests/dsh/provider.test.mjs` 的数量断言。

## 与用户交互

- **与用户交互必须是自然语言对话**：对用户的回复必须用完整句子说明结论、依据、下一步与必要证据；不得以模板化清单、报告腔或口号式总结代替对话。清单、表格与代码块必须只在内容确需或用户明确要求时使用。
- 能用一两句话说清的内容不得写成结构化报告。

## 提示词与文档写法

- **禁止废话文学**：不得写空话、套话、同义反复、空洞背景与无信息量总结；**删除后不改变理解的内容不得保留**。该要求必须适用于文档、规则、提交信息与最终回复。
- 每个段落、列表项与引用块必须各占一行，段内不得手工换行；不得按字数折行，不得拆断行内代码、链接、URL、表格与标识符。
- 加粗必须只用于关键结论、禁止项、失败后果与风险；不得整段加粗，不得用加粗强调普通要求。
- 重写或改写规则、skill 与文档时，必须删除被替代的旧内容；**只要已经确定不再使用，即可自行清理，无需逐项确认**；不得让新旧内容并存。
- 说明性文档必须只写当前状态与事实；变更原因必须写入 [CHANGELOG.md](CHANGELOG.md)、提交消息或 PR。

## 约束与文档

- 全局智能体行为约束必须以 UTF-8 字节计保持硬上限 128 KiB（131,072 字节）；超过时必须按主题把细节提取到对应 skill 的 `references/`。
- 文档中的 skill 数量必须保持 14；相对链接必须指向存在的文件。

## 校验与交付

- 写完或改完规则、skill 或文档后，必须核对逻辑、规则与语义：规则不得互相矛盾，触发条件、例外与失败路径必须闭合；核对未通过或未执行的，不得交付。
- 单文件 Markdown 校验必须运行：`python3 scripts/mdcheck/check.py --strict <文件>`。
- 组装校验必须运行：`scripts/assemble.sh --check`；修改 skill 或 rules 后必须运行 `--check`，`dev` 必须仅在需要项目级入口联调时手动运行。
- 相关用例必须运行：`python3 -B -m unittest discover -s tests/mdcheck -p 'test_*.py'`、`npm run --silent check:js`、`npm run --silent coverage:js`、`npm run --silent bench:hooks`。JS 工具链必须先运行 `npm ci`；安装已声明依赖与创建本地验证环境属于任务级预授权，必须直接执行，不得等待批准。
- **默认按主题拆分提交，无需询问**：一个提交必须只承载一个主题；同一主题的源码、测试与必要文档必须同批提交；任务执行中发现的功能缺陷修复必须随本任务同批提交，并在提交说明中写明缺陷与验证；跨主题改动必须分开提交。提交信息必须使用 `type(scope): short description`，空行后必须写明修改原因；不得提交生成目录、缓存、构建产物或调试残留；推送仍需明确同意；跨侧拆分的两个连续提交必须直接完成，不得等待批准。
- 发布、打 tag 与出包必须按 [docs/release.md](docs/release.md) 执行，不得自行发布；发布完成必须以 `release` 工作流成功为准。

## 验收

- 交付前必须确认所有变更遵守全局智能体行为约束与本文件的真源、跨侧提交与校验要求，且未运行项已如实标注「未运行」。
- 交付前必须运行相关测试与 `scripts/check.sh`并通过，提交必须按主题与跨侧边界拆分完成。
- 修改 skill 或 rules 时必须确认 skill 数量为 14、规则字节不超过 131072、`scripts/assemble.sh --check` 通过。
