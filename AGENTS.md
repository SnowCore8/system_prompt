# 智能体项目指令

本文件是智能体在本仓库的项目指令。全局用户约束由宿主加载，两者冲突时以全局用户约束为准。本文件只说明仓库的设计目标、仓库事实与本仓库的执行要求；人类贡献、维护与发布流程见 [CONTRIBUTING.md](CONTRIBUTING.md)、[GOVERNANCE.md](GOVERNANCE.md) 与 [docs/release.md](docs/release.md)。

## 设计目标

- 本仓库是软件工程编码约束插件包 **se-governance**：一份全局用户约束 + 15 个编码 skill + hooks + scripts + workflows，一套真源，分发到 Qoder、Qwen 与 DSH 三端。
- 全局用户约束是唯一最高准则，只保留保密、授权、不可逆、诚实与意图五组不变量，以及编码约束总则。
- 编码规则由 15 个 skill 唯一管辖；仓库只维护编码约束与工程工具。
- 多端一致：同一真源经 `scripts/assemble.sh` 与 `scripts/materialize.sh` 分发，以 npm 包发布，带 provenance 与 SBOM，制品可复现、可验证。
- 工程标准：契约测试与全量校验先行；未经验证不得宣称完成；安全、授权与不可逆约束优先于进度。

## 真源与入口

- 唯一真源：全局用户约束 `rules/global-user-constraints.md`；15 个编码 skill `skills/<name>/`；hooks `shared/scripts/`；三包清单 `plugins/qoder/.qoder-plugin/plugin.json`、`plugins/qwen/qwen-extension.json`、根 `package.json` 与 `npm/{qoder,qwen}/package.json`。
- 三端入口由 `scripts/assemble.sh` 从 `skills/`、`rules/` 生成：`.dsh/skills`、`.qoder/rules`、`.qoder/skills`、`.qwen/rules`、`.qwen/skills`。生成目录不提交；不得手写第二份真源。全局用户约束入口由脚本按平台前置表头（`scripts/rules-front-matter/`）：Qoder rules 与 Qwen 项目入口有头，Qwen `constraints/` 与 DSH `rules/` 为无头正文；源全局用户约束保持无头。
- 发布包由 `scripts/materialize.sh` 从顶层真源组装；不依赖也不提交软链。
- 插件包内容（`rules/`、`skills/`、`plugins/`、`npm/`、`shared/`、`locale/`）与项目内容（`AGENTS.md`、`CONTRIBUTING.md`、`GOVERNANCE.md`、`tests/`、`scripts/`、`.github/`）分开修改、分开提交；不得把项目规则写进插件包真源，也不得把插件规则写进项目指令。

## 编码变更

- 每个变更先固定对象、范围与验收，再修改；涉及代码时保留基线提交、复现步骤与验证命令。
- 编码规则以对应 skill 为准；跨 skill 冲突按「效力层级」与全局用户约束裁定。
- 修改代码、配置、脚本或 skill 后，必须运行相关构建、测试、静态检查与安全扫描；未运行的验证写「未运行」。
- 超过三步的多步操作必须使用待办清单工具，按未开始、进行中、阻塞、完成四态逐项更新；工具无阻塞态时用进行中加“[阻塞]”标注原因与解除条件；最终回复前必须确认全部待办项已更新，存在未更新项不得交付；不得只在开始或结束时批量更新；未建立或未逐项更新的，任务按失败处理。
- 未取得用户明确同意，不得推送、打 tag、发布、写生产数据、轮换凭据或执行其他不可逆操作。

## skill 结构契约

- skill 真源为 `skills/<name>/SKILL.md` 与其 `references/`；目录名与 frontmatter `name` 必须一致。
- `SKILL.md` 二级标题按序：触发信号 → 管辖范围 → 边界排除 → 效力层级 → 编码约束 → 维度索引 → 参考资料。除这七节外不插入其他二级节。
- frontmatter `description` 必须包含“必须加载本 skill”，不超过 1024 字节；15 条描述互不相同。
- 维度索引的行必须与 references 文件的编号节一致；详情列只指向本 skill 的 `references/`。
- 正文与 references 之间、跨 skill 之间不得有逐字重复段落；不得出现历史性措辞（来源、取证日期、版本基线、历史沿革、新旧对照、迁移说明）。
- 编码规则只用条—款—项：`### 第 XXX-n 条（短标题）` 或 `#### 第 XXX-n 条（短标题）`（无节用 `###`，有节用 `####`）、`一、`、`（一）`；一条一个规范。
- 仓库共 15 个编码 skill。新增或改名 skill 时同步 README 分组表、[docs/content-map.md](docs/content-map.md)、[docs/prompt-inventory.md](docs/prompt-inventory.md)、`scripts/dist.sh` 与 `tests/dsh/provider.test.mjs` 的数量断言。

## 提示词写法

- 所有提示词、规则与 skill 正文按 [docs/prompt-style.md](docs/prompt-style.md) 写。
- 纯规则用条—款—项：`第 <域>-<序号> 条（短标题）`、`一、`、`（一）`、但书；一条一个规范，只写定义、条件、义务、禁止、例外与后果。
- 提示词的规范部分用条文；理由、背景与示例放 references，不混入条文。
- 每个段落、列表项、条文款与引用块各占一行，段内不手工换行；不设单行字数限制，不按字数折行，不拆断行内代码、链接、URL、表格与标识符；标题、表格、代码、HTML 与 frontmatter 保持原结构。
- Markdown 按需用 `**` 标注关键结论、禁止项、失败后果与风险；不整段加粗、不连续加粗，不用加粗强调普通要求。
- 修改后核对条号连续、交叉引用存在、无逐字重复。

## 约束与文档

- 全局用户约束以 UTF-8 字节计硬上限 128 KiB（131,072 字节）；超过时按主题把细节提取到对应 skill 的 `references/`。
- skill 真源修改后运行 `scripts/assemble.sh dev` 刷新开发入口；生成目录由脚本复制生成，不得手写第二份真源。
- 重写或改写规则、skill 与文档时，必须删除被替代的过时内容，包括旧条款、旧名称、旧路径、旧计数、旧示例与旧测试；不得让新旧规则并存，也不得以新增禁止性检查代替删除。
- 说明性文档只写当前状态与事实：不写来源清单、取证日期、版本基线、历史沿革、迁移说明、新旧对照、变更记录或未验证自述；上述内容写入 [CHANGELOG.md](CHANGELOG.md)、提交消息或 PR。
- 文档中的 skill 数量保持 15；相对链接必须指向存在的文件。

## 校验与交付

- 写完或改完提示词、规则或 skill 正文后，必须核对逻辑、规则与语义：条款不得互相矛盾，触发条件、例外与失败路径必须闭合；核对未通过或未执行的，不得交付。
- 提交前运行 `scripts/check.sh`，失败先修复；交付时粘贴真实输出与退出码。未运行的验证写“未运行”。
- 单文件 Markdown 校验：`python3 scripts/mdcheck/check.py --strict <文件>`。
- 相关用例：`python3 -B -m unittest discover -s tests/mdcheck -p 'test_*.py'`、`python3 -B -m unittest discover -s tests/skill -p 'test_*.py'`、`npm run --silent check:js`、`npm run --silent coverage:js`、`npm run --silent bench:hooks`。JS 工具链先运行 `npm ci`。
- 提交默认按主题拆分：一个提交只承载一个主题；同一主题的源码、测试与必要文档同批提交；不把多个主题混入一个提交。提交信息使用 `type(scope): short description`，空行后写明修改原因；不提交生成目录、缓存、构建产物或调试残留。
- 发布、打 tag 与出包按 [docs/release.md](docs/release.md)，不得自行发布。
- 发布完成以 `release` 工作流成功为准；不得人工轮询 npm registry，索引传播延迟不属于失败。
