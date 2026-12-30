# @snowcore8/digital-human-qoder

本包携带 `digital-human` 的 Qoder 插件 zip 与 `.sha256`，供 `qoderclicn`（国内版）与 `qodercli`（国际版）的 `plugins install` 通过 HTTPS 直接下载。URL 必须以 `.zip` 结尾：

```bash
qoderclicn plugins install \
  https://cdn.jsdelivr.net/npm/@snowcore8/digital-human-qoder@<version>/digital-human-qoder-<version>.zip \
  --scope user
```

包内包含发布 zip、`.sha256`、`LICENSE-CC-BY-4.0.txt`、`LICENSE-MIT.txt`、`THIRD-PARTY-NOTICES.md`、README 与 `package.json`；不包含可执行代码。zip 与对应 `.sha256` 及 GitHub Release 附件一致。
