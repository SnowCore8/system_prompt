# 内容地图

**定位**：14 个编码 skill 的职责边界与 references 派生索引，防止跨 skill 分工与实际真源不一致或遗漏 skill。

本表必须派生自 `skills/` 与 `rules/global-agent-behavior-constraints.md`；本表不得作为规则真源，[AGENTS.md](../AGENTS.md) 必须只作为智能体项目指令。本表必须适用于核对所有编码 skill 的职责边界与 references 归属；不得替代各 skill 的 `SKILL.md` 与 references 正文。

## 内容层级

| 层 | 内容 | 载体 |
|---|---|---|
| 全局智能体行为约束 | 保密、授权、不可逆、诚实与意图五组不变量，以及表达与交互规则、编码约束总则 | `rules/global-agent-behavior-constraints.md` |
| 编码约束层 | 代码、接口、数据、测试、构建制品与文档的规则 | `skills/<name>/` |
| 工程工具层 | hooks、组装、出包、校验与发布 | `shared/`、`scripts/`、`.github/` |

## 14 个编码 skill

| skill | 编码约束范围 |
|---|---|
| `api-data` | API 契约、资源与错误、分页与幂等、授权边界、schema 演进、数据保留 |
| `architecture-design` | 模块边界、分层与依赖、数据流、框架选择、可测试性接缝、ADR |
| `code-style` | 文件布局、格式化、依赖、配置、错误与日志 |
| `comments` | 行内注释、文档注释、文件头、标记、弃用、法律头、工具指令、被注释代码 |
| `concurrency` | 共享状态、同步原语、死锁与活锁、异步模型、并发测试、不可变性、消息传递 |
| `debugging` | 缺陷报告、复现、二分定位、根因分析、最小修复、回归验证 |
| `documentation` | README、ADR、教程、操作指南、运行手册、变更记录、文档站、同步校验 |
| `implementation` | 小步提交、增量可运行、重构判定、安全手法、异味处理、完成检查 |
| `mcp-engineering` | 传输、工具命名与描述、参数 schema、错误语义、注册安全、契约测试、版本 |
| `naming` | 文件、包、类型、函数、变量、API、数据库、配置、测试、提交、分支、标签命名 |
| `performance` | 性能目标、基准与剖析、常见瓶颈、优化纪律、缓存与索引取舍、复杂度分析 |
| `project-structure` | 目录与包边界、导入图、公开入口、生成与第三方目录、结构检查 |
| `prompt-engineering` | 提示词结构、输出契约、示例、工具与检索指令、注入防线、常驻指令、评测与版本 |
| `testing-quality` | 测试层级、质量阈值、覆盖率、静态分析、环境对齐、不稳定测试处理 |

每个 skill 的完整规则必须见其 `SKILL.md`；提示词台账必须见 [prompt-inventory.md](prompt-inventory.md)。

## 验收

- 交付前必须核对本表列出全部 14 个 skill，且每个名称与 `skills/<name>/` 目录一致。
- 变更 skill 职责时必须同步本表与 `prompt-inventory.md`，并确认派生索引测试通过。
- 本表不得复制规则正文或新增未列入 `skills/` 的条目。
