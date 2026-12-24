# API 与序列化命名

**定位**：面向设计或审查跨进程 API 与序列化契约的接口设计者与审查者；本文件约束 HTTP 资源、路径、JSON 键、错误码以及金额、比率与时长字段的命名形态，防止同一 schema 混用键大小写、错误码不稳定，以及金额与比率的口径无法从名称判断，成功判据是同一 schema 键风格一致、每个失败原因对应一个已登记错误码，且金额与比率单位可从名称或文档读出。

## 资源与路径

- HTTP 资源必须使用复数名词，路径使用 kebab-case，如 `/v1/order-items`。
- 查询参数必须使用 snake_case，如 `created_after`。
- RPC 方法与 GraphQL 字段必须遵循各自协议的命名习惯：方法名用动词，字段名用 camelCase。

## 字段与错误码

- 每个 schema 只选一种 JSON 键大小写（camelCase 或 snake_case 之一），**同一 schema 不得混用**。
- 边界处必须把 JSON 键映射为代码的大小写，**不得在代码层沿用另一套大小写**。
- 标识符在代码中必须写作 `<Entity>Id`，HTTP JSON 资源按 schema 选定的大小写映射：snake_case 用 `<entity>_id`、`<event>_at`、`<quantity>_ms`、`<thing>_count`，camelCase 用 `entityId`、`eventAt`、`quantityMs`、`thingCount`。
- 金额字段必须以最小货币单位整数存储并在名称中体现单位（snake_case 用 `<amount>_cents`，camelCase 用 `<amount>Cents`），并配货币字段。
- 比率字段必须使用 `_ratio`（范围 0 到 1）或 `_pct`（范围 0 到 100），范围写入名称或文档。
- 错误码必须稳定且每个原因一个码，使用 `E_SYNC` 这类机器可读形式。
- 对外错误码的目录由 `api-data` 的契约裁定，本文件只裁定码的命名形态。

## 示例

| 写法 | 示例 | 原因 |
|---|---|---|
| 好 | snake_case schema：`order_id`、`amount_cents`、`discount_ratio`、`latency_ms` | 同 schema 大小写一致，单位与范围可见 |
| 差 | 同一响应同时出现 `orderId` 与 `created_at` | 同一 schema 混用两套键大小写 |
| 边界 | camelCase schema：`entityId`、`eventAt`、`quantityMs` | 采用另一套大小写但内部一致，仍须在边界映射 |

## 不确定性处理

- schema 大小写或对外契约目录无法确认时，先查现有 schema 与契约文档；仍无法确认的，在交付中标注假设并请求确认，**不得静默混用两种大小写**。

## 验收

- 同一 API schema 的全部 JSON 键属于同一种大小写，边界映射完整，**混用大小写即不得合并**。
- 金额、比率与时长字段名称分别带 `_cents`、`_ratio`、`_pct` 或 `_ms`，范围已在名称或文档写明，**缺少单位或范围即未通过**。
- 每个失败原因对应一个稳定错误码并已登记在对外契约目录，**一因多码或未登记即不得发布**。
