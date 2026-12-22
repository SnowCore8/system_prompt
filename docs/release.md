# 发布手册

**定位**：发布通过 `release` 工作流一次完成的规范手册，规定版本规则、发布步骤、出包、观测、通告与回滚；防止未授权发布、版本不一致或制品不可追溯。

本文件必须适用于版本、tag、制品与 npm 包事实的核对；维护者必须为 SnowCore8；阅读时机必须为切版本、打 tag、出包或回滚发布时。本文件不得替代 `release` 工作流与平台权限配置；流程事实冲突时必须先核对工作流与仓库配置再更新本文件。

## 发布原则

- 发布前 `scripts/check.sh` 必须通过；未运行的验证必须写「未运行」。
- 发布到 npm 公共仓库、创建 Release 与推送 tag 都是不可逆操作：已发布的版本不得覆盖，已分发制品无法收回，必须只能靠弃用与新版本替代。
- 打 tag、推送、npm publish 与创建 Release 前，必须取得维护者或用户的逐次明确同意。
- 发布说明必须写明版本、变更范围、破坏性变更的迁移路径与受影响的使用者。
- 版本清单与 CHANGELOG 必须分两次提交：版本清单属插件包侧，CHANGELOG 属仓库侧，不得混在同一提交。

## 版本规则

- 四个文件的版本必须一致：`plugins/qoder/.qoder-plugin/plugin.json`、仓库根 `package.json`（DSH bundle）、`npm/qoder/package.json` 与 `package-lock.json` 的根版本。
- 版本必须用 `node scripts/bump-version.mjs <version>` 一次修改；`scripts/check.sh` 必须校验一致，`scripts/dist.sh` 必须校验两包版本且不得推导或改写版本。

| 变更 | 版本位 |
|---|---|
| 规范正文或 skill 的语义不兼容变更、目录结构重组 | major |
| 新增 skill、规则条目或兼容的能力扩展 | minor |
| 错别字、链接、脚本缺陷与文档修正 | patch |

## 发布准备

1. 必须运行 `scripts/check.sh`，确认「全部通过」；插件校验必须在装有 `qoderclicn` 的机器上完成。
2. 必须确定版本位，运行 `node scripts/bump-version.mjs <version>`，并在 [CHANGELOG.md](../CHANGELOG.md) 顶部加对应版本节。
3. 必须写明本次发布的变更范围、受影响的使用者、破坏性变更的迁移路径、回滚方式与已知问题。
4. 必须确认工作区干净、生成目录未提交、`.gitignore` 覆盖本地配置与制品。

## 发布步骤

1. 必须运行 `node scripts/bump-version.mjs <version>`，并在 CHANGELOG 顶部加对应版本节。
2. 必须跑 `scripts/check.sh`，确认「全部通过」。
3. 必须提交版本清单（四个文件，含锁文件）为 `release: <version>`；版本清单属插件包侧，不得夹带 CHANGELOG。
4. 必须提交 CHANGELOG 版本节为 `docs(changelog): <version>`；CHANGELOG 属仓库侧，必须与版本清单分开提交。
5. 必须确认工作区干净，打注释 tag：`git tag -a v<version> -m "release <version>"`。
6. 必须推送：`git push origin master --tags`。
7. GitHub Actions 的 `release` 工作流必须完成发布：
    - 必须重跑校验，构建 zip 与 SHA256，把 DSH bundle 与 Qoder zip 安装包以 provenance 发布到 npm 公共 registry。
    - 必须生成 SBOM（SPDX 3.0.1 JSON-LD，Syft v1.57.2）与构建来源证明，把两个 zip、SHA256、`THIRD-PARTY-NOTICES.md` 与 SBOM 挂到 Release；必须需要仓库 secret `NPM_TOKEN`。
    - Release 说明必须由 CHANGELOG 的对应版本节生成；版本节缺失或为空时工作流必须在 npm 发布前失败。
    - 工作流未声明 `environment: release`；GitHub 的 `release` environment 当前没有保护规则，tag 推送后必须直接发布。
    - 发布授权必须以维护者显式打 tag 与推送为准；如需审批门禁，必须先为 environment 配置 required reviewers，再在 `release.yml` 声明 `environment: release`。
8. 必须下载两个 zip 与对应的 `.sha256` 后，用 `for p in qoder dsh; do sha256sum -c "global-agent-behavior-constraints-$p-<version>.sha256"; done` 核对；必须用 `gh attestation verify <文件> --repo SnowCore8/system_prompt` 核对构建来源证明。
9. npm 必须是唯一发布通道；GitHub Packages 不得作为发布目标。
10. 发布完成后必须运行 `scripts/install-local.sh <version>` 预演，确认后必须加 `--apply`；脚本必须安装本机国际版 `qodercli` 与国内版 `qoderclicn`，并删除两侧该插件的旧版本缓存，只保留最新版。

## 发布完成判定

- `release` 工作流成功必须视为发布完成：校验、构建、npm publish、SBOM 与 GitHub Release 必须在同一次运行中完成。
- npm 包必须附带 provenance，Release 附件必须带构建来源证明；均必须可在 GitHub 的 attestations 页面复核。
- 不得人工轮询 npm registry；索引传播延迟不得属于发布失败。
- 工作流失败时必须按回滚节处理，并在变更记录中写明失败步骤与后续动作。

## 出包

- `scripts/dist.sh` 必须只出包，不得改写版本；构建必须归一 mtime、按名称排序并使用 `zip -X`，同一版本同一 tag 的制品必须可复现；制品名必须为 `global-agent-behavior-constraints-<包名>-<版本>.zip`。
- 默认必须要求工作区干净；`--allow-dirty` 可以放行并在文件名加 `-dirty`；浅克隆必须直接拒绝。
- `--require-tag` 必须要求 HEAD 正好带有 `v<version>` 注释 tag。
- 默认必须用 `qoderclicn` 校验组装后的 Qoder 包，缺失时必须失败；`--no-validate` 可以跳过校验，CI 发布流水线必须用它换取可重复构建，发布前必须在本地补跑校验。
- 每个包必须只保留最新制品与校验和；zip 与 `.sha256` 不得纳入版本库。
- CI 的 `reproducible` 任务必须在 UTC 与 Asia/Shanghai 两个时区重建同一提交并比对 SHA256。

## npm zip 直链安装

- Qoder 的 HTTPS 直链安装必须走 npm CDN，URL 必须以 `.zip` 结尾：

  ```bash
  qoderclicn plugins install \
    https://cdn.jsdelivr.net/npm/@snowcore8/global-agent-behavior-constraints-qoder@<version>/global-agent-behavior-constraints-qoder-<version>.zip \
    --scope user
  ```

- `npm/qoder` 必须只承载同版本 zip 与 `.sha256`，内容必须与 Release 附件一致。DSH bundle 必须为 `@snowcore8/global-agent-behavior-constraints-dsh`。

## 观测

- 观测对象必须为工作流步骤、制品与 Release 附件，不得是 npm 索引的可见性。
- 发布后必须核对：两个 zip 与校验和齐全、SBOM 为 SPDX 3.0.1、Release 说明可读、两包版本一致。
- 必须核对 Release 附件与 npm 包的 provenance/attestation 可验证。
- 仓库不得收集使用遥测；安装问题与行为异常必须来自使用者报告，按 [SECURITY.md](../SECURITY.md) 或普通变更请求处理。

## 通告

- Release 说明必须由 CHANGELOG 版本节生成，写明版本、变更范围、破坏性变更的迁移路径与受影响的使用者。
- CHANGELOG 版本节必须只记录可观察变更。
- 弃用必须先通告后移除：必须写明弃用版本、替代方案与移除窗口。

## 回滚

- 发布内容有误时必须先发新的 patch 版本修复，不得复用已发布的版本号或重打同一个 tag。
- 已发布的 tag 与 Release 必须不可变：不得删除或移动它们。确需撤回时必须发布新的 patch 版本并停止支持当前版本。
- 发布失败时必须在发布前删除尚未对外引用的 tag，修复后重新发布；已发布后不得删除。
- 安全问题的撤回与披露节奏必须按 [SECURITY.md](../SECURITY.md) 处理。

## 发布检查单

- [ ] `scripts/check.sh` 通过
- [ ] 版本清单与 tag 一致（`node scripts/bump-version.mjs <version>`）
- [ ] 版本清单提交与 CHANGELOG 提交分开，未混装插件包与仓库内容
- [ ] CHANGELOG 已加版本节，破坏性变更写明迁移路径
- [ ] 工作区干净，`scripts/dist.sh --require-tag` 通过
- [ ] 打 tag、推送、npm publish 与创建 Release 已取得逐次同意
- [ ] `release` 工作流成功（含 npm publish 与 GitHub Release）
- [ ] 本机两个 CLI 已安装新版本，旧缓存已清理（`scripts/install-local.sh <version> --apply`）
- [ ] Release 附件包含 zip、`.sha256` 与 SPDX 3.0.1 SBOM
- [ ] npm 包带 provenance，Release 附件带构建来源证明
- [ ] `reproducible` 任务通过（跨时区重建一致）

## 验收

- 发布前必须逐项核对发布检查单、版本清单、CHANGELOG 版本节与跨侧提交拆分，且确认 `scripts/check.sh` 全部通过并留存输出。
- 发布后必须核对两个 zip、校验和、SPDX 3.0.1 SBOM、provenance 与 Release 说明，且确认 `reproducible` 任务通过。
- 任何失败或回滚必须记录失败步骤、处理动作与后续版本，并确认未复用已发布版本号或移动已发布 tag。
