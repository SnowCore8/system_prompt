# 数据库与配置命名

面向设计数据库表、配置项、CLI 标志与前端及可观测性字段的开发者与审查者；本文件约束这些跨系统可见名称的形态，防止数据库与配置名称形态不一致、配置键在不同环境漂移，以及日志与指标字段无法聚合，成功判据是表列索引前缀可区分、同一配置键在所有环境同名，且日志、事件与指标字段可按统一名称检索。

## 数据库

- 表名必须使用复数 snake_case，如 `order_items`。
- 列名必须使用单数 snake_case，如 `created_at`、`customer_id`。
- 主键必须使用 `id`，外键必须使用 `<表名单数>_id`。
- 索引与约束必须按引擎与约束类型使用可区分前缀（如 `idx_`、`uq_`、`fk_`、`ck_`、`pk_`），如 `idx_orders_customer_id`、`uq_users_email`。

## 配置

- 环境变量必须使用带应用前缀的 UPPER_SNAKE_CASE，如 `APP_DATABASE_URL`。
- 环境变量名称**不得包含机密值**。
- CLI 标志必须使用 kebab-case，如 `--dry-run`、`--output-format`。
- 短标志与长标志必须一一对应并保持一致。
- 配置键必须使用与所在格式匹配的大小写。
- 同一个配置键必须在所有环境与文档中使用同一个名称。

## 前端与可观测性

- CSS 类必须使用 kebab-case 或 BEM，如 `order-item__price--discounted`。
- i18n 键必须使用点分隔小写，如 `orders.list.empty`。
- 日志、事件与指标字段必须使用稳定的 snake_case。
- 事件名必须使用 `object.action` 形式。
- 指标名必须带单位后缀。

## 示例

| 写法 | 示例 | 原因 |
|---|---|---|
| 好 | `order_items`、`customer_id`、`idx_orders_customer_id`、`APP_DATABASE_URL`、`orders.list.empty` | 表列单复数与前缀可区分，配置键可跨环境同名 |
| 差 | 表 `OrderItem`、外键 `customer`、索引 `orders_customer_index` | 表名非复数 snake_case，外键与索引前缀不可按类型区分 |
| 边界 | `ORDER_TIMEOUT_MS` 与 `order_timeout_ms` 分属环境变量和配置键 | 各自符合所在格式的大小写，但同一配置在不同环境仍需同名 |

## 边界情况

- 数据库引擎约定或配置键所在格式无法确认时，先查现有迁移与配置文件；仍无法确认的，在交付中标注假设，**不得同时套用多套命名形态**。
