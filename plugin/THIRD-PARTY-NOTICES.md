# 第三方声明

维护者：SnowCore8。

## 随产物分发的第三方代码

**产物不包含任何第三方运行时依赖。**

## 开发与 CI 校验依赖

| 依赖 | 版本 | 许可证 | 用途 |
| --- | --- | --- | --- |
| markdown-it-py | 4.3.0 | MIT | Markdown 格式校验 |
| ruff | 0.17.6 | MIT | Python lint 与格式检查 |
| coverage | 7.17.5 | Apache-2.0 | 分支覆盖率检查 |
| pip-audit | 2.10.1 | Apache-2.0 | Python 依赖漏洞审计 |
| @biomejs/biome | 2.6.10 | MIT OR Apache-2.0 | JS lint、格式与导入排序 |
| c8 | 12.0.0 | ISC | JS 覆盖率检查 |

这些依赖不随插件包分发，也不进入任何产物。其余涉及的外部工具（Qoder、DeepSeek Harness）由用户自行安装，其许可证与安全策略由各自项目负责。

插件包双许可证范围见 [LICENSE](LICENSE)；全文位于 [LICENSE-CC-BY-4.0.txt](LICENSE-CC-BY-4.0.txt) 与 [LICENSE-MIT.txt](LICENSE-MIT.txt)。
