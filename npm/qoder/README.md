# @snowcore8/global-agent-behavior-constraints-qoder

**定位**：本 npm 包只承载 `global-agent-behavior-constraints` 的 Qoder 插件 zip 与 `.sha256`；防止安装方从错误地址获取制品或因直链后缀错误导致安装失败。

本包必须适用于 `qoderclicn`（CN）与 `qodercli`（国际版）的 `plugins install` HTTPS 直链安装；不得包含可执行代码。直链 URL 必须以 `.zip` 结尾：

```bash
qoderclicn plugins install \
  https://cdn.jsdelivr.net/npm/@snowcore8/global-agent-behavior-constraints-qoder@<版本>/global-agent-behavior-constraints-qoder-<版本>.zip \
  --scope user
```

包内必须只包含 zip、`.sha256`、`LICENSE-CC-BY-4.0.txt`、`LICENSE-MIT.txt` 与 `THIRD-PARTY-NOTICES.md`。

## 验收

- 安装前必须确认 URL 以 `.zip` 结尾且版本与 zip 文件名一致。
- 包内容必须与 `package.json` 的 `files` 字段一致，且 zip 校验和匹配 `.sha256`。
- 安装后必须按根 README 的安装后确认项核对 Rules 组件或 `SessionStart` 注入。
