# 阶段与 skill 映射

本文件把 19 个 skill 放进同一条生命周期，是跨 skill 映射的唯一归属。第 1 节逐 skill 给出主责阶段
与门禁证据；第 2 节是第 1 节的倒排。门禁编号与 `SKILL.md`、`stages.md` 一致。

## 1. skill 归属

| skill | 主责阶段 | 门禁 | 生命周期职责与证据 |
|---|---|---|---|
| `project-lifecycle` | S0/S1/S2/S3/S4/S5/S6/S7 | G0/G1/G2/G3/G4/G5/G6/G7 | 维护阶段、门禁、风险分级、角色、工件与度量；产出受理记录、门禁记录、收尾报告 |
| `planning` | S0/S1/S2 | G0/G1/G2 | 需求澄清、结果指标、选项与收益基线；需求说明与 G1 证据 |
| `architecture-design` | S2/S4 | G2/G4 | 模块边界、依赖方向、框架选择、ADR；设计评审结论 |
| `project-structure` | S0/S1/S2/S5/S7 | G0/G1/G2/G5/G7 | 目录、包与工作区边界、仓库归档；结构与打包证据 |
| `api-data` | S2/S3/S4 | G2/G3/G4 | API 契约、schema 迁移、幂等与保留；兼容性与迁移证据 |
| `implementation` | S2/S3/S4 | G2/G3/G4 | 实现与工程实践、库选择与复用；增量证据 |
| `code-style` | S2/S3 | G2/G3 | 格式化、依赖锁定、配置、错误与日志；工具配置与审查基线 |
| `naming` | S2/S3 | G2/G3 | 文件、代码、接口、数据与提交名称；一致性与变更影响 |
| `comments` | S3/S4 | G3/G4 | 行内注释、文档注释、法律头与工具指令；当前事实与审查结论 |
| `concurrency` | S2/S3/S4 | G2/G3/G4 | 共享状态、同步原语、异步模型、并发测试；竞态与压测证据 |
| `debugging` | S3/S4/S6 | G3/G4/G6 | 缺陷报告、复现、根因、最小修复与回归；事故根因证据 |
| `testing-quality` | S2/S3/S4 | G2/G3/G4 | 测试层级、质量门禁、静态分析、CI 对齐；测试策略与 DoD 证据 |
| `collaboration` | S2/S3/S4/S5/S7 | G2/G3/G4/G5/G7 | 审查深度、意见处理与返工；审查结论与批准记录 |
| `security-compliance` | S0/S1/S2/S3/S4/S5/S6/S7 | G0/G1/G2/G4/G5 | 威胁模型、机密与权限、依赖与供应链、许可证、披露；安全结论与例外记录 |
| `performance` | S1/S2/S4/S6 | G1/G2/G4/G6 | 性能目标、预算、基准与剖析；优化前后数据与回归阈值 |
| `documentation` | S1/S2/S3/S4/S5/S6/S7 | G1/G4/G5/G6/G7 | 需求与设计文档、运行手册、变更记录、收尾报告；一致性与事实证据 |
| `operations` | S2/S5/S6/S7 | G2/G5/G6/G7 | 版本、变更管理、CI/CD、可观测性、事故响应、备份恢复；发布与运维证据 |
| `prompt-engineering` | S1/S2/S4 | G1/G2/G4 | 运行时提示词、输出契约、评测与回归；评测集与退化结论 |
| `mcp-engineering` | S1/S2/S4 | G1/G2/G4 | MCP 服务器与工具、授权范围与验证；连接与安全证据 |

## 2. 阶段覆盖（第 1 节倒排）

- S0 受理：`project-lifecycle`、`planning`、`project-structure`、`security-compliance`
- S1 需求：`project-lifecycle`、`planning`、`project-structure`、`security-compliance`、`performance`
  `documentation`、`prompt-engineering`、`mcp-engineering`
- S2 设计：`project-lifecycle`、`planning`、`architecture-design`、`project-structure`、`api-data`
  `implementation`、`code-style`、`naming`、`concurrency`、`testing-quality`、`collaboration`
  `security-compliance`、`performance`、`documentation`、`operations`、`prompt-engineering`
  `mcp-engineering`
- S3 构建：`project-lifecycle`、`api-data`、`implementation`、`code-style`、`naming`、`comments`
  `concurrency`、`debugging`、`testing-quality`、`collaboration`、`security-compliance`、`documentation`
- S4 验证：`project-lifecycle`、`architecture-design`、`api-data`、`implementation`、`comments`
  `concurrency`、`debugging`、`testing-quality`、`collaboration`、`security-compliance`、`performance`
  `documentation`、`prompt-engineering`、`mcp-engineering`
- S5 发布：`project-lifecycle`、`project-structure`、`collaboration`、`security-compliance`
  `documentation`、`operations`
- S6 运维：`project-lifecycle`、`debugging`、`security-compliance`、`performance`、`documentation`
  `operations`
- S7 收尾：`project-lifecycle`、`project-structure`、`collaboration`、`security-compliance`
  `documentation`、`operations`

## 3. 工件归属

| 工件 | 主责 skill | 共同输入 |
|---|---|---|
| 受理记录 | `project-lifecycle` | `planning`、`security-compliance` |
| 需求说明 | `planning` | `project-lifecycle`、`security-compliance`、`documentation` |
| 计划与待办 | `planning` | `architecture-design`、`project-structure`、`testing-quality`、`operations` |
| 架构与 ADR | `architecture-design` | `api-data`、`project-structure`、`security-compliance` |
| 增量 | 交付团队 | `implementation`、`code-style`、`naming`、`comments`、`implementation`、`concurrency`、`performance` |
| 验证证据包 | `testing-quality` | `collaboration`、`security-compliance`、`performance`、`debugging`、`documentation` |
| 发布记录 | `operations` | `project-structure`、`security-compliance`、`documentation`、`collaboration` |
| 运维手册与事故复盘 | `operations` | `operations`、`security-compliance`、`debugging` |
| 收尾报告 | `project-lifecycle` | `operations`、`documentation`、`operations` |

## 4. 使用方式

- 在 G0 先调用 `project-lifecycle` 确定阶段、风险级别与所需证据，再按上表加载对应 skill。
- 一个阶段可以调用多个 skill；以主责 skill 的结论为主，支持 skill 提供证据或约束。
- 跨阶段 skill 在每次门禁前检查其证据是否仍然有效；过时证据不得复用。
- skill 之间的边界争议按各 skill 的「适用范围与优先级」处理；生命周期归属争议由本 skill 裁定。
- 新增或改名 skill 时，同步更新本表与 `rules/global-user-constraints.md` 的 skill 索引。
