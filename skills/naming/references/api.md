# API 与序列化命名

**定位**：约束跨进程可见的 HTTP 资源、路径、JSON 键与错误码命名；防止同一 schema 混用键大小写、错误码不稳定，以及金额与比率的口径无法从名称判断。

## 资源与路径

- HTTP 资源用复数名词，路径用 kebab-case：`/v1/order-items`；查询参数用 snake_case：`created_after`。
- RPC 方法与 GraphQL 字段遵循各协议的命名习惯：方法名用动词，字段名用 camelCase。

## 字段与错误码

- 每个 schema 只选一种 JSON 键大小写，约定 camelCase 或 snake_case 之一；在边界处映射为代码的大小写，不在一个 schema 中混用。
- 标识符在代码中写作 `<Entity>Id`；HTTP JSON 资源按 schema 选定的大小写映射：snake_case 用 `<entity>_id`、`<event>_at`、`<quantity>_ms`、`<thing>_count`，camelCase 用 `entityId`、`eventAt`、`quantityMs`、`thingCount`。
- 金额用 `<amount>_cents` 并配货币字段；比率用 `_ratio`（0 到 1）或 `_pct`（0 到 100），范围写入名称或文档。
- 错误码稳定且每个原因一个码：`E_SYNC` 这类机器可读形式；对外错误码的目录由 `api-data` 的契约裁定，本文件只裁定码的命名形态。

## 验收

- 同一 API schema 的全部 JSON 键属于同一种大小写，边界映射完整，**混用大小写即不得合并**。
- 金额、比率与时长字段名称分别带 `_cents`、`_ratio`、`_pct` 或 `_ms`，范围已在名称或文档写明，**缺少单位或范围即未通过**。
- 每个失败原因对应一个稳定错误码并已登记在对外契约目录，**一因多码或未登记即不得发布**。
