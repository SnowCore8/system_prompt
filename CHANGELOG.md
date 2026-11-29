# 变更日志

本文件只记录可观察变更；来源、取证与新旧对照不写入说明性文档。

## 未发布

- 修复 `@snowcore8/se-mcp` 独立发布包缺少 `rules/` 与 `skills/` 资源：新增 `scripts/materialize.sh mcp`
  组装目标，发布工作流改为发布组装后的目录；`scripts/check.sh` 校验包内资源并做加载冒烟。
- MCP 服务器版本改为读取 `package.json`，`serverInfo.version` 随清单一致并由测试断言。
- 文档更正：Qoder CN 的 MCP 配置路径为 `~/.qoder-cn/settings.json`、国际版 CLI 命令与 Defer 决定说明；
  README 的 hooks 描述与 1.1.0 后的实际注入行为一致。
- 提示词台账的排除场景列改为与各 skill description 的「不适用于」逐项同步，并加契约测试；
  `planning-estimation` 的 description 引用改为反引号格式。

## 1.1.1（2026-11-30）

- 修复发布清单未包含 `mcp/package.json`：1.1.0 的发布工作流在 MCP 步骤以旧版本 1.0.0 重复发布而失败。
- `scripts/bump-version.mjs` 与 `scripts/check.sh` 同步校验 `mcp/package.json` 及 `package-lock.json` 的
  workspace 版本。

## 1.1.0（2026-11-30）

- Qoder 插件清单声明 `"rules": "./rules/"`；Qoder IDE 以 Rules 组件加载治理章程，`SessionStart` 不再注入全文。
- Qoder hook 移除全文注入、sha256 去重与 64 KiB 判断，只保留提醒、时间与压缩后提醒；删除
  `shared/scripts/lib/qoder.js` 与 `shared/scripts/lib/paths.js`。
- 三端章程入口按宿主解析能力拆分：Qoder rules 与 Qwen 项目入口前置平台 front matter；Qwen `constraints/`
  与 DSH `rules/` 使用无头正文。
- Qoder CLI 1.1.99 忽略 `rules` 清单字段，该版本只有提醒与时间，没有章程全文；需升级 CLI 或使用 IDE。

## 1.0.0（2026-11-28）

- 全新一代：se-governance（软件工程治理套件）取代旧代 global-user-constraints。
- 治理章程重写：8 阶段全生命周期（S0 受理–S7 收尾，门禁 G0–G7）；规则编号改为域前缀体系
  （SEC/AUT/IRR/HON/INT/GAT/EXE/CHG/UNC/OUT）。
- skill 体系重建：24 个（生命周期主链 8 个、编码维度 13 个、智能体工程 3 个），每个带阶段职责、
  门禁证据与维度索引。
- 新增 MCP 服务器 `@snowcore8/se-mcp`：8 个工具（条款审查、风险分级、门禁记录、skill 索引、阶段建议、
  变更评估、发布检查单、复盘模板）。
- hooks、scripts、workflows 全部重写：Markdown 校验器迁至 `scripts/mdcheck`；出包产物更名
  `se-governance-<包>-<版本>.zip`；npm 包名改为 `@snowcore8/se-{dsh,qoder,qwen,mcp}`。
- 旧代包 `@snowcore8/{qoder,qwen,dsh}-global-user-constraints` 弃用，保留在 npm 但不再更新。
- 24 个 skill 的正文与 references 完成逐句语义审查：跨 skill 重复规则改为指向单一管辖方，模糊措辞
  全部可判定化，门禁决定与章程六种决定对齐；skill description 以 UTF-8 字节计不超过 1KB 并固化为契约测试。
- `constraints-check` 命令补齐 frontmatter，修复 Qoder 插件校验告警。
