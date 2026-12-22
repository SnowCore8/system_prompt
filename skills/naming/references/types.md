# 类型与接口命名

**定位**：约束类、结构体、记录、类型别名、接口、抽象基类与泛型参数的命名；防止类型名在边界与领域之间模糊、接口前缀污染其他语言，以及可空性等约束被重复写进名称。

## 命名形态

- 类、结构体、record 与类型别名用单数名词短语：`Invoice`、`OrderItem`、`UserId`。
- 接口命名能力或角色：`Readable`、`UserStore`、`PaymentGateway`；I 前缀仅用于 C# 及其约定要求的语言，不带入 Python、Go 或 Rust。
- 抽象基类用有意义的角色，不用默认的 `Base`：用 `Repository` 或 `Storage` 而非 `BaseRepository`。
- 泛型参数简短且符合惯例：`T`、`TKey`、`TValue`；角色不明显的用描述性名称。

## 边界类型与后缀

- DTO 属于边界类型：`InvoiceDto`、`CreateOrderRequest`、`OrderResponse`；不给领域类型加 `Dto` 后缀。
- 避免 `Impl` 后缀，改用技术或角色：`SqlUserRepository`、`InMemoryUserRepository`。
- 不在类型名中编码可空性或可选性，由类型系统表达。

## 验收

- 类、结构体、record 与类型别名使用单数名词短语，**复数或动词短语即未通过**。
- 接口与 I 前缀符合宿主语言约定，Python、Go 或 Rust 中不出现 I 前缀，**带入跨语言前缀即未通过**。
- DTO 只出现在边界类型上，领域类型不带 `Dto` 后缀，实现名不含 `Impl` 且类型名不编码可空性，**出现即未通过**。
