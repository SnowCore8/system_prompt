# 内容地图

本文件记录套件的内容层级与 15 个编码 skill 的职责。唯一真源见 [AGENTS.md](../AGENTS.md)。

## 内容层级

| 层 | 内容 | 载体 |
|---|---|---|
| 全局用户约束 | 保密、授权、不可逆、诚实与意图五组不变量，以及编码约束总则 | `rules/global-user-constraints.md` |
| 编码约束层 | 代码、接口、数据、测试、构建制品与文档的规则 | `skills/<name>/` |
| 工程工具层 | hooks、组装、出包、校验与发布 | `shared/`、`scripts/`、`.github/` |

## 15 个编码 skill

| skill | 编码约束范围 |
|---|---|
| `api-data` | API 契约、错误、分页、幂等、授权边界、schema 迁移与数据保留 |
| `architecture-design` | 模块边界、分层、依赖方向、数据流、框架选择与可测试性 |
| `code-style` | 文件布局、格式化、依赖、配置、错误与日志 |
| `comments` | 行内注释、文档注释、文件头、标记、弃用、工具指令、法律头与死代码 |
| `concurrency` | 共享状态、同步原语、死锁、异步模型、并发测试与不可变性 |
| `debugging` | 缺陷报告、复现、二分定位、根因、最小修复与工具纪律 |
| `documentation` | README、ADR、教程、操作指南、运行手册、变更记录与文档站 |
| `implementation` | 提交拆分、增量、重构、安全手法、异味与调试纪律 |
| `mcp-engineering` | 传输、工具命名、参数 schema、错误、注册安全与契约测试 |
| `naming` | 文件、包、类型、函数、变量、API、数据库、配置、测试、提交、分支与标签命名 |
| `performance` | 性能目标、瓶颈、测量、缓存与复杂度 |
| `project-structure` | 目录、包、导入图、公开入口、生成与第三方目录 |
| `prompt-engineering` | 输出契约、结构、示例、工具指令、评测、常驻指令与注入防线 |
| `security-compliance` | 威胁模型、机密、供应链、许可证、PII、披露、平台安全与扫描 |
| `testing-quality` | 测试层级、质量阈值、覆盖率、静态分析、环境对齐与不稳定测试 |

每个 skill 的完整规则见其 `SKILL.md`；提示词台账见 [prompt-inventory.md](prompt-inventory.md)。
