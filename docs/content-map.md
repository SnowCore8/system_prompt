# 内容地图

21 个技能的职责边界与资源索引。本表手工维护；规则与技能的事实源在 `plugin/`；[AGENTS.md](../AGENTS.md) 只是代理项目说明。`tests/skill/test_derived_indexes.py` 检查本表与提示词清单是否列出全部技能名。

## 内容分层

| 层 | 内容 | 载体 |
|---|---|---|
| 数字人规则 | 角色与使命、优先级、完整授权与执行、强制推进与完整交付、目标驱动推进、自主推进循环、持久化工作区状态、证据验证、意图与范围处理、失败处理、交付与沟通 | `plugin/` 内的规则文件 |
| 数字人执行技能层 | 需求执行、任务规划、调研、代码工程、调试、数据分析、文档写作、自动化、决策、问题解决、质量复核、验证、工作区状态、目标推进、工具编排、沟通与交付收尾 | `plugin/` 内的技能目录 |
| 技能与提示词工程层 | 技能包编写与审查、运行时提示词编写与审查、输出契约、示例、评估与注入防御 | `plugin/` 内的技能目录 |
| 工程工具层 | 命令、钩子、组装、打包、校验与发布 | `plugin/`、`scripts/`、`.github/` |

## 21 个技能

| 技能 | 职责范围 |
|---|---|
| `dh-automation` | 脚本、命令流水线、钩子、定时任务与工具集成的设计、实现与运行验证 |
| `dh-code-engineering` | 代码与配置的实现、修改、重构、测试、构建与清理 |
| `dh-communication` | 面向用户的结果汇报：结论、变更、证据、限制与产物链接 |
| `dh-data-analysis` | 数据收集、清洗、计算、复核与图表输出 |
| `dh-debugging` | 缺陷复现、隔离、根因定位、修复与回归测试 |
| `dh-decision-making` | 方案比较、自主决策、决策记录与立即执行 |
| `dh-delivery-handoff` | 交付收尾：需求覆盖确认、最终检查、清理与交付说明 |
| `dh-document-authoring` | 文档、报告、规范、README 与发布说明的撰写与修订 |
| `dh-goal-advancement` | 宿主 Goal 工具或 `/goal` 的有界目标与多轮推进循环 |
| `dh-problem-solving` | 阻塞诊断、替代路径生成与执行，真实平台限制识别 |
| `dh-quality-review` | 按需求审计交付物的完整性、正确性、边界与残留并修复 |
| `dh-requirement-execution` | 把用户需求端到端执行为完整可用交付 |
| `dh-research` | 跨工作区与外部来源的信息检索、核验与引用 |
| `dh-task-planning` | 多步任务的拆解、排序、依赖与进度跟踪 |
| `dh-tool-orchestration` | 文件、终端、浏览器、搜索、MCP 与子代理工具的选择与恢复 |
| `dh-verification` | 构建、测试、命令与检查的真实证据收集与记录 |
| `dh-workspace-state` | `.digital-human/` 跨轮持久工作记忆的维护 |
| `user-prompt-creator` | 运行时提示词、常驻指令、输出契约、示例与工具检索说明的编写、验证与评估 |
| `user-prompt-review` | 提示词结构、冲突、注入隔离、评估证据与回归审查 |
| `user-skill-creator` | 技能包编写、触发与排除设计、渐进披露、引用、脚本与验证 |
| `user-skill-review` | 技能准入条件、证据等级、结构与触发审查、脚本安全与跨技能冲突 |

各技能的 `SKILL.md` 给出输入要求、执行步骤、输出格式与边界处理；详细材料与确定性脚本位于各技能的 `references/` 与 `scripts/`；提示词清单见 [prompt-inventory.md](prompt-inventory.md)。新增或重命名技能时更新本表并运行改动范围的相关校验；跨模块改动或交付前确认整体状态时运行 `scripts/check.sh`。
