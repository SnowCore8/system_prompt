# 内容地图

17 个 skill 的职责边界与资源索引。本表手工维护，规则与 skill 真源均在 `plugin/`；[AGENTS.md](../AGENTS.md) 只作为智能体项目指令。`tests/skill/test_derived_indexes.py` 校验本表与提示词台账列出全部 skill 名称。

## 内容层级

| 层 | 内容 | 载体 |
|---|---|---|
| 全局智能体行为约束 | 保密、授权、不可逆、诚实与意图五组不变量，以及表达与交互规则、编码约束总则 | `plugin/` 内的规则文件 |
| 编码约束层 | 代码、接口、数据、测试、构建制品与文档规则，以及 skill 工程规则 | `plugin/` 内的 skill 目录 |
| 工程工具层 | hooks、组装、出包、校验与发布 | `plugin/`、`scripts/`、`.github/` |

## 17 个 skill

| skill | 职责范围 |
|---|---|
| `user-api-data` | API 契约、资源与错误、分页与幂等、授权边界、schema 演进、数据保留 |
| `user-architecture-design` | 模块边界、分层与依赖、数据流、框架选择、可测试性接缝、ADR 决策记录 |
| `user-code-style` | 文件布局、格式化、依赖、配置、错误与日志 |
| `user-comments` | 行内注释、文档注释、文件头、标记、弃用、法律头、工具指令、被注释代码 |
| `user-concurrency` | 共享状态、同步原语、死锁与活锁、异步模型、并发测试、不可变性、消息传递 |
| `user-debugging` | 缺陷报告、复现、二分定位、根因分析、完整修复、回归验证 |
| `user-documentation` | README、设计文档、教程、操作指南、运行手册、变更记录、文档站、ADR 页面组织、同步校验 |
| `user-implementation` | 小步提交、增量可运行、重构判定、跨平台移植、安全手法、异味处理、完成检查 |
| `user-mcp-engineering` | 传输、工具命名与描述、参数 schema、错误语义、注册安全、契约测试、版本 |
| `user-naming` | 文件、目录、包、类型、函数、变量、API、数据库、配置、测试、提交、分支、标签与资产命名 |
| `user-performance` | 性能目标、基准与剖析、常见瓶颈、优化纪律、缓存与索引取舍、复杂度分析 |
| `user-project-structure` | 目录与包边界、导入图、公开入口、生成与第三方目录、结构检查 |
| `user-prompt-creator` | 提示词结构、输出契约、示例、工具与检索指令、注入防线、常驻指令、评测与版本 |
| `user-prompt-review` | 提示词审查、约束与输出契约核对、注入防线、常驻指令校验、评测证据与回归 |
| `user-skill-creator` | skill 选型、触发边界、渐进披露、references/scripts/assets 与验证 |
| `user-skill-review` | skill 结构、触发、证据、准入闸门、证据等级、脚本安全与跨 skill 冲突审查 |
| `user-testing-quality` | 测试层级、质量阈值、覆盖率、静态分析、环境对齐、不稳定测试处理 |

每个 skill 的 `SKILL.md` 给出输入要求、执行步骤、输出格式与边界处理，详细材料与资源在各自 `references/`、`scripts/`、`assets/`；提示词台账见 [prompt-inventory.md](prompt-inventory.md)。新增或改名 skill 时同步更新本表，并按改动范围运行相关校验；跨模块改动或交付前需要确认整体状态时运行 `scripts/check.sh`。
