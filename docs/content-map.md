# 内容地图

本文件记录套件的内容层级与 19 个 skill 的主责。唯一真源见 [AGENTS.md](../AGENTS.md)。逐 skill 的
主责阶段与门禁以 `project-lifecycle` 的 `references/mappings.md` 为准，本表是其镜像并由契约测试守护。

## 内容层级

| 层 | 内容 | 载体 |
|---|---|---|
| 全局用户约束 | 8 阶段与 8 门禁的不可跳过判定、五组横向不变量 | `rules/global-user-constraints.md` |
| 生命周期层 | 阶段活动、门禁判据、风险分级、角色、工件、度量、组合 | `skills/project-lifecycle/` |
| 专业 skill 层 | 各阶段的规则、维度与检查表 | 其余 23 个 skill |
| MCP | 风险分级、门禁与生命周期模板工具 | `mcp/` |

## 19 个 skill 的主责

| skill | 主责阶段 | 门禁 | 主责内容 |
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

每个 skill 的完整阶段契约见其 `references/lifecycle.md`；提示词台账见 [prompt-inventory.md](prompt-inventory.md)。
