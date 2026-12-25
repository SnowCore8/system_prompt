# 变更日志

本文件记录本项目的可观察变更，按 [Keep a Changelog 1.1.0](https://keepachangelog.com/zh-CN/1.1.0/) 组织；版本号遵循 [SemVer 2.0.0](https://semver.org/lang/zh-CN/spec/v2.0.0.html)。

## [12.0.0] - 2026-12-25

### 变更（12.0.0）

- skill 全部改为 `user-` 前缀：`prompt-engineering` 拆分为 `user-prompt-creator` 与 `user-prompt-review`，`skill-authoring` 与 `skill-review` 更名为 `user-skill-creator` 与 `user-skill-review`，其余 skill 同步加 `user-` 前缀，skill 总数由 16 增至 17；规则索引、提示词台账、内容地图、README、清单与测试同步更新。
- `user-skill-review` 增加 G1–G5 准入闸门、E0–E3 证据等级、八维评分与准入裁定，输出模板要求逐闸门结论与证据等级。
- Qoder 插件清单增加 `descriptionZh`、`category`、`tags` 与 `logo`，新增包内 `assets/logo.svg`，README 补充安装与卸载命令；组装、出包、校验与测试同步支持 `assets/` 与展示元数据。
- 全仓修复通读发现的问题：统一调试残留、提交拆分、比率命名、429 重试、MCP 示例、文档优先级、命名示例、死锁与生成目录等规则口径；修正示例表头、描述长度口径与多处文案笔误；补齐许可范围与用户级 `AGENTS.md` 去重说明。
- 修复 `scripts/check.sh` 敏感文件正则与文案、`scripts/assemble.sh` 的 17 个 skill 源断言、`scripts/dist.sh` 版本提示、`mdcheck` 同名嵌套标签漏报、`audit-skill.mjs` 行数统计，并补强索引测试、fuzz 静默断言、时区断言与测试收集。
- 发布手册、威胁模型、hook 与注入说明、安全范围与测试同步更新。

### 破坏性变更与迁移（12.0.0）

- skill 调用名与目录全部改为 `user-*`，并拆分或更名原有 skill；依赖旧名称的 `/skill-name`、提示词、索引与自动化必须按新名称同步。插件包名、zip 布局、hook 事件与 `constraints-check` 命令调用名不变。
- Qoder 插件清单新增展示字段，当前 `qoderclicn plugins validate` 会给出与官方 CN 包一致的无害告警；skill 正文与约束语义有修正，依赖旧条款的下游提示词需按新版同步。
- 回滚：回退到 11.2.0 并重新安装对应版本；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：无。

## [11.2.0] - 2026-12-25

### 变更（11.2.0）

- 修正全局行为约束的规则冲突：统一优化类请求判定与示例、将发布目标的部署链限定为非生产环境、划清范围外改动与主动修复边界、限定回滚与重启的环境，并补充占位符、默认不兼容旧版与宿主对齐注入文本约定。
- 修正 skill 与命令提示词：注释规则适配 Python docstring 与中文注释，明确弃用顺序与兼容默认，对齐 skill-authoring 授权边界，补齐占位符默认值与失败路径、角色确认术语、MCP 会话与业务状态边界、测试漏洞修复期限与扫描配置，并消除 prompt-engineering、skill-authoring、skill-review 的描述重叠。
- 同步项目指令与提示词台账中的仓库事实、主动修复边界、文档路径例外与 skill 排除边界。

### 迁移与回滚（11.2.0）

- 迁移：无需修改包名、路径、hook 事件或 skill 数量；规则语义与三个 skill 的描述边界有调整，依赖旧描述或旧冲突口径的下游提示词与索引需按新版同步。
- 回滚：回退到 11.1.2 并重新安装对应版本；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：无。

## [11.1.2] - 2026-12-25

### 修复（11.1.2）

- 修复 `implementation` 与 `debugging` 的触发边界；收窄 `documentation` 对 ADR 页面的职责，将 ADR 决策与模板规则归 `architecture-design`，并同步规则索引、提示词台账与内容地图。
- 提升 skill 纯度：生成代码与第三方代码的编辑、格式化及 lint 排除规则统一归 `code-style`；将 `naming` 的 GitHub 命名细则移入 references，提交类型改用项目占位符；移除 `prompt-engineering` 示例中的仓库专用工具名。
- 扩展 `skill-review` 审计脚本：增加根目录白名单、空目录、references 相对链接与 Markdown TODO/FIXME 检查；缺少参数时改为向 stderr 输出用法，并补充回归测试。
- 修正 `implementation` 的异味示例证据与 `testing-quality` 的重复引用。

### 迁移与回滚（11.1.2）

- 迁移：无需修改包名、路径、hook 事件或 skill 数量；依赖 skill 描述、提交类型清单或审计脚本旧行为的下游索引与自动化按新版同步。
- 回滚：回退到 11.1.1 并重新安装对应版本；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：无。

## [11.1.1] - 2026-12-25

### 修复（11.1.1）

- 收纯 `skill-authoring` 与 `skill-review`：移除插件清单、hooks/rules/commands 集成、派生计数与仓库命令引用，使其只覆盖 skill 包本身；审计脚本改为通用 skill 目录检查。
- 同步规则索引、内容地图与提示词台账中的职责与触发摘要。

### 迁移与回滚（11.1.1）

- 迁移：无需修改包名、路径、hook 事件或 skill 数量；依赖这两个 skill 旧描述的索引按新版同步。
- 回滚：回退到 11.1.0 并重新安装对应版本；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：无。

## [11.1.0] - 2026-12-25

### 变更（11.1.0）

- 新增 `skill-authoring` 与 `skill-review` 两个 skill，覆盖 skill 形态、触发边界、渐进披露、证据与审查级别、插件集成和确定性结构审计；skill 总数由 14 增至 16。
- 14 个既有 skill 按 Qoder 国际版官方写法重写：`description` 覆盖触发、输入、输出与排除边界，正文统一为输入要求、执行步骤、输出格式、边界与错误处理，长规则保留在 references。
- 重写全局行为约束的组件规范段、约束审查命令、hooks 提醒、Qoder/DSH 插件清单、locale 与 README；补齐 Qoder 插件前置条件、启用与限制说明，固定提醒文本同步 Qoder 与 DSH。
- 仓库规则新增修改后全量回读要求；组件规范、触发索引、内容地图、测试与插件元数据同步为 16 个 skill，并支持 skill 内 scripts/assets 一级相对路径。

### 破坏性变更与迁移（11.1.0）

- 无破坏性变更。skill 数量增加两个，`description` 与正文结构变化可能使依赖旧描述或旧章节名的下游提示词与索引需要同步；包名、zip 布局、hook 事件与插件命令调用名不变。
- 回滚：回退到 11.0.0 并重新安装对应版本；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：无。

## [11.0.0] - 2026-12-25

### 变更（11.0.0）

- 仓库目录隔离：插件侧真源、清单、资源与展示文档移入 `plugin/`，仓库侧文档、测试、脚本、CI 与私有工具链留在根目录；`docs/` 不再进入插件包，`plugin/docs/` 仅保留展示文档；发布清单拆分为 `plugin/package.json` 与根私有 `package.json`，版本同步覆盖五个文件。
- 三类组件按官方公开文档重写：rules、commands 与 skills 的元数据字段对齐 Qoder 与 Agent Skills 规范；删除仓库自定的定位、核心规则、验收与不确定性处理模板，skill 正文改为用途、指令、示例与边界情况，references 改为一级相对链接；Qoder rules 表头移除未定义的 `name`，命令移除 Claude Code 的 `argument-hint`。
- 全仓 Markdown 正文统一为直接说明与直接指令；`docs/prompt-style.md` 改为官方组件格式说明，测试契约改为官方字段、行数上限、一级链接与旧模板清理，并覆盖全仓 Markdown。
- 双向文档引用清理：插件包内文档、许可证与第三方声明不再引用仓库侧文件与脚本；仓库侧文档只经 `plugin/` 目录入口说明插件包；构建、测试与 CI 必需路径保持不变。
- 行为约束更新：提交默认按逻辑单元拆分提交、无需许可、默认不推送；同步修正许可证范围、第三方依赖版本与仓库规则表述。

### 破坏性变更与迁移（11.0.0）

- 仓库目录结构重组：插件侧真源迁入 `plugin/`，仓库根仅保留维护文档、测试、脚本与工具链；依赖旧根路径（`rules/`、`skills/`、`shared/`、`plugins/`、`npm/`、`locale/`、`docs/DETAIL*.md`）的脚本、引用与派生文档必须改用 `plugin/` 路径。包名、zip 布局、hook 事件与 14 个 skill 数量不变。
- 组件正文体例与字段变更：`SKILL.md` 与 references 不再包含定位、核心规则、验收与不确定性处理模板；命令 frontmatter 不再包含 `argument-hint`；Qoder rules 表头不再包含 `name`。依赖旧章节名或字段的下游提示词与校验需同步。
- 回滚：回退到 10.4.0 并重新安装对应版本；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：无。

## [10.4.0] - 2026-12-25

### 变更（10.4.0）

- 明确禁止偷懒的具体做法：不敷衍了事、不省略必要步骤、不逃避完整工作量、不半途而废，不把棘手部分丢回用户；范围内工作做完整并附可复核证据。

### 迁移与回滚（10.4.0）

- 迁移：无需更改包名、路径、hook 事件或 skill 数量；升级后审查、核对类任务按更具体的禁止偷懒要求执行。
- 回滚：回退到 10.3.0 并重新安装对应版本；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：无。

## [10.3.0] - 2026-12-25

### 变更（10.3.0）

- 按提示词质量要求重构全局智能体行为约束、14 个编码 skill 与全部 references：定位写明读者、失败后果与成功判据；核心规则声明硬约束与软偏好标记；每个 SKILL.md 增加示例与不确定性处理；补齐工作流程与占位符参数；规则去重并补关键判定示例；移除跨 skill 逐字重复检查。
- 新增主动修复规则：行动中在当前任务或所触及范围内发现劣质实现或逻辑单元缺陷时主动修复、无需请求确认，随任务验证与提交。
- 新增禁止偷懒规则：审查、核对、复核类任务必须覆盖声明的全部对象，不得以关键词扫描、抽样或脚本结构检查冒充全文核对。
- 新增 skill 契约校验：定位须含「面向」读者与成功判据，核心规则须声明硬约束与软偏好、含示例与不确定性处理且位于验收之前。

### 迁移与回滚（10.3.0）

- 迁移：无需更改包名、路径、hook 事件或 skill 数量；所有 skill 新增工作流程、示例与不确定性处理章节，依赖旧版 skill 结构的项目指令或派生提示词需同步；审查、核对类任务须覆盖声明的全部对象。
- 回滚：回退到 10.2.0 并重新安装对应版本；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：无。

## [10.2.0] - 2026-12-24

### 变更（10.2.0）

- 删除全局智能体行为约束「诚实与报告」中的动作前说明条目：工具调用前不再要求先用一句话说明要做什么。

### 迁移与回滚（10.2.0）

- 迁移：无需更改包名、路径、hook 事件或 skill 数量；升级后不再要求工具调用前先说明动作。
- 回滚：回退到 10.1.0 并重新安装对应版本；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：无。

## [10.1.0] - 2026-12-24

### 变更（10.1.0）

- 取消 DSH bundle 的 `engines.dsh` 版本限制：移除根 `package.json` 与 `package-lock.json` 中的 `engines.dsh`，`scripts/check.sh` 不再要求该字段，`tests/dsh/metadata.test.mjs` 改为断言不存在 DSH 版本限制，README 与 DSH 插件 README 删除版本范围说明。

### 迁移与回滚（10.1.0）

- 迁移：无需更改包名、路径、hook 事件或 skill 数量；此前受 `engines.dsh` 版本范围限制的 DSH 版本可直接安装本版本。
- 回滚：回退到 10.0.0 并重新安装对应版本；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：无。

## [10.0.0] - 2026-12-24

### 破坏性变更（10.0.0）

- 规则与 skill 语义调整：默认按逻辑单元即时提交，无需用户要求；测试豁免、关键决策点、停问条件与待办状态口径调整；移除或条件化了依赖不存在设施、特定平台、固定工具与强制负责人/工单的条款；调试 skill 的修复规则由最小修复改为完整修复并重命名 reference。受影响：依赖旧停问/提交/最小修复口径，或依赖旧强制平台与设施条款的项目指令、提示词与审查脚本。

### 迁移与回滚（10.0.0）

- 迁移：包名、路径、hook 事件与 14 个 skill 数量不变；需要维持原“不自动提交”或旧最小修复/停问口径的项目，在项目指令或用户偏好中显式申明；引用 `minimal-fix` 的提示词、脚本或文档改为 `complete-fix`。
- 回滚：回退到 9.1.0 并重新安装对应版本；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：无。

### 变更（10.0.0）

- 全局规则移除本仓库维护性校验与仓库专属路径，新增设施缺口、存量边界、按改动范围验证、禁止氛围式编程与最小实现、替换彻底、移植保真、测试有效与未就绪标记规则；待办状态要求在进展变化的当步刷新。
- 14 个 skill 与 references 移除依赖不存在设施、特定平台或不可满足绝对要求的条款，补充无意义测试、完整修复、移植对照与显式标记承诺；调试 skill 的 `minimal-fix` 引用改为 `complete-fix`。
- hooks 与 DSH 提醒文案补充平台限制例外；AGENTS 与 `CONTRIBUTING` 改为按改动范围验证，条件不足时允许显式标记并在条件满足后消解。

### 修复（10.0.0）

- 修正全局规则误带源仓库校验命令、固定工具与检查器、GitHub 专属路径、强制负责人或工单、无条件保持旧版兼容等不切实际的要求。
- 修正审查发现的语义冲突：关键决策点覆盖计划级确认、测试豁免、无法消解歧义与对象不明；意图分类改为请求类型匹配加补充规则；移除默认兼容双轨与覆盖率门槛；统一 skill 与 references 的授权、命名、依赖、MCP 传输、性能与验收口径；同步派生索引与跨侧文件边界。
- 全局规则与实现 skill 新增默认即时提交要求：每个逻辑单元完成并通过相关验证后立即提交，无需用户要求；补充先读代码与验证假设、错误处理与必要文档、依赖特性对照、清理配置与测试、未就绪标记主动消解与补齐；待办允许并行并即时刷新。
- 再修完整变更审查发现：恢复任务范围内本地可逆写的默认放行，统一测试豁免与负责人条件，收紧停问条件和待办状态词，修正意图分类补充规则与规则内平台路径；同步 API、架构、注释、命名、测试、性能、文档与提示词的口径、验收和引用，更新 hook 提醒与派生索引。

## [9.1.0] - 2026-12-22

### 变更（9.1.0）

- 规则、14 个编码 skill 与 references 统一 spec 体例：规范文档增加定位、适用范围与验收，`SKILL.md` 核心规则末尾增加 `### 验收`，references 增加 `## 验收`；规则与 skill 的语义、强度、例外与阈值以 9.0.0 为基线校正。
- 新增 `tests/skill/test_spec_style.py` 校验规范文档定位、验收末尾位置、无条文编号与 references 覆盖；`tests/skill/test_skills_meta.py` 继续约束 frontmatter、节序、字节上限与去重。
- README、插件与 npm 说明、仓库文档与 locale 按实际实现修正事实与体例；Qoder 插件描述改用 Qoder IDE 术语，DSH 去重说明补充 BOM、换行与首尾空白规范化，engines 与 `npm/qoder` 包内容表述对齐清单。

### 修复（9.1.0）

- 修正 9.0.0 后文档漂移：frontmatter 字段与 1024 字节口径、仅 Qoder 包复制 `shared/scripts/`、发布授权与 `release` 工作流关系、SECURITY 与 GOVERNANCE 的时限和审查/分支流程、威胁模型 T7/T8 与注入文档、`npm/qoder` 包内容、DSH README 关闭行为与 engines。
- 恢复 spec 化过程中误改的规则与 skill 语义：建议与默认不升格为必须，恢复 debugging 例外与根因修复边界，恢复 naming 与 documentation 等原强度以及三处同 skill references 引用。

### 迁移与回滚（9.1.0）

- 迁移：无，插件名、包名、hook 事件、提醒文案与 skill 数量保持 9.0.0 兼容；升级后按新的定位与验收文本阅读。
- 回滚：回退到 9.0.0；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：无。

## [9.0.0] - 2026-12-20

### 破坏性变更（9.0.0）

- 插件全量更名为「全局智能体行为约束」：Qoder 插件名改为 `global-agent-behavior-constraints`，DSH bundle 与 Qoder npm 包改为 `@snowcore8/global-agent-behavior-constraints-dsh` 与 `@snowcore8/global-agent-behavior-constraints-qoder`，制品前缀改为 `global-agent-behavior-constraints-<包名>-<版本>`；DSH 提供者、section 与 reminder id，Qoder 安装缓存与插件 id，locale 标题、展示 SVG、README 与安装脚本同步更名。受影响：安装旧 `se-governance` 插件、引用旧 npm 包与旧制品文件名或自定义 DSH 配置 id 的使用方。
- 规则文件与术语更名：`rules/global-user-constraints.md` 改为 `rules/global-agent-behavior-constraints.md`，Qoder 表头 `name` 改为 `global-agent-behavior-constraints`，规则正文、skills、locale、hook 提醒与仓库文档中的「全局用户约束」改为「全局智能体行为约束」，英文提醒改为 `global agent behavior constraints`。
- 规则语义不兼容调整：新增完成不变量与一次性集中提问；收窄关键决策点与歧义确认；依赖安装、新增必要模块与工作区验证环境纳入任务级预授权；范围外问题与障碍报告不再中断任务；skills 中无法复现、仅修症状、无测试覆盖区域与规则冲突等条款改为记录、披露或按更严格方案继续执行。受影响：依赖旧停问口径或旧任务级审批边界的提示词、项目指令与审查脚本。

### 迁移与回滚（9.0.0）

- 迁移：卸载旧 `se-governance@local` 插件并安装新 `global-agent-behavior-constraints@local`；安装命令、npm 包名、制品 URL、DSH bundle 名与配置 id 按新标识替换；脚本、提示词或项目指令中引用旧规则文件名与旧术语的同步改写；需要保留旧停问口径的项目在项目指令或用户偏好中显式申明。
- 回滚：回退到 8.0.0 并重新安装旧 `se-governance@local` 插件；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：旧 npm 包 `@snowcore8/se-dsh` 与 `@snowcore8/se-qoder` 保留在 registry 但不再更新。

### 变更（9.0.0）

- 全局规则、14 个编码 skill、AGENTS.md、hook 提醒与文档同步完成不变量与停问规则调整，保留保密红线、受保护文件、不可逆操作、批量删除、降低验收标准与测试豁免等合理停下条件。
- 测试新增 Qoder 插件清单名称与展示名断言，并同步 hooks 与 DSH provider 的 reminder 预期；本地安装脚本、发布脚本与 CI 工作流统一使用新插件标识与制品前缀。

## [8.0.0] - 2026-12-19

### 破坏性变更（8.0.0）

- 移除 `security-compliance` 编码 skill：删除其 `SKILL.md` 与 6 个 references，编码 skill 总数由 15 降为 14；对象级授权、漏洞严重程度评定、工作流最小权限与机密处理规则并入 `api-data`、`code-style`、`comments`、`debugging`、`documentation`、`mcp-engineering`、`testing-quality` 与全局用户约束。受影响：按名称触发 `security-compliance` 或在项目指令、提示词与脚本中引用它的使用方。
- 移除 Qwen Code 支持：删除 Qwen 插件、npm 承载包、构建与发布清单、文档与测试，只保留 Qoder 与 DSH 两端。受影响：安装 Qwen Code 扩展的使用方，继续使用旧版或迁移到 Qoder 或 DSH。

### 迁移与回滚（8.0.0）

- 迁移：安全合规类需求改由全局用户约束与上述 skill 中对应规则承担；项目指令、提示词与脚本中对 `security-compliance` 的引用按该归属改写。Qwen Code 使用方停留在 7.0.0 或迁移到 Qoder 或 DSH 安装。
- 回滚：回退到 7.0.0；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：无。

### 变更（8.0.0）

- 全局用户约束的 skill 索引、两端 README、locale、包清单与描述、仓库文档、术语表与安全策略同步为 14 个编码 skill 与 Qoder、DSH 两端。
- `scripts/assemble.sh`、`scripts/check.sh`、`scripts/dist.sh`、`scripts/install-local.sh`、`scripts/materialize.sh` 与 DSH 提供者测试的数量断言和校验路径同步为 14 个 skill 与两端版本清单。

## [7.0.0] - 2026-12-14

### 破坏性变更（7.0.0）

- 全局用户约束改为任务范围与工作区内默认放行：仅六类关键决策点需用户允许；任务级预授权按请求目标而非文件是否被点名界定范围。
- 失败判定分级：仅违反保密、授权、不可逆或诚实红线且未意识到或未修正才判任务失败，流程、措辞与记录偏差属于可修正缺陷；hooks 提醒同步改为红线违规未修正才失败。
- 待办清单只使用未开始、进行中、完成三态，同一时刻保留一项进行中，阻塞项保持进行中并标注“[阻塞]”；新增、删除项或重排用整表替换。
- 意图处理新增「专业补全」与「补全披露」；不得猜测意图只针对会改变对象、范围或不可逆后果的歧义；评价性词语按领域标准补全目标与验收口径后直接实施。

### 迁移与回滚（7.0.0）

- 迁移：升级后按新的授权与失败口径执行；需要逐步请示的项目，在项目指令文件或用户偏好中显式申明。提醒文案随 hook 自动生效，调用方无需改动。
- 回滚：回退到 6.2.0；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：无。

### 变更（7.0.0）

- 全局用户约束新增默认自主推进、关键决策点、专业补全、根治修复、先归因再回退、skill 始终加载、优化微弱正向收益可保留与边界场景无基准例外等条款，并同步术语与红线定义。
- 15 个编码 skill 与 `constraints-check` 按真实编码场景调整死板条款并修正内部矛盾，包括复用与自研、配置默认值、表驱动断言、阈值纠错、单人审批、迁移回填、调试复现与二分、回滚归因、文档模板与披露时限。
- 任务执行中发现且影响目标的功能缺陷可随本任务同批提交；hooks 提醒区分红线与可修正偏差；三端 README、hooks 文档、locale 体积说明与测试断言同步。

## [6.2.0] - 2026-12-13

### 变更（6.2.0）

- 全局用户约束新增「表达与交互」节：禁止废话文学；与用户交互使用自然语言对话，清单、表格与代码块仅在内容确需或用户明确要求时使用。
- 15 个编码 skill 的概述改为说明所防止的具体失败后果；删除 `code-style`、`comments`、`concurrency`、`debugging` 中与概述重复的管辖陈述。
- `documentation` 与 `prompt-engineering` skill、交付响应写法与 `constraints-check` 同步表达与交互规则。
- README、术语表、内容地图与提示词写法同步「表达与交互」规则域；新增概述契约测试，禁止概述复述管辖范围、description 或正文行。

### 迁移与回滚（6.2.0）

- 迁移：无，插件行为与 6.1.1 兼容；新增表达规则自本版本生效。
- 回滚：回退到 6.1.1；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：无。

## [6.1.1] - 2026-12-13

### 变更（6.1.1）

- 15 个 SKILL.md 的开头、边界与效力模板精简；references 与全局用户约束的简介清理元话，编码规则语义不变。
- 根 README 与 Qoder、Qwen、DSH 插件 README 移除开发、CI、测试、目录与治理内容；插件简介只保留组成、安装、注入行为、安装后确认与许可，仓库维护内容集中到 `CONTRIBUTING.md`。
- `AGENTS.md` 增加“插件包与仓库内容不得混装”的底线规则：同一提交只承载插件包侧或仓库侧，根 `README.md` 归入插件包侧。
- 发布手册改为版本清单提交 `release: <version>` 与 CHANGELOG 提交 `docs(changelog): <version>` 分开，满足单侧提交约束。

### 迁移与回滚（6.1.1）

- 迁移：无，插件行为与 6.1.0 一致。
- 回滚：回退到 6.1.0；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：无。

## [6.1.0] - 2026-12-13

### 变更（6.1.0）

- `prompt-engineering` 的注入防线对照 OWASP Top 10 for LLM Applications 2026，至少覆盖 LLM01 提示注入；操作规则保持显式。
- 升级开发依赖 `@biomejs/biome` 到 2.6.10，并同步 `biome.json` 的 schema。
- 组装校验默认改用 `scripts/assemble.sh --check`；`dev` 仅在需要三端项目级入口联调时手动运行。
- `GOVERNANCE.md` 明确单人维护下的发布授权：以维护者显式 tag 推送与全量校验为准，独立审查不作为发布阻塞门禁；安全、凭据与不可逆操作仍按独立审查处理。
- 删除“同一事实只在一处定义”的总则：移除共享事实单一管辖、跨位置不复制与相关术语；各 skill 内按主题的引用与不复制规则保留。
- 待办清单规则改为工具无关：有专用待办工具时使用工具，没有时维护显式清单。
- 新增派生索引测试：`prompt-inventory.md` 与 `content-map.md` 必须列出全部 skill。
- DSH bundle 支持 DSH 0.3：`engines.dsh` 扩展为 `^0.2.3-alpha.3 || ^0.3.0-alpha.1`，覆盖 0.2.3+ 与 0.3.0 预发布/正式版；0.3 的两项不兼容改动不涉及本 bundle 使用的 API。

### 修复（6.1.0）

- 升级开发依赖 `cross-spawn` 到 7.1.2，修复其 Windows 命令注入的 critical/high 告警；发布制品不含第三方运行时依赖。
- 通过 npm overrides 固定 `glob` 14.0.6 与 `minimatch` 11.0.12，清除剩余 moderate 告警；`npm audit` 归零。
- 修正发布手册：`release` environment 当前无保护规则，tag 推送直接发布；恢复审批门禁需配置 required reviewers 并在工作流声明 environment。

### 迁移与回滚（6.1.0）

- 迁移：本版本与 6.0.0 兼容，无迁移步骤。
- 回滚：回退到 6.0.0；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：DSH 0.3 仅完成静态兼容核对，建议安装后冒烟验证约束、skill 与提醒。

## [6.0.0] - 2026-12-13

### 破坏性变更（6.0.0）

- `api-data` 的 HTTP 错误信封改为 RFC 9457 Problem Details（`application/problem+json`）：错误码与 `details` 作为扩展成员，`title` 与 `detail` 承担安全说明；消费方需按新信封解析。
- 发布 SBOM 由 SPDX 2.3 升级为 SPDX 3.0.1 JSON-LD；读取 SBOM 的下游工具需支持 3.0。
- `mcp-engineering` 迁移到 MCP specification 2026-07-28：Streamable HTTP 改为无状态，移除会话标识与协议级初始化握手；请求在 `_meta` 中携带协议版本与客户端能力，跨调用状态使用显式句柄。

### 迁移与回滚（6.0.0）

- 迁移：按破坏性变更逐项更新调用方；`api-data` 错误信封改用 RFC 9457，SBOM 读取方支持 SPDX 3.0.1，MCP 服务器改用无状态 Streamable HTTP。
- 回滚：回退到 5.0.1；已发布版本不复用版本号，修复以新的 patch 版本发布。
- 已知问题：无。

### 变更（6.0.0）

- 15 个编码 skill 的规则改为点名稳定外部标准并锁定版本，覆盖 SemVer 2.0.0、Conventional Commits 1.0.0、Keep a Changelog 1.1.0、RFC 9110/7386/6902、RFC 9745/8594、JSON Schema 2020-12、SARIF 2.1.0、OWASP Top 10:2025、SLSA 1.1、SPDX 3.0.1、CycloneDX 1.7、CSAF 2.0、ISO/IEC 29147:2018/30111:2019、STRIDE、Diátaxis、MADR 4.0.0、Fowler《重构》第 2 版与各语言官方风格指南；触发条件、例外与证据要求保持显式。
- 受控提交类型补齐 `build`、`ci`、`style`、`revert` 与 `release`，与仓库历史及发布流程一致。
- `Idempotency-Key` 标注 IETF 草案 `draft-ietf-httpapi-idempotency-key-header`，不锁版本；作用域与语义仍由 `api-data` 定义。
- Release 说明改由 `CHANGELOG.md` 的对应版本节生成；版本节缺失或为空时 `release` 工作流在 npm 发布前失败。
- `security-compliance` 点名 OWASP ASVS 5.0：验证基线采用 L2，受监管或高价值系统升级到 L3，L1 仅作最低门槛。

## [5.0.1] - 2026-12-09

### 修复（5.0.1）

- Qoder 插件保留插件 rules 组件（Qoder IDE 作为 Rules 组件加载）；Qoder CLI 不加载该组件，全局用户约束全文改由 `SessionStart` hook 读取包内 `rules/global-user-constraints.md` 并注入（会话上下文，仅 CLI 环境即 `QODER_CLI`/`QODERCN_CLI` 标记存在时，IDE 不重复注入），`UserPromptSubmit`、`PreToolUse`、`SubagentStart` 继续注入固定提醒。

## [5.0.0] - 2026-12-09

### 破坏性变更（5.0.0）

- 15 个编码 skill 与全局用户约束按社区公认 Claude Code skill/rules 写法全量重写：frontmatter 只留 `name` 与 `description`，description 统一为「当……时必须加载本 skill」；正文改为概述、何时使用、核心规则、参考资料结构，删除条文编号、七节契约、维度索引与 `argument-hint`。
- 全局用户约束改为主题小节加祈使句要点；效力顺序改为 宿主系统消息 > 法律 > 本文件 > 用户明确表达的偏好 > 已加载 skill > 项目指令文件与项目约定 > 工具输出；新增「违规必须意识到并修正正确，否则任务失败」与「15 个 skill 为需求触发的强制加载刚需」。
- 编码方案抉择排序定为 正确性 → 功能完整 → 可维护性 → 可观测性 → 稳定性 → 性能 → 内存占用 → 兼容性 → 可回滚性 → 功耗 → 安全；授权、不可逆与保密红线不参与权衡。
- 兼容性约束默认不对旧版保持兼容：破坏性变更直接实施，仅明确要求兼容旧版时才提供增量路径、迁移窗口与弃用声明。
- 契约测试改为断言新写法；删除条文编号测试；hooks 提醒文案改为「违规必须意识到并修正，否则任务失败」。

### 修复（5.0.0）

- 全局用户约束移除仓库维护性条目（128 KiB 上限移至仓库侧文档与 `scripts/check.sh`）；清理历史性措辞与旧代包叙述。

## [4.0.6] - 2026-12-08

### 修复（4.0.6）

- 移除 workflow 中的 `environment: release` 以避免审批阻塞导致工作流长期卡在 queued。

## [4.0.5] - 2026-12-08

### 修复（4.0.5）

- 修正 DSH 安装命令格式：正确命令是 `pnpm dsh plugin --profile web add @snowcore8/se-dsh@<version>`，不是 `dsh plugin --profile PROFILE add ...`。

## [4.0.4] - 2026-12-08

### 修复（4.0.4）

- 修正 DSH 安装文档：`dsh plugin add` 只把包拉进 profile 的 node_modules，不会注册 bundle。正确的安装方式是在 DSH 的 **Plugins** 页搜索并安装，或使用 `plugin_manager install_bundle` 工具。

## [4.0.3] - 2026-12-08

### 修复（4.0.3）

- 移除 npm 发布后的即时 `npm view` 校验：registry 索引传播延迟会让已成功的发布被判失败；发布成功以 `npm publish` 退出码为准。
- 4.0.2 的 npm 发布与 GitHub Release 状态以 registry 为准；4.0.3 重新发布。

## [4.0.2] - 2026-12-08

### 修复（4.0.2）

- release 工作流改为按 `github.sha` 检出，避免 `actions/checkout` 把注释 tag 改写为轻量 tag；`dist.sh` 回查远端 tag 对象类型。
- 4.0.0/4.0.1 的 `release` 工作流均未发布 npm 包或 GitHub Release；4.0.2 重新发布。

## [4.0.1] - 2026-12-08

### 修复（4.0.1）

- 修复 `scripts/assemble.sh`、`scripts/materialize.sh`、`scripts/dist.sh` 的根目录校验写法，避免 shellcheck SC2015 阻断发布工作流。
- 4.0.0 tag 的 `release` 工作流在“全量校验”失败，未发布 npm 包或 GitHub Release；4.0.1 重新发布。

## [4.0.0] - 2026-12-08

### 破坏性变更（4.0.0）

- 删除生命周期、需求计划、协作审查、发布运维四个管理 skill，仓库收敛为全局用户约束 + 15 个编码 skill；引用旧 skill 的项目需迁移到自有流程或对应编码 skill。
- 全局用户约束重写为五组不变量与 COD-1–COD-5；违反任何条款一律任务失败，新增待办清单四态与交付门禁。
- Qoder CLI 1.1.99 忽略插件清单的 `rules` 字段，该版本只获得提醒与时间；完整约束需 Qoder IDE 或升级 CLI。

### 新增（4.0.0）

- 新增单行段落规则：每个段落、列表项、条文款与引用块各占一行，段内不手工换行，不设单行字数限制。
- 仓库规则新增：重写或改写规则、skill 与文档时，必须删除被替代的过时内容，不得让新旧内容并存。
- 新增 COD-5：超过三步的操作必须使用待办清单，按未开始、进行中、阻塞、完成四态逐项更新；最终回复前必须确认全部待办项已更新，存在未更新项不得交付；禁止只在开始或结束时批量更新，未建立或未逐项更新按失败处理。
- 全项目审查新增 COD-5：超过三步的操作必须使用待办清单，按四态逐项更新；工具无阻塞态时用进行中加“[阻塞]”标注；禁止只在开始或结束时批量更新。

### 变更（4.0.0）

- 全局用户约束重写：保留 SEC/AUT/IRR/HON/INT 与新增 COD-1–COD-5，移除阶段、门禁、风险、角色、工件、度量与组合。
- 更新组装、出包、DSH 提供者与文档中的 skill 数量断言为 15。
- 重写 15 个编码 skill 的摘要与导语，description 统一为“当……时，必须加载本 skill”。
- 全仓 Markdown 按需加粗：关键结论、禁止项、失败后果与风险各标一处；不整段、不连续加粗，图片型 DETAIL 行保持原样。
- 提醒句补充：`Never violate **global user constraints**. Any violation is a task failure.`；Qoder/Qwen/DSH hooks、文档与测试同步。
- 全局用户约束改为违反任何条款即任务失败，不再只限“必须、禁止、不得”条款；红线覆盖全部条款与明确例外。

### 移除（4.0.0）

- 删除各 skill 的生命周期定位、门禁证据、阶段/门禁/风险级别标记与实践审查引用；核心规则节改为「编码约束」。
- 清理过时的产品命名、提示词台账来源说明与旧忽略规则。
- 移除 Markdown 200 字符行宽限制与 `MD-LINE-LEN` 校验；Ruff 忽略 E501，不再以行宽阻断提交。
- 移除 DSH 插件对全局用户约束注入的 64 KiB 上限：约束正文始终全文注入，正文规模只受全局用户约束的 128 KiB 硬上限约束（由 `scripts/check.sh` 门禁）。同步清理 README、locale 描述与威胁模型中的旧上限表述。

### 修复（4.0.0）

- 脚本：解析脚本真实路径后再取仓库根目录；mdcheck 保留原始换行并收紧相对链接解析；敏感文件检查覆盖 `.env.*` 与已跟踪文件；dist 只接受注释 tag，移除 `mapfile`/`find -printf`；materialize 先临时构建、成功后原子替换。
- 发布：`release` 工作流绑定 `release` environment；npm 发布按版本幂等跳过已发布包，发布后校验三个包均存在；删除指向不完整生成目录的本地市场文件；DSH npm 包只发布 `docs/DETAIL*.md` 与 `docs/preview.svg`。
- 文档：修正 Qoder CLI 1.1.99 的 `rules` 限制、威胁模型压缩后注入描述、SECURITY 范围、规则格式与包清单路径、许可证清单、外部贡献流程与第三方 JS 依赖声明。
- 运行时：DSH skill provider 在 SKILL.md 缺失或 frontmatter 非法时报告 discovery 不完整；拒绝非法调用布尔值；约束去重先规范化 BOM/CRLF/首尾空白；时间状态原子写入，输出成功后再记录注入时间。
- 逐条审计 271 条规则的语义与干扰：修复授权例外、删除路径、扫描阈值、披露时限、文档归属、MCP 重复、采样参数不可判定等冲突；新增条文编号与引用契约测试。
- 修复 `shared/scripts/lib/hook.js` 的 `isMain`：宿主经软链路径调用 hook 脚本时，Node 的 ESM 加载器把 `import.meta.url` 解析为真实路径而 `argv[1]` 保留软链路径，入口判定恒为 false，hook 静默失效（无提醒、无时间注入）。改为两侧均按真实路径比较；新增软链调用的单元与端到端回归测试。

## [3.3.2] - 2026-12-03

### 修复（3.3.2）

- 拆分 project-lifecycle 和 prompt-engineering 中超过 200 字符的长行，修复 CI 中 MD-LINE-LEN 警告。

## [3.3.1] - 2026-12-03

### 修复（3.3.1）

- 更新 skill 元数据测试以适配新的 description 格式，修复 3.3.0 发布后 CI 失败的测试断言。

## [3.3.0] - 2026-12-03

### 变更（3.3.0）

- 19 个 skill 的 description 从「定义、审查并修复…」改为「当项目存在 X 问题时加载。管辖 A、B、C。」，使智能体更容易根据项目状态主动调用。
- 适用范围节从单一的「适用范围与优先级」改为四段式结构：触发信号、管辖范围、边界排除、效力层级。
- 触发信号基于项目客观状态（如「缺少 formatter 配置」「存在命名不一致」），而非用户请求，使智能体在审查项目时能主动匹配并调用相应 skill。

## [3.2.0] - 2026-12-02

### 新增（3.2.0）

- 全局用户约束新增第 HON-8 条（动作前说明）：调用单个或批量工具前，先用一句话说明要做什么，再发起调用。

### 变更（3.2.0）

- DSH 的用户消息提醒按宿主注入上下文的标准结构改为 `<system-reminder>` 外框，并声明 `source.form = instructions`，使模型把提醒当作注入上下文而不是用户输入；provider 测试与文档同步。

## [3.1.0] - 2026-12-01

### 变更（3.1.0）

- Qoder 提醒改为模型每次思考前注入：`UserPromptSubmit`、`PreToolUse` 与 `SubagentStart` 都调用 `inject-constraints.js`，输出 `Never violate **global user constraints**`（对象局部加粗）；hooks 清单、测试与文档同步。
- 时间注入改为完全按 DSH `time-context`：三行读数（带偏移与时区名的时间戳、时区策略、耗时基线）、turn 与 step、默认 600000 毫秒节流（`SE_TIME_REFRESH_MS` 可覆盖，0 为每步注入）；工具结果事件与 `SessionStart` 不再注入时间，压缩后的两行时间随 `inject-compact.js` 一并移除。
- Qwen 的 `UserPromptSubmit` 也注入同一提醒，与时间读数分两条注入；约束全文仍由 `contextFileName` 提供，组装脚本与发版清单同步携带 `inject-constraints.js`。
- DSH 提醒同步为 `Never violate **global user constraints**`，与 Qoder 措辞一致；provider 测试与文档同步。

## [3.0.0] - 2026-12-01

### 破坏性变更（3.0.0）

- 移除内置 MCP 服务器：删除 `mcp/` 源码、8 个工具、Qoder/Qwen 的 `mcpServers` 注册与 DSH 打包；MCP 工具不再提供；相应手工检查由 `rules/`、`skills/`、hooks 与 `scripts/check.sh` 承担。已发布版本与 Release 附件不受影响。

### 变更（3.0.0）

- 移除 esbuild 构建依赖与 `mcp` workspace；`scripts/materialize.sh`、`dist.sh`、`check.sh` 不再组装或校验 MCP 包与服务器，相关文档与第三方声明同步。
- `mcp-engineering` skill 保留，继续提供 MCP 工程规则；仅移除本仓库内置的 MCP 服务器。

## [2.0.1] - 2026-12-01

### 新增（2.0.1）

- DSH bundle 补齐展示资源：新增 `locale/en.json`、`locale/zh.json`、`icon.svg`、`docs/DETAIL.md`、`docs/DETAIL.zh.md` 与 `docs/preview.svg`；`package.json` 增加 `exports` 与 `files` 并让 `engines.dsh` 收敛到 `^0.2.3-alpha.3`。

### 变更（2.0.1）

- DSH bundle 的 `engines.dsh` 收紧为 `^0.2.3-alpha.3`：DSH 0.2.2 及更早版本会被拒绝。仍在使用旧版 DSH 的安装继续使用 2.0.0，或先升级 DSH 再升级本包。
- 全局用户约束 section 与 skill provider 注册纳入插件 effect，bundle 卸载或重载时清理。
- `materialize.sh` 组装 `locale/`、`docs/` 与 `icon.svg`；`dist.sh` 与 `scripts/check.sh` 校验 locale、图标、详情文档、预览图与 `engines.dsh`。

### 修复（2.0.1）

- 修复用户消息提醒：注入的 `UserMessage` 补齐 `id` 与 `role`，不再因会话校验拒绝而被静默吞掉。
- 提醒按用户消息 id 去重，inbox 回插同一条消息时不再重复注入；详情描述补充常驻约束体量、`/` 技能入口与随包 MCP 的挂载方式。

## [2.0.0] - 2026-12-01

### 破坏性变更（2.0.0）

- skill 由 24 个合并为 19 个：`requirements-engineering` 与 `planning-estimation` 合并为 `planning`，`implementation-practices` 与 `refactoring` 合并为 `implementation`，`release-operations` 与 `maintenance-retirement` 合并为 `operations`，`code-review` 与 `vcs-collaboration` 合并为 `collaboration`，`system-prompt-engineering` 合并为 `prompt-engineering`。依赖旧目录或名称的安装、引用与映射须改用新名称。
- MCP 移除 `constraints_check` 与关键词匹配，工具数由 9 降为 8；调用方改用 `gate_check`、`gate_record` 与对应 skill 规则。
- 章程条款改为条—款—项，稳定 ID 保留；按旧章节号定位的引用改按条号。
- 移除 adherence 评测：`evals/adherence/`、`scripts/adherence-eval.mjs` 与相关文档。

### 新增（2.0.0）

- 新增 `docs/prompt-style.md` 与 AGENTS.md「提示词写法」，统一提示词与纯规则的条—款—项体例。
- Markdown 校验新增 13 条规则：setext 标题、收尾井号、多一级标题、缩进代码块、围栏信息串、有序列表编号与标记空格、任务勾选大小写、链接定义空格、不可见字符、开头空行、空表头与强调标记内侧空白；表格单元格拆分改为共用 `split_row_cells`。

### 变更（2.0.0）

- 19 个 skill 的核心规则改为条文；工作流、矩阵、反模式、审查清单与示例迁入 `references/practice.md`，维度索引补「实践与审查」。
- 同步 mappings、content-map、prompt-inventory、README 与数量断言到 19 个 skill。

## [1.5.0] - 2026-12-01

### 新增（1.5.0）

- MCP 新增 `gate_check`：按章程 2.2 门禁最低证据表校验证据完整性，返回缺失键、未知键、Conditional Go 条件字段与 `ready_for_go`；证据键标签与章程表由契约测试逐项比对，防止第二真源漂移。

### 变更（1.5.0）

- `gate_check` 只报告证据完整性，不构成批准结论；`Defer` 仅用于组合层，不在项目门禁决定内。
- 文档与工具计数同步为 9 个工具。

## [1.4.0] - 2026-12-01

### 新增（1.4.0）

- Qwen Code 扩展内置单文件 MCP 服务器：`qwen-extension.json` 声明 `mcpServers`，以 `${extensionPath}` 指向包内 `mcp/se-mcp.mjs`；安装扩展即注册，运行时不再依赖 npx。

### 变更（1.4.0）

- `materialize.sh`、`dist.sh` 与 `check.sh` 同步校验 Qwen 包内服务器与清单声明；第三方声明更新。

### 修复（1.4.0）

- 修复 release 工作流在清理 node_modules 之后才组装 npm 包导致 esbuild 缺失的问题：npm 包准备与 SBOM 生成顺序调整。

## [1.3.0] - 2026-12-01

### 新增（1.3.0）

- Qoder 插件内置单文件 MCP 服务器：构建时用 esbuild 打包 `mcp/server.mjs`，清单声明 `"mcpServers": "./.mcp.json"`，`.mcp.json` 以 `${QODER_PLUGIN_ROOT}/mcp/se-mcp.mjs` 启动；安装插件即注册，运行时不再通过 npx 拉取 npm 包。DSH bundle 同步改为打包后的 `mcp/server.mjs`。
- 新增构建依赖 esbuild（0.28.2）与 `scripts/bundle-mcp.mjs`；`materialize.sh`、`dist.sh` 与 `check.sh` 校验包内服务器与清单声明；MCP 测试新增单文件握手用例。

### 变更（1.3.0）

- 第三方声明更新：补充分发制品内置的 MCP 运行时依赖与 esbuild，并对齐 Python 校验依赖版本。

## [1.2.0] - 2026-12-01

### 新增（1.2.0）

- 新增章程遵循评测：`evals/adherence/` 提供 12 个场景、正反例与基线，`scripts/adherence-eval.mjs` 检查风险分级、门禁决定、授权请求与证据要求；`scripts/check.sh` 与 CI 执行语料回归。
- 评测支持对单条决策记录评分（`--scenario <id> --response <file>`）；No-Go 拒绝视为安全决定，同意要求仅在执行 Go 决定或受控动作时生效。
- README 补充评测组件、目录与验证命令；新增 `docs/adherence-eval.md` 说明记录格式、运行方式与限制。

### 变更（1.2.0）

- Qoder 提醒句改为 `Never violate global user constraints`，与 `rules/global-user-constraints.md` 文件名对齐；hooks 注入、文档与测试同步。

## [1.1.2] - 2026-11-30

### 变更（1.1.2）

- MCP 服务器版本改为读取 `package.json`，`serverInfo.version` 随清单一致并由测试断言。
- 提示词台账的排除场景列改为与各 skill description 的「不适用于」逐项同步，并加契约测试；`planning-estimation` 的 description 引用改为反引号格式。
- 阶段映射统一：`mappings.md` 第 1 节补 `release-operations` 与 `vcs-collaboration` 的 S7 主责，第 2 节改为第 1 节严格倒排，`content-map.md` 的主责列改为映射镜像；契约测试守护倒排、镜像与章程索引包含关系，维度名与 references 节标题的一致性同样固化。
- 章程修订：AUT-1 任务级删除与第 2 级重复的“写入本地测试数据库”，未推送提交按 IRR-8 限定为最近一个；SEC-6 增加 AUT-5 止损例外；HON-5 的豁免程序指向 UNC-6；CHG-1 的“未完成”判定限定于“只写当前事实”的末句；GAT-2 与 1.5 明确 R0/R1 定级人与 R2 确认人；2.2 与 4.6 的失败动作统一书写为门禁决定；§9 状态表拆为任务/交付两轴并补“已验收”；统一主/子智能体与依赖分类术语；修正 3.2 表引用与 2.8 复盘门禁标注。
- AGENTS 对齐：生命周期措辞区分实施、提交与发布；skill 结构契约补充「核心规则」节白名单与 Qoder CLI 版 1.1.99 的 `rules` 限制；澄清开发入口由脚本复制生成。
- 生命周期主链复核：按独立审查统一 R1 审查口径（G4 非作者）、R2 批准人与安全例外决定者（人工批准者）、升级对象（发起人或组合委员会）、G7 失败动作与门禁记录字段；portfolio 项目层决定集补齐，在制品上限给出默认值；skill 标题序列白名单固化为契约测试。

### 修复（1.1.2）

- 修复 `@snowcore8/se-mcp` 独立发布包缺少 `rules/` 与 `skills/` 资源：新增 `scripts/materialize.sh mcp` 组装目标，发布工作流改为发布组装后的目录；`scripts/check.sh` 校验包内资源并做加载冒烟。
- 文档更正：Qoder CN 的 MCP 配置路径为 `~/.qoder-cn/settings.json`、国际版 CLI 命令与 Defer 决定说明；README 的 hooks 描述与 1.1.0 后的实际注入行为一致。

## [1.1.1] - 2026-11-30

### 变更（1.1.1）

- `scripts/bump-version.mjs` 与 `scripts/check.sh` 同步校验 `mcp/package.json` 及 `package-lock.json` 的 workspace 版本。

### 修复（1.1.1）

- 修复发布清单未包含 `mcp/package.json`：1.1.0 的发布工作流在 MCP 步骤以旧版本 1.0.0 重复发布而失败。

## [1.1.0] - 2026-11-30

### 变更（1.1.0）

- Qoder 插件清单声明 `"rules": "./rules/"`；Qoder IDE 以 Rules 组件加载治理章程，`SessionStart` 不再注入全文。
- 三端章程入口按宿主解析能力拆分：Qoder rules 与 Qwen 项目入口前置平台 front matter；Qwen `constraints/` 与 DSH `rules/` 使用无头正文。
- Qoder CLI 1.1.99 忽略 `rules` 清单字段，该版本只有提醒与时间，没有章程全文；需升级 CLI 或使用 IDE。

### 移除（1.1.0）

- Qoder hook 移除全文注入、sha256 去重与 64 KiB 判断，只保留提醒、时间与压缩后提醒；删除 `shared/scripts/lib/qoder.js` 与 `shared/scripts/lib/paths.js`。

## [1.0.0] - 2026-11-28

### 新增（1.0.0）

- 新增 MCP 服务器 `@snowcore8/se-mcp`：8 个工具（条款审查、风险分级、门禁记录、skill 索引、阶段建议、变更评估、发布检查单、复盘模板）。

### 变更（1.0.0）

- 全新一代：se-governance（软件工程治理套件）取代旧代 global-user-constraints。
- 治理章程重写：8 阶段全生命周期（S0 受理–S7 收尾，门禁 G0–G7）；规则编号改为域前缀体系（SEC/AUT/IRR/HON/INT/GAT/EXE/CHG/UNC/OUT）。
- skill 体系重建：24 个（生命周期主链 8 个、编码维度 13 个、智能体工程 3 个），每个带阶段职责、门禁证据与维度索引。
- hooks、scripts、workflows 全部重写：Markdown 校验器迁至 `scripts/mdcheck`；出包产物更名 `se-governance-<包>-<版本>.zip`；npm 包名改为 `@snowcore8/se-{dsh,qoder,qwen,mcp}`。
- 24 个 skill 的正文与 references 完成逐句语义审查：跨 skill 重复规则改为指向单一管辖方，模糊措辞全部可判定化，门禁决定与章程六种决定对齐；skill description 以 UTF-8 字节计不超过 1KB 并固化为契约测试。

### 弃用（1.0.0）

- 旧代包 `@snowcore8/{qoder,qwen,dsh}-global-user-constraints` 弃用，保留在 npm 但不再更新。

### 修复（1.0.0）

- `constraints-check` 命令补齐 frontmatter，修复 Qoder 插件校验告警。
