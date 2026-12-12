# 发布手册

**发布通过 `release` 工作流一次完成**：校验、构建 zip、发布 npm 包、生成 SBOM 与构建来源证明、创建 GitHub Release；版本、tag、制品与 npm 包的事实以本文件为准。

维护者：SnowCore8；何时阅读：切版本、打 tag、出包或回滚发布时。

## 发布原则

- 发布前 `scripts/check.sh` 必须通过；未运行的验证写「未运行」。
- 发布到 npm 公共仓库、创建 Release 与推送 tag 都是不可逆操作：已发布的版本不能覆盖，已分发制品无法收回，只能靠弃用与新版本替代。
- 打 tag、推送、npm publish 与创建 Release 前，必须取得维护者或用户的逐次明确同意。
- 发布说明写明版本、变更范围、破坏性变更的迁移路径与受影响的使用者。
- 版本清单与 CHANGELOG 分两次提交：版本清单属插件包侧，CHANGELOG 属仓库侧，不得混在同一提交。

## 版本规则

- 六个清单的版本必须一致：`plugins/qoder/.qoder-plugin/plugin.json`、`plugins/qwen/qwen-extension.json`、仓库根 `package.json`（DSH bundle）、`npm/qoder/package.json`、`npm/qwen/package.json` 与 `package-lock.json` 的根版本。
- 版本用 `node scripts/bump-version.mjs <version>` 一次修改；`scripts/check.sh` 校验一致，`scripts/dist.sh` 校验三包版本且不推导或改写版本。

| 变更 | 版本位 |
|---|---|
| 规范正文或 skill 的语义不兼容变更、目录结构重组 | major |
| 新增 skill、规则条目或兼容的能力扩展 | minor |
| 错别字、链接、脚本缺陷与文档修正 | patch |

## 发布准备

1. 运行 `scripts/check.sh`，确认「全部通过」；插件校验在装有 `qoderclicn` 的机器上完成。
2. 确定版本位，运行 `node scripts/bump-version.mjs <version>`，在 [CHANGELOG.md](../CHANGELOG.md) 顶部加对应版本节。
3. 写明本次发布的变更范围、受影响的使用者、破坏性变更的迁移路径、回滚方式与已知问题。
4. 确认工作区干净，生成目录未提交，`.gitignore` 覆盖本地配置与制品。

## 发布步骤

1. 运行 `node scripts/bump-version.mjs <version>`，并在 CHANGELOG 顶部加对应版本节。
2. 跑 `scripts/check.sh`，确认「全部通过」。
3. 提交版本清单（六个清单与锁文件）为 `release: <version>`；版本清单属插件包侧，不得夹带 CHANGELOG。
4. 提交 CHANGELOG 版本节为 `docs(changelog): <version>`；CHANGELOG 属仓库侧，与版本清单分开提交。
5. 确认工作区干净，打注释 tag：`git tag -a v<version> -m "release <version>"`。
6. 推送：`git push origin master --tags`。
7. GitHub Actions 的 `release` 工作流完成发布：
    - 重跑校验，构建 zip 与 SHA256，把 DSH bundle、Qoder 与 Qwen 两个 zip 安装包以 provenance 发布到 npm 公共 registry。
    - 生成 SBOM（SPDX 3.0.1 JSON-LD，Syft v1.57.2）与构建来源证明，把三个 zip、SHA256、`THIRD-PARTY-NOTICES.md` 与 SBOM 挂到 Release；需要仓库 secret `NPM_TOKEN`。
    - Release 说明由 CHANGELOG 的对应版本节生成；版本节缺失或为空时工作流在 npm 发布前失败。
    - 工作流未声明 `environment: release`；GitHub 的 `release` environment 当前没有保护规则，tag 推送后直接发布。
    - 发布授权以维护者显式打 tag 与推送为准；如需审批门禁，先为 environment 配置 required reviewers，再在 `release.yml` 声明 `environment: release`。
8. 下载三个 zip 与对应的 `.sha256` 后，用 `for p in qoder qwen dsh; do sha256sum -c "se-governance-$p-<version>.sha256"; done` 核对；用 `gh attestation verify <文件> --repo SnowCore8/system_prompt` 核对构建来源证明。
9. npm 是唯一发布通道；GitHub Packages 不是发布目标。
10. 发布完成后运行 `scripts/install-local.sh <version>` 预演，确认后加 `--apply`；脚本安装本机国际版 `qodercli` 与国内版 `qoderclicn`，并删除两侧该插件的旧版本缓存，只保留最新版。

## 发布完成判定

- `release` 工作流成功即视为发布完成：校验、构建、npm publish、SBOM 与 GitHub Release 在同一次运行中完成。
- npm 包附带 provenance，Release 附件带构建来源证明；均可在 GitHub 的 attestations 页面复核。
- 不人工轮询 npm registry；索引传播延迟不属于发布失败。
- 工作流失败时按回滚节处理，并在变更记录中写明失败步骤与后续动作。

## 出包

- `scripts/dist.sh` 只出包，不改写版本；构建归一 mtime、按名称排序并使用 `zip -X`，同一版本同一 tag 的制品可复现；制品名 `se-governance-<包名>-<版本>.zip`。
- 默认要求工作区干净；`--allow-dirty` 放行并在文件名加 `-dirty`；浅克隆直接拒绝。
- `--require-tag` 要求 HEAD 正好带有 `v<version>` 注释 tag。
- 默认用 `qoderclicn` 校验组装后的 Qoder 包，缺失时失败；`--no-validate` 跳过校验，CI 发布流水线用它换取可重复构建，发布前须在本地补跑校验。
- 每个包只保留最新制品与校验和；zip 与 `.sha256` 不纳入版本库。
- CI 的 `reproducible` 任务在 UTC 与 Asia/Shanghai 两个时区重建同一提交并比对 SHA256。

## npm zip 直链安装

- Qoder 的 HTTPS 直链安装走 npm CDN，URL 必须以 `.zip` 结尾：

  ```bash
  qoderclicn plugins install \
    https://cdn.jsdelivr.net/npm/@snowcore8/se-qoder@<version>/se-governance-qoder-<version>.zip \
    --scope user
  ```

- Qwen 的 zip 从同前缀包下载后安装：

  ```bash
  curl -fLO https://cdn.jsdelivr.net/npm/@snowcore8/se-qwen@<version>/se-governance-qwen-<version>.zip
  qwen extensions install se-governance-qwen-<version>.zip
  ```

- `npm/qoder` 与 `npm/qwen` 只承载同版本 zip 与 `.sha256`，内容与 Release 附件一致。DSH bundle 为 `@snowcore8/se-dsh`。

## 观测

- 观测对象是工作流步骤、制品与 Release 附件，不是 npm 索引的可见性。
- 发布后核对：三个 zip 与校验和齐全、SBOM 为 SPDX 3.0.1、Release 说明可读、三包版本一致。
- 核对 Release 附件与 npm 包的 provenance/attestation 可验证。
- 仓库不收集使用遥测；安装问题与行为异常来自使用者报告，按 [SECURITY.md](../SECURITY.md) 或普通变更请求处理。

## 通告

- Release 说明由 CHANGELOG 版本节生成，写明版本、变更范围、破坏性变更的迁移路径与受影响的使用者。
- CHANGELOG 版本节只记录可观察变更。
- 弃用先通告后移除：写明弃用版本、替代方案与移除窗口。

## 回滚

- 发布内容有误：先发新的 patch 版本修复，不要复用已发布的版本号或重打同一个 tag。
- 已发布的 tag 与 Release 不可变：禁止删除或移动它们。确需撤回时，发布新的 patch 版本并停止支持当前版本。
- 发布失败时，在发布前删除尚未对外引用的 tag，修复后重新发布；已发布后不再删除。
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
- [ ] Release 附件包含 zip、`.sha256` 与 SPDX 3.0.1 SBOM
- [ ] npm 包带 provenance，Release 附件带构建来源证明
- [ ] `reproducible` 任务通过（跨时区重建一致）
