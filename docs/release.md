# 发布手册

一次发布在 `release` 工作流的一次运行中完成：校验、构建 zip、发布 npm 包、生成 SBOM 与构建来源证明、创建 GitHub Release。版本、标签、产物与 npm 包由本文件治理；维护者为 SnowCore8。实际执行以 `.github/workflows/release.yml`、`scripts/dist.sh`、`scripts/install-local.sh` 与当前平台配置为准。

## 发布原则

- 发布前 `scripts/check.sh` 必须通过；未运行的验证写"未运行"。
- 发布到公开 npm 注册表、创建 Release 与推送标签是不可逆操作：已发布版本不可覆盖，已分发产物不可召回；只能通过弃用与新版本替代。
- 打标签、推送、npm publish 与创建 Release 前必须获得用户或维护者的逐次明确同意。一次明确的发布目标同意覆盖该版本的标签推送以及 `release` 工作流中随后的 npm publish 与 Release 创建；不覆盖后续版本或其他环境。
- 发布说明写明版本、变更范围、破坏性变更的迁移路径与受影响用户。
- 版本清单与 CHANGELOG 分别提交：版本清单按跨侧边界拆成两个连续提交，插件包侧在前、仓库侧在后；CHANGELOG 属于仓库侧并单独提交。

## 版本规则

- 五个文件携带同一版本：根 `package.json`（仓库工具链）、`plugin/` 内 DSH、Qoder 与 npm 载体清单，以及 `package-lock.json` 的根版本。
- 版本通过 `node scripts/bump-version.mjs <version>` 一次修改；`scripts/check.sh` 校验一致性，`scripts/dist.sh` 校验两个包版本且不重写版本。

| 变更 | 版本升级 |
|---|---|
| 规则正文或技能不兼容变更、目录结构重组、包改名 | 主版本 |
| 新技能、规则条目或兼容能力扩展 | 次版本 |
| 拼写、链接、脚本缺陷与文档修复 | 补丁版本 |

## 发布前准备

1. 运行 `scripts/check.sh` 并确认"all passed"；插件校验需在安装 `qoderclicn` 的机器上完成。
2. 决定版本升级，运行 `node scripts/bump-version.mjs <version>`，并在 [CHANGELOG.md](../CHANGELOG.md) 顶部添加对应版本章节，写明变更范围、受影响用户、破坏性变更的迁移路径、回滚方法与已知问题。
3. 确认工作区干净、生成目录未提交、`.gitignore` 覆盖本地配置与产物。

## 发布步骤

1. 提交版本清单：先提交插件包侧三个清单（`plugin/package.json`、`plugin/plugins/qoder/.qoder-plugin/plugin.json`、`plugin/npm/qoder/package.json`），再提交仓库侧根 `package.json` 与 `package-lock.json`；两个提交都不携带 CHANGELOG。
2. 以 `docs(changelog): <version>` 提交 CHANGELOG 版本章节；CHANGELOG 属于仓库侧，与版本清单分开提交。
3. 确认工作区干净，创建注解标签：`git tag -a v<version> -m "release <version>"`，分别推送 `git push origin master` 与 `git push origin v<version>`；标签推送触发 `release` 工作流。
4. `release` 工作流按当前 `release.yml` 执行：
   - 重新运行全量校验并检查标签与清单版本一致。
   - 用 `scripts/dist.sh --no-validate --require-tag` 构建两个 zip 与 `.sha256`；CI 运行器没有 `qoderclicn`，本地发布前必须完成插件校验。
   - 组装两个 npm 包：DSH 由 `scripts/materialize.sh dsh` 生成；Qoder 包包含 `plugin/` 内的 npm 载体清单、README、zip、`.sha256`、两份许可证与第三方声明。
   - 删除 `node_modules` 后生成 SBOM（SPDX 3.0.1 JSON-LD，Syft v1.57.2）并检查 `@context` 与 `specVersion`；生成并验证构建来源证明。
   - 从对应 CHANGELOG 版本章节生成 Release 说明；版本章节缺失或为空时在 npm 发布前失败。包含破坏性变更时在说明前部添加迁移提示。
   - 使用 `NPM_TOKEN` 以 `--provenance` 发布 DSH 与 Qoder 两个 npm 包；同版本已存在时跳过。
   - 创建 GitHub Release，附加两个 zip、`.sha256`、`THIRD-PARTY-NOTICES.md` 与 SBOM。
   - `release.yml` 未声明 `environment: release`；GitHub 的 `release` 环境当前没有保护规则，工作流在标签推送后直接发布。需要审批门禁时先在平台配置必需审阅者，再在工作流中声明环境。
5. 下载两个 zip 与 `.sha256` 并检查：`for p in qoder dsh; do sha256sum -c "digital-human-$p-<version>.sha256"; done`；用 `gh attestation verify <file> --repo SnowCore8/system_prompt` 验证构建来源证明。
6. npm 是唯一发布渠道；GitHub Packages 不是发布目标。
7. 发布后运行 `scripts/install-local.sh <version>` 演练，确认后加 `--apply`；脚本在本机安装国际版 `qodercli` 与国内版 `qoderclicn`，清理两端的旧版本缓存并移除旧包 `project-manager-digital-human` 的安装。

## 发布完成标准

- 发布以 `release` 工作流成功为准：校验、构建、npm 发布、SBOM 与 GitHub Release 在同一次运行中完成。
- npm 包附带 provenance，Release 附件附带构建来源证明；两者可在 GitHub attestations 页面复核。
- 不手工轮询 npm 注册表；索引传播延迟不视为发布失败。同版本 npm 包已存在时工作流跳过发布步骤。
- 工作流失败时按回滚章节处理，并在变更记录中写明失败步骤与后续动作。

## 打包

- `scripts/dist.sh` 只打包不重写版本；构建规范化 mtime、按名称排序并使用 `zip -X`，同版本同标签产物可复现；产物名为 `digital-human-<package name>-<version>.zip`。
- 默认要求工作区干净；`--allow-dirty` 允许脏工作区并在文件名加 `-dirty`；拒绝浅克隆。
- `--require-tag` 要求 HEAD 恰好带 `v<version>` 注解标签；标签引用被重写为轻量标签时脚本会重新查询远端标签对象。
- 默认用 `qoderclicn` 校验组装后的 Qoder 包，缺失时失败；`--no-validate` 跳过校验，CI 发布流水线用其换取可复现构建，本地发布前必须完成校验。
- 每个包只保留最新产物与校验和；zip 与 `.sha256` 不提交到仓库。
- CI 的 `reproducible` 作业（位于 `check.yml`）在 UTC 与 Asia/Shanghai 时区重建同一提交并比较 SHA256。

## npm zip 直链安装

Qoder 的 HTTPS 直链安装经过 npm CDN，URL 必须以 `.zip` 结尾：

```bash
qoderclicn plugins install \
  https://cdn.jsdelivr.net/npm/@snowcore8/digital-human-qoder@<version>/digital-human-qoder-<version>.zip \
  --scope user
```

`plugin/` 内的 npm 载体发布同版本 zip、`.sha256`、两份许可证、`THIRD-PARTY-NOTICES.md`、README 与 `package.json`；zip 与 `.sha256` 和 Release 附件一致。DSH 组合包为 `@snowcore8/digital-human-dsh`。

## 可观测性

- 观察对象是工作流步骤、产物与 Release 附件，不是 npm 索引可见性。
- 发布后检查：两个 zip 与校验和完整、SBOM 为 SPDX 3.0.1、Release 说明可读、两个包版本一致。
- 检查 Release 附件与 npm 包的 provenance/attestation 可验证。
- 仓库不采集使用遥测；安装问题与行为异常来自用户报告，按 [SECURITY.md](../SECURITY.md) 或普通变更请求处理。

## 通知

- Release 说明由 CHANGELOG 版本章节生成，写明版本、变更范围、破坏性变更的迁移路径与受影响用户。
- CHANGELOG 版本章节只记录可观察变化。
- 弃用先通知后移除：写明弃用版本、替代方案与移除窗口。

## 回滚

- 已发布内容有误时先用新的补丁版本修复；不复用已发布版本号，不重建同一标签。
- 已发布标签与 Release 不可变：不删除、不移动。确需撤回时发布新补丁版本并停止支持当前版本。
- 发布失败时，在尚未被外部引用前删除标签，修复后重新发布；发布后不删除。
- 安全问题的撤回与披露节奏遵循 [SECURITY.md](../SECURITY.md)。

## 发布清单

- [ ] `scripts/check.sh` 通过
- [ ] 版本清单与标签一致（`node scripts/bump-version.mjs <version>`）
- [ ] 版本清单提交与 CHANGELOG 提交分开；插件包与仓库内容不混合
- [ ] 已添加 CHANGELOG 版本章节，破坏性变更写明迁移路径
- [ ] 工作区干净，`scripts/dist.sh --require-tag` 通过
- [ ] 已获得打标签、推送、npm publish 与创建 Release 的逐次同意
- [ ] `release` 工作流成功（包含 npm publish 与 GitHub Release）
- [ ] 本机两个 CLI 均已安装新版本且旧缓存已清理（`scripts/install-local.sh <version> --apply`）
- [ ] Release 附件包含 zip、`.sha256`、`plugin/` 内第三方声明与 SPDX 3.0.1 SBOM
- [ ] npm 包附带 provenance，Release 附件附带构建来源证明
- [ ] `reproducible` 作业通过（跨时区重建一致）
- [ ] 失败或回滚时记录失败步骤、处理动作与后续版本，并确认未复用已发布版本号、未移动已发布标签
