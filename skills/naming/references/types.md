# 类型与接口命名

**定位**：面向定义或审查类、结构体、记录、类型别名、接口、抽象基类与泛型参数的开发者与审查者；本文件约束这些类型的名称形态与后缀，防止类型名在边界与领域之间模糊、接口前缀污染其他语言，以及可空性等约束被重复写进名称，成功判据是类型名使用单数名词短语、后缀只表达角色或边界，且约束由类型系统而非名称表达。

## 命名形态

- 类、结构体、record 与类型别名必须使用单数名词短语，如 `Invoice`、`OrderItem`、`UserId`。
- 接口必须命名能力或角色，如 `Readable`、`UserStore`、`PaymentGateway`。
- I 前缀仅用于 C# 及其约定要求的语言，**不得带入 Python、Go 或 Rust**。
- 抽象基类必须使用有意义的角色，**不使用默认的 `Base`**：用 `Repository` 或 `Storage` 而非 `BaseRepository`。
- 泛型参数必须简短且符合惯例，如 `T`、`TKey`、`TValue`；角色不明显的用描述性名称。

## 边界类型与后缀

- DTO 属于边界类型，必须使用 `InvoiceDto`、`CreateOrderRequest`、`OrderResponse` 这类名称。
- 领域类型**不得加 `Dto` 后缀**。
- 实现名**不得使用 `Impl` 后缀**，改用技术或角色，如 `SqlUserRepository`、`InMemoryUserRepository`。
- 类型名**不得编码可空性或可选性**，由类型系统表达。

## 示例

| 写法 | 示例 | 原因 |
|---|---|---|
| 好 | `Invoice`、`OrderItem`、`SqlUserRepository`、`CreateOrderRequest` | 单数名词表达领域与角色，边界类型显式标注 |
| 差 | `Invoices`、`IUserStore`（Python）、`UserRepositoryImpl`、`MaybeInvoice` | 复数、跨语言 I 前缀、`Impl` 后缀、名称编码可空性 |
| 边界 | C# 项目中的 `IUserStore` | I 前缀仅在该语言约定要求时允许 |

## 不确定性处理

- 无法确定符号属于领域类型还是边界类型时，先查模块层级与公开面；仍无法确认的，在交付中标注假设并请用户确认，**不得默认添加 `Dto` 后缀**。

## 验收

- 类、结构体、record 与类型别名使用单数名词短语，**复数或动词短语即未通过**。
- 接口与 I 前缀符合宿主语言约定，Python、Go 或 Rust 中不出现 I 前缀，**带入跨语言前缀即未通过**。
- DTO 只出现在边界类型上，领域类型不带 `Dto` 后缀，实现名不含 `Impl` 且类型名不编码可空性，**出现即未通过**。
