# 实践与审查

## 1. 实践与审查

### 1.1 工作流

1. 分类产物：文件、目录、包、类型、函数、变量、常量、API 字段、数据库对象、配置键、测试、提交、分支、标签或资产。
2. 以项目领域语言命名概念，先查命名表与术语表；未收录的新术语在第二处使用前登记。
3. 从语法形式表选择形式，再为产物与语言选择大小写；覆盖规则见 `语言与框架的维度文件`。
4. 检查冲突、对称性、长度、可读性（能否读出声）、可搜索性，以及有误导性的编码。
5. 需要重命名时，陈述证据、列出引用、选择别名或弃用路径与回滚点，核对 diff，更新测试与文档并运行 lint。

### 1.2 项目命名表

项目启动时创建此表，保存于仓库中，并在术语扩散前先行增加一行；术语解释归项目术语表，本表只维护名称与命名约束。

| 术语 | 规范名称 | 避免 | 大小写 | 命名表维护人 |
|---|---|---|---|---|
| invoice | `Invoice` | bill、statement | PascalCase | billing |
| customer | `Customer` | client、buyer、account | PascalCase | CRM |
| amount | `amount_cents` | amount、total | snake_case | billing |

### 1.3 大小写矩阵

下列默认值与语言无关。`语言与框架的维度文件` 按语言与框架覆盖这些默认值。

| 产物 | 默认大小写 | 示例 |
|---|---|---|
| 包、命名空间 | 小写，点分隔 | `com.example.billing`, `app.users` |
| 模块 | snake_case 或全小写 | `user_repository.py`, `billing` |
| 目录 | kebab-case 或全小写 | `order-items/`, `users/` |
| 源文件 | 与语言及主要导出匹配 | `user_repository.py`, `UserRepository.java` |
| 类型、类、结构体、record | PascalCase | `UserRepository`, `OrderItem` |
| 接口、协议 | PascalCase，体现能力或角色 | `UserStore`, `PaymentGateway`, C# 中的 `IUserStore` |
| 枚举类型 | PascalCase，单数 | `OrderStatus` |
| 枚举成员 | UPPER_SNAKE 或 PascalCase | `PENDING`, `Pending` |
| 函数、方法 | camelCase 或 snake_case | `listActiveUsers`, `list_active_users` |
| 变量、参数、字段 | camelCase 或 snake_case | `activeUsers`, `active_users` |
| 常量 | UPPER_SNAKE_CASE | `MAX_RETRY_COUNT` |
| 布尔值 | `is`/`has`/`can`/`should`/`needs` + 形容词 | `isEnabled`, `hasChildren`, `canRetry` |
| 测试函数 | 行为加条件 | `test_list_orders_returns_empty_for_new_user` |
| 测试文件 | 被测单元名 + 语言测试标记 | `<unit>_test.py`, `<Unit>Test.java`, `<unit>.test.ts` |
| 数据库表 | 复数 snake_case | `order_items` |
| 数据库列 | 单数 snake_case | `created_at`, `customer_id` |
| 索引、约束 | 带前缀的 snake_case | `idx_orders_customer_id`, `uq_users_email` |
| API 路径 | 复数 kebab-case | `/v1/order-items` |
| JSON 字段 | 每个 schema 一种大小写，通常 camel 或 snake | `createdAt`, `created_at` |
| 环境变量 | 带应用前缀的 UPPER_SNAKE_CASE | `APP_DATABASE_URL` |
| CLI 标志 | kebab-case | `--dry-run`, `--output-format` |
| CSS 类 | kebab-case 或 BEM | `order-item__price--discounted` |
| i18n 键 | 点分隔小写 | `orders.list.empty` |
| 提交类型 | 小写 | `feat`, `fix`, `refactor`, `docs` |
| 分支 | `type/short-description` | `feat/order-export` |
| 发布标签 | 带 `v` 前缀的 SemVer | `v1.4.0` |

### 1.4 语法形式

| 概念 | 形式 | 示例 |
|---|---|---|
| 动作 | 动词短语 | `sendInvoice`, `parseConfig` |
| 谓词 | 布尔形容词 | `isExpired`, `hasAccess` |
| 资源或实体 | 单数名词 | `Invoice`, `Customer` |
| 集合 | 复数名词 | `invoices`, `activeUsers` |
| 映射 | 名词加 `by` 键 | `invoicesById`, `priceBySku` |
| 工厂、构建器与仓库 | `XFactory` 或 `createX`、`XBuilder`、`XRepository` | `InvoiceFactory`, `InvoiceBuilder`, `InvoiceRepository` |
| 服务、适配器与网关 | 仅真正的领域服务用 `XService`；外部集成用 `XAdapter`、`XGateway` | `BillingService`, `StripeAdapter`, `PaymentGateway` |
| DTO 或线上模型 | `XDto`、`XRequest`、`XResponse` | `InvoiceDto`, `CreateOrderRequest` |
| 错误 | `XError` 或 `XException` | `InvoiceNotFoundError` |
| 选项、配置与结果 | `XOptions`、`XConfig`、`XResult`、`XOutcome` | `RetryOptions`, `PaymentResult` |
| 标识符 | 代码 `<Entity>Id`；存储与 HTTP JSON 资源标识 `<entity>_id` | `CustomerId`, `customer_id` |
| 时间戳 | `<event>_at` | `created_at`, `paid_at` |
| 时长与计数 | `<quantity>_ms`、`_s`；`<thing>_count` | `timeout_ms`, `retry_count` |
| 金额 | `<amount>_cents` 加货币 | `total_cents`, `currency` |
| 比率或百分比 | `_ratio`（0-1）或 `_pct`（0-100） | `success_ratio`, `discount_pct` |

### 1.5 反模式

| 阶段 | 反模式 | 为什么失败 | 修复 |
|---|---|---|---|
| S2 | `data`、`info`、`item`、`obj`、`temp`、`foo`、`bar` | 未表达任何信息，迫使读者阅读函数体。 | 命名概念本身：`invoice`、`parseResult`、`pendingJobs`。 |
| S2 | `Manager`、`Helper`、`Util`、`Common`、`Base` | 掩盖职责，并吸引不相关的代码。 | 命名角色：`BillingService`、`RetryPolicy`、`PathFormatter`。 |
| S2 | 同一概念使用 `client` / `customer` / `buyer` | 读者无法判断三者是否存在区别。 | 选定一个领域术语，禁用其余说法。 |
| S3 | `userObj`、`strName`、`arrItems` | 编码了类型，重构后立即过时。 | `user`、`name`、`items`。 |
| S3 | `notReady`、`disableCache`、`isNotUnavailable` | 否定式名称迫使每个读取点反向理解。 | `isReady`、`cacheEnabled`、`isAvailable`。 |
| S3 | `usr`、`cfg`、`mgr`、`btn`、`msg` | 节省三个字符，增加一次查找。 | `user`、`config`、`manager`、`button`、`message`。 |
| S3 | `UserServiceImpl` | 泄露实现，并增加噪声。 | `SqlUserRepository`、`StripePaymentGateway`。 |
| S3 | 跨层或跨语言混用大小写与前缀（`userId` 与 `user_id`，Python 中的 `IUserStore`） | 破坏搜索与机械化重构，并把一种语言的约定带入另一种。 | 每层用一种大小写，边界处映射；`I` 前缀仅用于 C#。 |
| S3 | `user2`、`newUser`、`tempUser` | 带编号或时间性的名称立即过时。 | `importedUser`、`pendingUser`、`user`。 |
| S3 | 布尔值命名为 `flag`、`status`、`check` | 含义含糊，类型亦常常错误。 | `hasExported`、`isReady`、`isValid`。 |
| S3 | 仅使用 `do`、`handle`、`process`、`run` | 未说明处理何种对象或产出何种结果。 | `handlePaymentFailure`、`processRefund`、`runMigration`。 |
| S4 | 公开名称直接改名，无别名或弃用路径 | 调用方无从迁移，改名等同破坏契约。 | 提供别名并记录移除条件，按 G2 重新确认。 |

### 1.6 审查清单

计划与命名表（G2）：

- [ ] 术语与命名表或术语表一致，新术语已登记禁用同义词。
- [ ] 大小写与语法形式同语言及产物匹配，跨层映射只发生在边界。
- [ ] 重命名有证据、引用清单、别名或弃用路径与回滚顺序。

构建（G3）：

- [ ] 不存在同义词、冲突、容易混淆的近似名称或未加限定的泛化词。
- [ ] 名称可读出声且足够独特便于搜索；长度与作用域匹配，未编码类型或实现。
- [ ] 布尔值为肯定式且确为布尔类型；集合为复数，映射写明其键。
- [ ] 单位、时间、金额、比率与范围均显式；异步、错误、测试与 API 约定与所用技术栈匹配。
- [ ] 文件名与主要导出或职责匹配；数据库、API、配置与日志名称在各层之间一致。
- [ ] 缩写均在允许清单中；对称配对使用相同的词；未在授权范围之外重命名。

验证与发布（G4/G5）：

- [ ] 公开重命名具有弃用或别名路径，引用、测试、文档、fixture 与快照均已更新。
- [ ] 命名表与 GitHub 标签词表已更新且与新增标识符一致；命名 lint 通过；发布标签与发布说明名称一致。

### 1.7 示例

<example>
场景：跨层命名一个新的 HTTP 资源。
做法：数据库表为 `orders`，列为 `customer_id`，主键为 `id`，索引为 `idx_orders_customer_id`；API 路径为
`/v1/orders`，查询参数为 `created_after`；JSON 字段为 `created_at`、`is_paid`；TypeScript 类型为 `Order`，
函数为 `listOrders`，布尔值为 `isPaid`；测试为 `list_orders_test` 或 `listOrders.test.ts`。
</example>

<example>
场景：重命名一个布尔值或数量值。
做法：将 `notDisabled` 改为 `isEnabled`，将 `flag` 改为 `hasExported`；可空布尔值改为三态枚举
（`Visibility.PUBLIC`、`Visibility.PRIVATE`、`Visibility.UNLISTED`），不得保留 `isPublic: boolean | null`。
将 `timeout` 改为 `timeout_ms`，将 `amount` 改为 `amount_cents` 加 `currency`，并在命名表中记录 `discount_pct`
（0-100）或 `discount_ratio`（0-1）的范围。
</example>
