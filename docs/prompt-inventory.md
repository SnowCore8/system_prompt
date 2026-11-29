# 提示词台账

本文件登记 24 个 skill 的触发面与排除面，供核对触发冲突与覆盖缺口。排除场景列与各 `SKILL.md`
description 的「不适用于」逐项同步，并由契约测试守护；触发场景列为摘要。

| skill | 触发场景 | 排除场景（与 description 同步） |
|---|---|---|
| `api-data` | API 契约、错误、分页、幂等、授权边界、迁移与保留 | 命名（见 `naming`）、代码风格（见 `code-style`）、索引调优（见 `performance`）、隐私策略（见 `security-compliance`） |
| `architecture-design` | 模块边界、分层、依赖方向、框架选择、ADR | 需求收集（见 `requirements-engineering`）、任务拆分与估算（见 `planning-estimation`）与实现纪律（见 `implementation-practices`） |
| `code-review` | 审查深度、清单、作者与审查者职责、审查门禁 | 分支与合并方式（见 `vcs-collaboration`）、测试门禁（见 `testing-quality`）、发布与回滚（见 `release-operations`）与阶段门禁判定（见 `project-lifecycle`） |
| `code-style` | 格式、模块内布局、依赖版本、配置、错误与日志 | 命名（见 `naming`）、注释内容（见 `comments`）、目录与包边界（见 `project-structure`）与架构分层（见 `architecture-design`） |
| `comments` | 行内注释、文档注释、标记、弃用、工具指令 | 独立文档（见 `documentation`）、命名（见 `naming`）、格式化配置（见 `code-style`）与测试豁免程序（见 `testing-quality`） |
| `concurrency` | 共享状态、同步原语、死锁、异步模型、并发测试 | 并发性能调优（见 `performance`）、通用测试策略（见 `testing-quality`）、跨服务重试与幂等（见 `api-data`） |
| `debugging` | 缺陷报告、复现、二分、根因、最小修复验证 | 测试策略规划（见 `testing-quality`）、性能剖析（见 `performance`）、并发竞态推理（见 `concurrency`）与门禁判定（见 `project-lifecycle`） |
| `documentation` | 项目文档类型、同步、变更记录、文档站 | 源码注释（见 `comments`）、API 契约内容（见 `api-data`）、仓库必需文件与目录（见 `project-structure`）、披露与隐私政策内容（见 `security-compliance`） |
| `implementation-practices` | 小步提交、增量可运行、WIP、调试纪律、DoD | 需求收集（见 `requirements-engineering`）、架构裁定（见 `architecture-design`）与任务拆分估算（见 `planning-estimation`） |
| `maintenance-retirement` | 补丁、技术债、退役归档、交接、复盘 | 发布与回滚执行及事故响应（见 `release-operations`）、测试门禁（见 `testing-quality`）与门禁判定（见 `project-lifecycle`） |
| `mcp-engineering` | MCP 服务器与工具设计、注册、安全、测试 | 调用方的工具使用指令（见 `prompt-engineering`）、API 契约与数据（见 `api-data`）、凭据策略（见 `security-compliance`）与发布流程（见 `release-operations`） |
| `naming` | 文件、代码、接口、数据、配置、提交、分支、标签命名 | 提交流程与分支模型（见 `vcs-collaboration`）、契约与 schema 演进（见 `api-data`）、格式化配置（见 `code-style`）与测试策略（见 `testing-quality`） |
| `performance` | 测量、目标与预算、瓶颈、缓存索引取舍 | 并发正确性（见 `concurrency`）、通用测试策略（见 `testing-quality`）、生产可观测性（见 `release-operations`） |
| `planning-estimation` | 任务拆分、估算、关键路径、风险与依赖登记 | 需求收集（见 `requirements-engineering`）、架构裁定与实现纪律（见 `implementation-practices`） |
| `project-lifecycle` | 阶段、门禁、风险分级、裁剪、角色、工件、度量、组合 | 代码风格、架构细节、测试实现、发布操作与安全控制 |
| `project-structure` | 目录与包边界、导入图、公开入口、生成目录 | 逻辑分层与依赖方向的架构裁定（见 `architecture-design`）、模块内部布局与格式（见 `code-style`）与命名（见 `naming`） |
| `prompt-engineering` | 运行时提示词、输出契约、评测与回归 | 常驻指令文件（见 `system-prompt-engineering`）、MCP 服务器与工具契约（见 `mcp-engineering`）、项目文档（见 `documentation`）与代码注释（见 `comments`） |
| `refactoring` | 重构与修复判定、安全手法、异味处理 | 命名（见 `naming`）、代码风格（见 `code-style`）、提交拆分与实现纪律（见 `implementation-practices`）与缺陷诊断（见 `debugging`） |
| `release-operations` | 版本、CI/CD、发布回滚、监控告警、事故、备份 | 测试门禁（见 `testing-quality`）、代码审查（见 `code-review`）、维护与退役（见 `maintenance-retirement`）及凭据与披露策略（见 `security-compliance`） |
| `requirements-engineering` | 受理与需求收集、验收标准、DoR、收益基线 | 架构裁定（见 `architecture-design`）、任务拆分与估算（见 `planning-estimation`）与实现纪律（见 `implementation-practices`） |
| `security-compliance` | 威胁、凭据、供应链、SBOM、许可证、PII、披露 | 发布流水线与制品晋级（见 `release-operations`）、门禁位置与阈值（见 `testing-quality`）、仓库目录与包边界（见 `project-structure`）与阶段门禁判定（见 `project-lifecycle`） |
| `system-prompt-engineering` | 常驻指令文件的内容与格式 | 运行时与产品提示词（见 `prompt-engineering`）、MCP 服务器与工具契约（见 `mcp-engineering`）、项目文档（见 `documentation`）与代码注释（见 `comments`） |
| `testing-quality` | 测试层级、质量门禁、覆盖率、静态分析 | 性能优化（见 `performance`）、并发正确性（见 `concurrency`）、缺陷诊断（见 `debugging`）、发布与回滚（见 `release-operations`）与门禁判定（见 `project-lifecycle`） |
| `vcs-collaboration` | 分支模型、PR/MR、保护、CODEOWNERS、工作树 | 发布批准与回滚（见 `release-operations`）、仓库必需文件与打包治理（见 `project-structure`）、门禁阈值与测试策略（见 `testing-quality`）与访问控制策略（见 `security-compliance`） |

触发描述以各 `SKILL.md` 的 frontmatter 为准；本表为派生索引。
