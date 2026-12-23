# 数据库与配置命名

**定位**：约束数据库表列索引、环境变量、CLI 标志、配置键与前端及可观测性字段命名；防止跨系统可见名称形态不一致、配置键在不同环境漂移，以及日志与指标字段无法聚合。

## 数据库

- 表名用复数 snake_case：`order_items`；列名用单数 snake_case：`created_at`、`customer_id`。
- 主键用 `id`，外键用 `<表名单数>_id`；索引与约束按引擎与约束类型使用可区分前缀，如 `idx_`、`uq_`、`fk_`、`ck_`、`pk_`：`idx_orders_customer_id`、`uq_users_email`。

## 配置

- 环境变量用带应用前缀的 UPPER_SNAKE_CASE：`APP_DATABASE_URL`；名称不包含机密值。
- CLI 标志用 kebab-case：`--dry-run`、`--output-format`；短标志与长标志一一对应并保持一致。
- 配置键使用与所在格式匹配的大小写；同一个键在所有环境与文档中使用同一个名称。

## 前端与可观测性

- CSS 类用 kebab-case 或 BEM：`order-item__price--discounted`；i18n 键用点分隔小写：`orders.list.empty`。
- 日志、事件与指标字段用稳定的 snake_case，事件名用 `object.action` 形式，指标名带单位后缀。

## 验收

- 迁移文件中的表名用复数、列名用单数，索引与各类约束按引擎与类型使用可区分前缀（如 `idx_`、`uq_`、`fk_`、`ck_`、`pk_`），**前缀混用或与引擎约定冲突即不得合并**。
- 同一配置键在所有环境与文档中同名，环境变量带应用前缀且不含机密值，**任一环境不同名或泄露凭据即未通过**。
- 日志、事件与指标字段为 snake_case，事件名为 `object.action`，指标名带单位后缀，**缺少分段或单位即不得上线**。
