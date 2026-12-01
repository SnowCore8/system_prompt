# 提示词台账

本文件登记 19 个 skill 的触发面与排除面，供核对触发冲突与覆盖缺口。排除场景列与各 `SKILL.md`
description 的「不适用于」逐项同步，并由契约测试守护；触发场景列为摘要。

| skill | 触发场景 | 排除场景（与 description 同步） |
|---|---|---|
| `project-lifecycle` | 见 description | 代码风格、架构细节、测试实现、发布操作与安全控制。 |
| `planning` | 见 description | 架构裁定（见 `architecture-design`）与实现纪律（见 `implementation`）。 |
| `architecture-design` | 见 description | 需求收集（见 `planning`）、任务拆分与估算（见 `planning`）与实现纪律（见 `implementation`）。 |
| `project-structure` | 见 description | 逻辑分层与依赖方向的架构裁定（见 `architecture-design`）、模块内部布局与格式（见 `code-style`）与命名（见 `naming`）。 |
| `api-data` | 见 description | 命名（见 `naming`）、代码风格（见 `code-style`）、索引调优（见 `performance`）、隐私策略（见 `security-compliance`）。 |
| `implementation` | 见 description | 需求收集（见 `planning`）、架构裁定（见 `architecture-design`）、命名（见 `naming`）、代码风格（见 `code-style`）与任务拆分估算（见 `planning`）。 |
| `code-style` | 见 description | 命名（见 `naming`）、注释内容（见 `comments`）、目录与包边界（见 `project-structure`）与架构分层（见 `architecture-design`）。 |
| `naming` | 见 description | 提交流程与分支模型（见 `collaboration`）、契约与 schema 演进（见 `api-data`）、格式化配置（见 `code-style`）与测试策略（见 `testing-quality`）。 |
| `comments` | 见 description | 独立文档（见 `documentation`）、命名（见 `naming`）、格式化配置（见 `code-style`）与测试豁免程序（见 `testing-quality`）。 |
| `concurrency` | 见 description | 并发性能调优（见 `performance`）、通用测试策略（见 `testing-quality`）、跨服务重试与幂等（见 `api-data`）。 |
| `debugging` | 见 description | 测试策略规划（见 `testing-quality`）、性能剖析（见 `performance`）、并发竞态推理（见 `concurrency`）与门禁判定（见 `project-lifecycle`）。 |
| `testing-quality` | 见 description | 性能优化（见 `performance`）、并发正确性（见 `concurrency`）、缺陷诊断（见 `debugging`）、发布与回滚（见 `operations`）与门禁判定（见 `project-lifecycle`）。 |
| `collaboration` | 见 description | 测试门禁（见 `testing-quality`）、发布与回滚（见 `operations`）与阶段门禁判定（见 `project-lifecycle`）。 |
| `security-compliance` | 见 description | 发布流水线与制品晋级（见 `operations`）、门禁位置与阈值（见 `testing-quality`）、仓库目录与包边界（见 `project-structure`）与阶段门禁判定（见 `project-lifecycle`）。 |
| `performance` | 见 description | 并发正确性（见 `concurrency`）、通用测试策略（见 `testing-quality`）、生产可观测性（见 `operations`）。 |
| `documentation` | 见 description | 源码注释（见 `comments`）、API 契约内容（见 `api-data`）、仓库必需文件与目录（见 `project-structure`）、披露与隐私政策内容（见 `security-compliance`）。 |
| `operations` | 见 description | 测试门禁（见 `testing-quality`）、代码审查（见 `collaboration`）及凭据与披露策略（见 `security-compliance`）。 |
| `prompt-engineering` | 见 description | MCP 服务器与工具契约（见 `mcp-engineering`）、项目文档（见 `documentation`）与代码注释（见 `comments`）。 |
| `mcp-engineering` | 见 description | 调用方的工具使用指令（见 `prompt-engineering`）、API 契约与数据（见 `api-data`）、凭据策略（见 `security-compliance`）与发布流程（见 `operations`）。 |

触发描述以各 `SKILL.md` 的 frontmatter 为准；本表为派生索引。
