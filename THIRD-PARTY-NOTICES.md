# 第三方声明

维护者：SnowCore8；何时阅读：增删依赖、发布前核对声明时。

## 随制品分发的第三方代码

**制品不包含第三方运行时依赖**。

## 开发与 CI 校验依赖

| 依赖 | 版本 | 许可证 | 用途 |
| --- | --- | --- | --- |
| markdown-it-py | 4.3.0 | MIT | `scripts/mdcheck/check.py` 的 Markdown 格式校验 |
| ruff | 0.17.6 | MIT | `scripts/check.sh` 的 Python lint 与格式校验 |
| coverage | 7.17.5 | Apache-2.0 | `scripts/check.sh` 的分支覆盖率检查 |
| pip-audit | 2.10.1 | Apache-2.0 | `scripts/check.sh` 的 Python 依赖漏洞审计 |
| @biomejs/biome | 2.6.9 | MIT OR Apache-2.0 | `scripts/check.sh` 的 JS lint、格式与导入排序 |
| c8 | 12.0.0 | ISC | `scripts/check.sh` 的 JS 覆盖率检查 |

这些依赖不随插件包分发，也不进入任何制品。其余涉及的外部工具（Qoder、Qwen Code、DeepSeek Harness）由使用者自行安装，其许可证与安全策略由各自项目负责。

本仓库自身的双许可证范围见 [LICENSE](LICENSE)，全文见 [LICENSE-CC-BY-4.0.txt](LICENSE-CC-BY-4.0.txt) 与 [LICENSE-MIT.txt](LICENSE-MIT.txt)。
