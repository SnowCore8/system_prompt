# 威胁模型

本文件说明本仓库及发布制品的资产、信任边界、威胁与控制，作为编码变更与发布的安全依据。

本文件适用于编码变更与发布的安全复核，维护者为 SnowCore8。处置流程与报告渠道见 [SECURITY.md](../SECURITY.md)，本文件不替代逐条威胁建模、专业安全评审或扫描证据。

## 在编码变更中的位置

| 环节 | 本文件的作用 | 边界 |
|---|---|---|
| 设计 | 变更前确认资产、边界与受影响控制 | 不替代逐条威胁建模与专业安全评审 |
| 验证 | 核对控制仍在、残余风险已记录 | 不替代扫描输出与测试证据 |
| 发布 | 发布前复核制品、凭据与下载路径 | 不替代发布检查单与校验和核对 |

## 资产

| 资产 | 位置 | 为什么重要 |
|---|---|---|
| 全局智能体行为约束与 14 个编码 skill | `plugin/rules/`、`plugin/skills/` | 进入模型上下文，直接决定智能体行为 |
| hook 与 DSH 提供者代码 | `plugin/shared/scripts/`、`plugin/plugins/` | 在用户机器上以用户权限执行 |
| 发布制品 | 两个 zip、两个 npm 包、SBOM 与 SHA256 | 用户安装的对象；被替换即等于代码被替换 |
| 发布凭据 | GitHub Actions secrets、npm token | 可发布或改写制品 |
| 用户本地状态 | 插件数据目录下的时钟状态文件 | 含会话标识哈希、turn、step 与两次读数时间，不含对话内容 |

## 信任边界

1. 贡献者与维护者 → 仓库：写入并审查全局智能体行为约束、skill、hook 与脚本。
2. 仓库 → CI：GitHub Actions 校验、组装与发布。
3. CI → 制品：`scripts/dist.sh` 生成 zip 与校验和，`release` 工作流发布 npm 包与 Release 附件。
4. 制品 → 用户机器：经 npm、GitHub Release 与插件安装进入用户环境。
5. 宿主 → hook：hook 经 stdin 接收 JSON payload。
6. hook → 模型上下文：在会话启动、提示提交、工具调用前与压缩后恢复时注入文本。

## 威胁与控制

| 编号 | 威胁 | 路径 | 控制 | 残余风险 |
|---|---|---|---|---|
| T1 | 全局智能体行为约束或 skill 被篡改，模型行为被劫持 | 提交、PR、安装包 | `CODEOWNERS` 全路径指派与审查约定；唯一真源与脚本组装；发布前 `scripts/check.sh`；zip 结构校验；npm provenance 与构建来源证明 | 单人维护；制品签名仍未启用 |
| T2 | 制品被替换或降级 | npm、Release、下载链路 | HTTPS；发布 SHA256；SBOM；包内清单版本校验；可复现构建；npm provenance 与构建来源证明 | 用户需自行核对校验和；registry 与 CDN 不受本仓库控制 |
| T3 | hook 收到恶意或畸形输入 | stdin payload | 仅 `JSON.parse`，无 `eval`、无子进程、无网络；非对象载荷直接返回；异常静默且退出码为 0；超时 10 秒 | 宿主自身漏洞不在范围内 |
| T4 | 路径穿越或软链 | 组装、zip、hook 读取 | 组装与包内零软链；zip 校验拒绝软链与缓存；读取限于固定文件名，状态写入限于插件数据目录 | 环境变量可指向任意目录，按用户输入处理 |
| T5 | 凭据泄露 | 提交、日志、CI | gitleaks 全历史扫描（下载二进制按固定 SHA256 校验）；敏感文件忽略与检查；仓库不保存密钥 | token 权限与轮换依赖人工操作 |
| T6 | 依赖供应链投毒 | pip、npm、GitHub Actions | 版本固定与哈希锁定；`pip-audit`；Dependabot；Action 按 SHA 固定；npm 锁文件 | 上游 0day 与投毒仍可能发生 |
| T7 | 注入内容膨胀或降级 | 会话启动与压缩后注入 | 压缩后恢复触发重新注入约束全文；Qoder CLI 由 SessionStart 读取包内规则并去掉表头后注入；提醒与时间在下一次用户提交或工具调用前恢复 | 用户须手动读取全局智能体行为约束 |
| T8 | 本地状态泄露 | 插件数据目录 | 状态文件仅含 session 哈希、turn、step 与两次读数时间，按 session 分文件；无网络调用 | 目录权限由宿主管理 |
| T9 | 发布管线滥用 | tag、workflow、secrets | tag 与版本清单一致性校验；发布工作流仅授予 contents、id-token 与 attestations；npm publish 带 provenance；发布前重跑全量校验 | 维护者账号被攻破时无可信第三方阻断 |

## 信任假设

- 宿主 CLI 与 Node 运行时可信；本仓库不防御宿主自身漏洞或已失陷的用户环境。
- 用户安装本仓库发布的包，并自行核对 SHA256；npm 与 GitHub 的传输层可信。
- `QODER_PLUGIN_ROOT`、`QODER_PLUGIN_DATA`、`DSH_HOME`、`DSH_AGENTS_HOME` 视为用户可控的路径输入；`QODER_CLI`/`QODERCN_CLI` 控制 Qoder CLI 是否注入全文，`SE_TIME_REFRESH_MS` 控制时间读数节流。
- 注入内容只来自包内文件与用户自己的规则文件。

## 复核与更新

- 每个安全相关变更、新增 hook、改变注入路径、新增依赖或新增环境变量时更新本文件。
- 每次发布前复核 T1、T2、T5、T9 的控制是否仍然成立。
- 所有者：维护者；记录位置：本文件与 [SECURITY.md](../SECURITY.md)。
- 安全相关变更交付前核对受影响资产、信任边界、控制与残余风险已更新，并留存复核结论；每次发布前确认 T1、T2、T5、T9 控制成立，且本文件与 `SECURITY.md`、发布检查单一致。
- 新增 hook、环境变量或依赖时确认对应威胁路径与控制已写入本文件，测试覆盖相关控制。
