# 第三方声明

维护者：SnowCore8；何时阅读：增删依赖、发布前核对声明时。

## 随制品分发的第三方代码

Qoder 插件、Qwen Code 扩展与 DSH bundle 内置打包后的 MCP 服务器（`mcp/se-mcp.mjs` 与 `mcp/server.mjs`），
其中包含以下运行时依赖：

| 依赖 | 版本 | 许可证 |
| --- | --- | --- |
| @modelcontextprotocol/sdk | 1.32.2 | MIT |
| zod | 4.6.7 | MIT |
| zod-to-json-schema | 3.25.2 | ISC |
| ajv | 8.20.0 | MIT |
| ajv-formats | 3.0.1 | MIT |
| fast-deep-equal | 3.1.3 | MIT |
| fast-uri | 3.1.9 | BSD-3-Clause |
| json-schema-traverse | 1.0.0 | MIT |

独立发布的 `@snowcore8/se-mcp` 以 package.json 声明同一组依赖，由 npm 安装。
构建期使用 esbuild（0.28.2，MIT）生成单文件；esbuild 不随制品分发。

## 开发与 CI 校验依赖

| 依赖 | 版本 | 许可证 | 用途 |
| --- | --- | --- | --- |
| markdown-it-py | 4.3.0 | MIT | `scripts/mdcheck/check.py` 的 Markdown 格式校验 |
| ruff | 0.17.6 | MIT | `scripts/check.sh` 的 Python lint 与格式校验 |
| coverage | 7.17.5 | Apache-2.0 | `scripts/check.sh` 的分支覆盖率门禁 |
| pip-audit | 2.10.1 | Apache-2.0 | `scripts/check.sh` 的 Python 依赖漏洞审计 |

这些依赖不随插件包分发，也不进入任何制品。其余涉及的外部工具（Qoder、Qwen Code、
DeepSeek Harness）由使用者自行安装，其许可证与安全策略由各自项目负责。

本仓库自身的双许可证范围见 [LICENSE](LICENSE)，全文见
[LICENSE-CC-BY-4.0.txt](LICENSE-CC-BY-4.0.txt) 与 [LICENSE-MIT.txt](LICENSE-MIT.txt)。
