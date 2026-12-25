# 智能体项目指令

本文件是仓库的智能体项目指令，约束本仓库的智能体工作，规定仓库事实、真源与入口、编码变更、skill 写法、交互与校验要求。

本文件只适用于本仓库的智能体工作；全局智能体行为约束由宿主加载，两者冲突时以全局智能体行为约束为准。人类的贡献、维护与发布流程遵循 [CONTRIBUTING.md](CONTRIBUTING.md)、[GOVERNANCE.md](GOVERNANCE.md) 与 [docs/release.md](docs/release.md)，本文件不替代这些流程文件。

## 仓库是什么

- 本仓库是全局智能体行为约束插件包 **global-agent-behavior-constraints**：一份全局智能体行为约束 + 16 个 skill + hooks + scripts，一套真源（位于 `plugin/`），并配套仓库校验与发布工作流 `.github/workflows/`，分发到 Qoder 与 DSH 两端。
- 全局智能体行为约束是项目内的最高行为准则，见 `plugin/` 目录中的规则文件：保密、授权、不可逆、诚实与意图五组不变量，加表达与交互规则、编码约束总则与 16 个 skill 索引；其效力顺序以规则文件为准。
- 编码与 skill 工程规则由 16 个 skill 管辖；对应需求触发时必须加载对应 skill，不得跳过。仓库只维护编码约束与工程工具。
- 两端保持一致：同一真源经 `scripts/assemble.sh` 与 `scripts/materialize.sh` 分发，以 npm 包发布，带 provenance 与 SBOM，制品可复现、可验证。
- 工程标准：校验先行，未经验证不得宣称完成；授权、不可逆、保密与诚实红线优先于进度；方案抉择按 正确性 → 功能完整 → 可维护性 → 可观测性 → 稳定性 → 性能 → 内存占用 → 兼容性 → 可回滚性 → 功耗 → 安全 依次权衡。
- **skill、rules、commands 与插件按 Qoder 官方规范组织**：skill frontmatter 只留 `name` 与 `description`；`description` 写清功能、触发、输入、输出与排除边界，正文按输入要求、执行步骤、输出格式、边界与错误处理组织，详细材料放 `references/`，确定性校验或转换放 `scripts/`，模板放 `assets/`，按条件引用。Qoder rules 加载字段为 `description`、`trigger`、`alwaysApply`、`glob`、`paths`，表头由 `scripts/rules-front-matter/qoder.yml` 组装时前置，源 rules 与 DSH rules 无头；命令 frontmatter 为 `name`、`description`，正文为可复用任务指令。插件清单、README、hooks 与注入提示遵守插件规范；格式依据见 [docs/prompt-style.md](docs/prompt-style.md)。

## 真源与入口

- 唯一真源：插件包侧集中在 `plugin/` 目录，包含全局智能体行为约束、16 个 skill、hooks、两端插件清单与发布资源。
- 两端入口由 `scripts/assemble.sh` 从 `plugin/` 生成：`.dsh/skills`、`.qoder/rules`、`.qoder/skills`；生成目录不提交，不手写第二份真源。
- 平台前置表头位于 `scripts/rules-front-matter/`：Qoder rules 有头；DSH `rules/` 为无头正文；源全局智能体行为约束保持无头。
- 发布包由 `scripts/materialize.sh` 从 `plugin/` 真源组装，不依赖也不提交软链。
- **严禁将插件包与仓库内容混装，这是底线**：插件包侧（`plugin/` 目录整体）与仓库侧（`AGENTS.md`、`CONTRIBUTING.md`、`GOVERNANCE.md`、`SECURITY.md`、`GLOSSARY.md`、`README.md`、`CHANGELOG.md`、`docs/` 维护文档、`tests/`、`scripts/`、`.github/`、`package.json`、`package-lock.json` 与仓库构建配置）不得在同一提交中混装。同一逻辑单元的跨侧改动拆为插件包侧在前、仓库侧收尾的两个连续提交；仓库侧内部同一逻辑单元的源码、测试与必要文档同批提交；相关验证在每个逻辑单元完成时执行，全量校验按改动范围或交付前统一执行，不要求每个中间提交通过全量校验，也不因提交拆分停下询问。不得把项目规则写进插件包真源，也不得把插件规则写进项目指令。

## 编码变更

- 任务范围内工作连续执行到交付；只有命中全局智能体行为约束列举的关键决策点，或因上下文预算耗尽、工具强制超时等可观测平台限制确实无法在本轮完成时才停下，且先完成其余不受阻工作后集中提问，不只完成一部分就汇报。
- 行动中在当前任务或所触及范围内发现影响当前目标或阻塞验证的劣质实现或逻辑单元缺陷（错误逻辑、矛盾规则、失效示例、失真实现等）时，主动修复，无需请求确认，并随本任务验证与提交，在交付中列明缺陷、修复与验证；与当前目标无关的劣质实现不混入本次改动，记录后另开任务或单独提交；触发关键决策点或不可逆操作时按全局智能体行为约束取得同意。
- 每个变更先固定对象、范围与验收，再修改；计划和验收由智能体在任务内确定后立即实施，不等待用户批准；涉及代码时保留基线提交、复现步骤与验证命令。
- 编码规则以对应 skill 为准；跨 skill 冲突按全局智能体行为约束的效力顺序裁定。
- 条件不足时允许留下明显标记（如 `TODO`、`FIXME`），但必须在交付中显式告知位置、原因、影响与消解条件，条件满足后主动消解、补齐实现并补充验证。
- 修改代码、配置、脚本或 skill 后，按改动范围运行相关的构建、测试与静态检查；仅跨模块、共享配置、依赖或构建系统变更，或交付前需要确认整体状态时运行全量 `scripts/check.sh`；未运行的验证写「未运行」。
- 跨文件、跨阶段或预计超过五步的多步操作先列出全部步骤并逐项跟踪，待办状态在进展变化的当步刷新，与实际进展同步，不等到交付前批量补记；状态使用工具支持的未开始、进行中、完成、取消与阻塞，工具缺少某状态时按最接近状态记录并保留标注（阻塞项保持进行中并标注“[阻塞]”）；有专用待办工具时使用工具，没有时在回复中维护显式清单；清单是跟踪工具，不是等待批准的关卡，除关键决策点外照计划连续执行，不得以呈示计划或清单结束本轮；单项阻塞不得结束本轮，先完成其余未阻塞项再集中报告；最终回复前全部待办项已更新，存在未更新项不得交付。
- 未取得用户明确同意，不得推送、打 tag、发布、写生产数据、轮换凭据或执行其他不可逆操作。

## skill 写法

- 始终按 Qoder 国际版 Skill Specification 与 Agent Skills 规范组织 skill，格式依据见 [docs/prompt-style.md](docs/prompt-style.md)；字段对齐官方公开文档，正文按官方推荐结构书写，不套用仓库自定模板。
- skill 真源为 `plugin/` 下的 skill 目录；目录名与 frontmatter `name` 一致。
- skill frontmatter 只保留 `name` 与 `description`；`name` 为 1–64 个小写字母、数字或连字符，与目录名一致；`description` 50–300 字符，写清做什么、触发场景、输入、输出与排除边界，16 条互不相同。平台 rules 文件的表头由 `scripts/rules-front-matter/qoder.yml` 生成，不适用 skill frontmatter 的两字段限制。
- `SKILL.md` 按四段组织：`## 输入要求`、`## 执行步骤`、`## 输出格式`、`## 边界与错误处理`；可保留 `## 参考资料` 写明读取条件；主文件不超过 500 行。
- 详细材料放在 `references/`，确定性校验或转换放 `scripts/`，输出模板放 `assets/`；`SKILL.md` 中以一级相对路径链接并写明读取条件，不复制长规则表、多场景示例或与引用重复的正文，示例使用虚构数据；不写历史性措辞（来源、取证日期、版本基线、历史沿革、新旧对照、迁移说明），迁移与回滚路径写在 CHANGELOG 与发布说明中。
- rules 正文写稳定、具体、可判定的直接指令，红线、例外与证据要求不得弱化；命令正文写审查或执行对象、步骤、输出与边界；插件清单、README、hooks 与代码内嵌提示词按 [docs/prompt-style.md](docs/prompt-style.md) 的插件要求同步，不改变事件、状态与去重逻辑。
- 仓库共 16 个 skill。新增或改名 skill 时同步 README 分组表、[docs/content-map.md](docs/content-map.md) 与 [docs/prompt-inventory.md](docs/prompt-inventory.md)，并全仓检索旧的 skill 数量，更新所有硬编码断言与说明（至少包括 `scripts/dist.sh`、`scripts/check.sh`、`scripts/install-local.sh`、`scripts/assemble.sh`、`plugin/` 下的包清单与说明、`README.md`、`docs/threat-model.md`、`SECURITY.md` 与 `tests/dsh/provider.test.mjs` 等）。

## 与用户交互

- **与用户交互必须是自然语言对话**：用完整句子说明结论、依据、下一步与必要证据；不得以模板化清单、报告腔或口号式总结代替对话。清单、表格与代码块只在内容确需或用户明确要求时使用。
- 能用一两句话说清的内容不写成结构化报告。

## 提示词与文档写法

- **禁止废话文学**：不写空话、套话、同义反复、空洞背景与无信息量总结；**删除后不改变理解的内容不得保留**。该要求适用于文档、规则、提交信息与最终回复。
- 每个段落、列表项与引用块各占一行，段内不手工换行；不按字数折行，不拆断行内代码、链接、URL、表格与标识符。
- 加粗只用于关键结论、禁止项、失败后果与风险；不整段加粗，不用加粗强调普通要求。
- 重写或改写规则、skill 与文档时删除被替代的旧内容；**只要已经确定不再使用，即可自行清理，无需逐项确认**；不得让新旧内容并存。
- 说明性文档只写当前状态与事实；变更原因写入 [CHANGELOG.md](CHANGELOG.md)、提交消息或 PR；发布与迁移步骤按 [docs/release.md](docs/release.md) 保留迁移路径。
- 所有 Markdown 正文用直接说明与直接指令：开头直接说明主题与适用范围，不用 `**定位**：`、成功判据或 `## 验收` 模板；`CHANGELOG.md`、`plugin/` 内的第三方声明与展示文档、`.github/PULL_REQUEST_TEMPLATE.md` 保持各自外部格式。

## 约束与文档

- 全局智能体行为约束以 UTF-8 字节计保持硬上限 128 KiB（131,072 字节）；超过时按主题把细节提取到对应 skill 的 `references/`。
- 文档中的 skill 数量保持 16；根 README 与面向用户的仓库文档只通过 `plugin/` 目录入口引用插件包，不列插件内部路径；维护文档确需定位组件时使用 `plugin/` 内路径并说明其维护用途，不把维护文档放入插件包；相对链接指向存在的文件。组件格式遵循 [docs/prompt-style.md](docs/prompt-style.md) 的官方依据；README、插件与 npm 说明、术语表和派生索引按各自读者书写。

## 校验与交付

- 不敷衍了事、不省略必要步骤、不逃避完整工作量、不半途而废，也不把棘手部分丢回用户；范围内该做完的工作必须做完整并附可复核证据。审查、复核、核对类任务必须覆盖声明的全部对象，**不得以关键词扫描、抽样或脚本结构检查冒充全文核对**；搜索只用于定位，规模过大时分批覆盖，无法覆盖全部时说明未覆盖范围，不得宣称已完成。
- **修改后必须全量回读**：修改规则、skill、插件提示词、元数据或相关文档后，必须完整回读受影响文件及其引用，逐项排查规则丢失、旧约束残留、跨文件矛盾、触发条件与例外未闭合、失败路径缺口与表述漂移；不得以关键词检索、脚本校验或抽样替代完整回读。回读发现的问题修复并重新校验后再交付，回读未完成或未通过的，不得交付。
- 单文件 Markdown 校验：`python3 scripts/mdcheck/check.py --strict <文件>`。
- 组装校验：`scripts/assemble.sh --check`；修改 skill 或 rules 后运行 `--check`，`dev` 仅在需要项目级入口联调时手动运行。
- 相关用例按改动范围选择：规则与 skill 改动运行 `python3 -B -m unittest discover -s tests/skill -p 'test_*.py'` 与 `scripts/assemble.sh --check`，Markdown 校验器改动运行 `tests/mdcheck`，hooks、DSH 提供者或脚本改动运行 `npm run --silent check:js`、对应的 `npm run --silent coverage:js` 或 `npm run --silent bench:hooks`；无需为每次修改重复运行全部用例。JS 工具链先运行 `npm ci`；安装已声明依赖与创建本地验证环境属于任务级预授权，直接执行，不等待批准。
- **默认按逻辑单元拆分提交，无需许可，无需推送**：每个逻辑单元完成并通过相关验证后立即提交，不等用户要求；一个提交只承载一个逻辑单元；同一逻辑单元可以包含完成目标所需的源码、测试与必要文档；任务执行中发现的功能缺陷修复随本任务同批提交，并在提交说明中写明缺陷与验证；不同逻辑单元分开提交。提交信息使用 `type(scope): short description`，空行后写明修改原因，发布提交按 [docs/release.md](docs/release.md) 的格式例外；不提交生成目录、缓存、构建产物或调试残留；默认不推送，推送仍需明确同意；跨侧拆分的两个连续提交直接完成，不等待批准。
- 发布、打 tag 与出包按 [docs/release.md](docs/release.md)，不自行发布；发布完成以 `release` 工作流成功为准。
- 修改 skill 或 rules 后确认 skill 数量为 16、规则字节不超过 131072、`scripts/assemble.sh --check` 通过。
