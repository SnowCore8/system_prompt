# 发布手册

本文件规定本仓库的版本规则、发布步骤、出包、观测、通告与回滚流程。

发布通过 `release` 工作流一次完成：校验、构建 zip、发布 npm 包、生成 SBOM 与构建来源证明、创建 GitHub Release。版本、tag、制品与 npm 包的事实以本文件为准，维护者为 SnowCore8。实际执行以 `.github/workflows/release.yml`、`scripts/dist.sh`、`scripts/install-local.sh` 与当前平台配置为准。

## 发布原则

- 发布前 `scripts/check.sh` 必须通过；未运行的验证写「未运行」。
- 发布到 npm 公共仓库、创建 Release 与推送 tag 都是不可逆操作：已发布的版本不能覆盖，已分发制品无法收回，只能靠弃用与新版本替代。
- 打 tag、推送、npm publish 与创建 Release 前，必须取得用户或维护者的逐次明确同意。一个明确的发布目标同意覆盖该版本的 tag 推送以及随后 `release` 工作流中的 npm publish 与 Release 创建，不覆盖后续版本或其他环境。
- 发布说明写明版本、变更范围、破坏性变更的迁移路径与受影响的使用者。
- 版本清单与 CHANGELOG 分两次提交：版本清单属插件包侧，CHANGELOG 属仓库侧，不混在同一提交。

## 版本规则

- 五个文件的版本一致：`package.json`（仓库工具链）、`plugin/package.json`（DSH bundle）、`plugin/plugins/qoder/.qoder-plugin/plugin.json`、`plugin/npm/qoder/package.json` 与 `package-lock.json` 的根版本。
- 版本用 `node scripts/bump-version.mjs <version>` 一次修改；`scripts/check.sh` 校验一致，`scripts/dist.sh` 校验两包版本且不改写版本。

| 变更 | 版本位 |
|---|---|
| 规范正文或 skill 的语义不兼容变更、目录结构重组 | major |
| 新增 skill、规则条目或兼容的能力扩展 | minor |
| 错别字、链接、脚本缺陷与文档修正 | patch |

## 发布前准备

1. 运行 `scripts/check.sh` 确认「全部通过」；插件校验在装有 `qoderclicn` 的机器上完成。
2. 确定版本位，运行 `node scripts/bump-version.mjs <version>`，在 [CHANGELOG.md](../CHANGELOG.md) 顶部加对应版本节，写明变更范围、受影响的使用者、破坏性变更的迁移路径、回滚方式与已知问题。
3. 确认工作区干净，生成目录未提交，`.gitignore` 覆盖本地配置与制品。

## 发布步骤

1. 提交版本清单（五个文件，含锁文件）为 `release: <version>`；版本清单属插件包侧，不夹带 CHANGELOG。
2. 提交 CHANGELOG 版本节为 `docs(changelog): <version>`；CHANGELOG 属仓库侧，与版本清单分开提交。
3. 确认工作区干净，打注释 tag：`git tag -a v<version> -m "release <version>"`，并推送 `git push origin master --tags`；该推送触发 `release` 工作流。
4. `release` 工作流按当前 `release.yml` 执行：
    - 重跑全量校验并校验 tag 与清单版本一致。
    - 用 `scripts/dist.sh --no-validate --require-tag` 构建两个 zip 与 `.sha256`；CI runner 没有 `qoderclicn`，本地发布前需补跑插件校验。
    - 组装两个 npm 包：DSH 由 `scripts/materialize.sh dsh` 生成；Qoder 包包含 `plugin/npm/qoder/package.json`、`README.md`、zip、`.sha256`、双许可证与 `THIRD-PARTY-NOTICES.md`。
    - 删除 `node_modules` 后生成 SBOM（SPDX 3.0.1 JSON-LD，Syft v1.57.2）并校验 `@context` 与 `specVersion`；生成并验证构建来源证明。
    - 由 `CHANGELOG.md` 对应版本节生成 Release 说明；版本节缺失或为空时在 npm 发布前失败。含「破坏性变更」时说明前部会加迁移提示。
    - 用 `NPM_TOKEN` 以 `--provenance` 发布 DSH 与 Qoder 两个 npm 包；同版本已存在时跳过。
    - 创建 GitHub Release，附上两个 zip、`.sha256`、`THIRD-PARTY-NOTICES.md` 与 SBOM。
    - `release.yml` 未声明 `environment: release`；GitHub 的 `release` environment 当前没有保护规则，tag 推送后工作流直接发布。需要审批门禁时先在平台配置 required reviewers，再在 workflow 声明 environment。
5. 下载两个 zip 与对应 `.sha256` 核对：`for p in qoder dsh; do sha256sum -c "global-agent-behavior-constraints-$p-<version>.sha256"; done`；用 `gh attestation verify <文件> --repo SnowCore8/system_prompt` 核对构建来源证明。
6. npm 是唯一发布通道；GitHub Packages 不是发布目标。
7. 发布完成后运行 `scripts/install-local.sh <version>` 预演，确认后加 `--apply`；脚本安装本机国际版 `qodercli` 与国内版 `qoderclicn`，并删除两侧该插件的旧版本缓存，只保留最新版。

## 发布完成判定

- `release` 工作流成功即视为发布完成：校验、构建、npm publish、SBOM 与 GitHub Release 在同一次运行中完成。
- npm 包附带 provenance，Release 附件带构建来源证明；均可从 GitHub attestations 页面复核。
- 不人工轮询 npm registry；索引传播延迟不属于发布失败。同版本 npm 包已存在时工作流跳过发布步骤。
- 工作流失败时按回滚节处理，并在变更记录中写明失败步骤与后续动作。

## 出包

- `scripts/dist.sh` 只出包，不改写版本；构建归一 mtime、按名称排序并使用 `zip -X`，同一版本同一 tag 的制品可复现；制品名 `global-agent-behavior-constraints-<包名>-<版本>.zip`。
- 默认要求工作区干净；`--allow-dirty` 放行并在文件名加 `-dirty`；浅克隆直接拒绝。
- `--require-tag` 要求 HEAD 正好带有 `v<version>` 注释 tag；按 tag ref 检出被改写为轻量 tag 时脚本会回查远端 tag 对象。
- 默认用 `qoderclicn` 校验组装后的 Qoder 包，缺失时失败；`--no-validate` 跳过校验，CI 发布流水线用它换取可重复构建，发布前须在本地补跑校验。
- 每个包只保留最新制品与校验和；zip 与 `.sha256` 不纳入版本库。
- CI 的 `reproducible` 任务在 UTC 与 Asia/Shanghai 两个时区重建同一提交并比对 SHA256。

## npm zip 直链安装

Qoder 的 HTTPS 直链安装走 npm CDN，URL 必须以 `.zip` 结尾：

```bash
qoderclicn plugins install \
  https://cdn.jsdelivr.net/npm/@snowcore8/global-agent-behavior-constraints-qoder@<version>/global-agent-behavior-constraints-qoder-<version>.zip \
  --scope user
```

`plugin/npm/qoder` 包发布同版本 zip、`.sha256`、双许可证、`THIRD-PARTY-NOTICES.md`、README 与 `package.json`；zip 与 `.sha256` 与 Release 附件一致。DSH bundle 为 `@snowcore8/global-agent-behavior-constraints-dsh`。

## 观测

- 观测对象是工作流步骤、制品与 Release 附件，不是 npm 索引的可见性。
- 发布后核对：两个 zip 与校验和齐全、SBOM 为 SPDX 3.0.1、Release 说明可读、两包版本一致。
- 核对 Release 附件与 npm 包的 provenance/attestation 可验证。
- 仓库不收集使用遥测；安装问题与行为异常来自使用者报告，按 [SECURITY.md](../SECURITY.md) 或普通变更请求处理。

## 通告

- Release 说明由 CHANGELOG 版本节生成，写明版本、变更范围、破坏性变更的迁移路径与受影响的使用者。
- CHANGELOG 版本节只记录可观察变更。
- 弃用先通告后移除：写明弃用版本、替代方案与移除窗口。

## 回滚

- 发布内容有误时先发新的 patch 版本修复，不复用已发布的版本号或重打同一个 tag。
- 已发布的 tag 与 Release 不可变：不删除或移动它们。确需撤回时发布新的 patch 版本并停止支持当前版本。
- 发布失败时在发布前删除尚未对外引用的 tag，修复后重新发布；已发布后不再删除。
- 安全问题的撤回与披露节奏按 [SECURITY.md](../SECURITY.md) 处理。

## 发布检查单

- [ ] `scripts/check.sh` 通过
- [ ] 版本清单与 tag 一致（`node scripts/bump-version.mjs <version>`）
- [ ] 版本清单提交与 CHANGELOG 提交分开，未混装插件包与仓库内容
- [ ] CHANGELOG 已加版本节，破坏性变更写明迁移路径
- [ ] 工作区干净，`scripts/dist.sh --require-tag` 通过
- [ ] 打 tag、推送、npm publish 与创建 Release 已取得逐次同意
- [ ] `release` 工作流成功（含 npm publish 与 GitHub Release）
- [ ] 本机两个 CLI 已安装新版本，旧缓存已清理（`scripts/install-local.sh <version> --apply`）
- [ ] Release 附件包含 zip、`.sha256`、`plugin/THIRD-PARTY-NOTICES.md` 与 SPDX 3.0.1 SBOM
- [ ] npm 包带 provenance，Release 附件带构建来源证明
- [ ] `reproducible` 任务通过（跨时区重建一致）
- [ ] 发布前核对发布检查单、版本清单、CHANGELOG 版本节与跨侧提交拆分，确认 `scripts/check.sh` 全部通过并留存输出
- [ ] 发布后核对两个 zip、校验和、SPDX 3.0.1 SBOM、provenance 与 Release 说明，确认 `reproducible` 任务通过
- [ ] 失败或回滚时记录失败步骤、处理动作与后续版本，确认未复用已发布版本号或移动已发布 tag
