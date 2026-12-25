# 函数与方法命名

面向编写或审查函数、方法、谓词与回调的开发者与审查者；本文件约束函数命名形态与专有角色后缀，防止名称与动作不匹配、动词笼统掩盖职责，以及角色后缀不一致使调用方无法区分工厂、仓库与适配器，成功判据是每个函数名能读出动作或谓词，角色其后缀与承担职责一致。

## 命名形态

- 动作必须使用动词短语，如 `sendInvoice`、`parseConfig`。
- 一个名称必须对应一个动作；`do`、`handle`、`process` 后必须带对象。
- 谓词必须使用布尔形容词，如 `isExpired`、`hasAccess`。
- 非布尔值**不得使用** `isX` 形式。
- 回调与事件处理器的命名必须遵循语言约定；语言不惯用时，**不得加 `Async` 后缀**。

## 专有角色后缀

- 工厂与构建器必须使用 `createX`、`XBuilder` 形式。
- 仓库必须使用 `XRepository` 形式。
- 真正的领域服务必须使用 `XService` 形式，外部集成必须使用 `XAdapter`、`XGateway` 形式。
- 错误必须使用 `XError` 或 `XException` 形式。
- 选项、配置与结果必须使用 `XOptions`、`XConfig`、`XResult` 形式。

## 示例

| 写法 | 示例 | 原因 |
|---|---|---|
| 好 | `sendInvoice`、`isExpired`、`OrderRepository`、`SlackPaymentGateway` | 动词或布尔形容词清晰，角色后缀与职责一致 |
| 差 | `handle`、`processData`、`isCount`、`PaymentHelper` | 动词无对象、对非布尔值用 `isX`、后缀与角色不符 |
| 边界 | `handleOrderCancellation` | `handle` 带对象且动作清晰，属于可接受形态 |

## 边界情况

- 宿主语言对回调或异步命名有约定时，先查该语言风格指南；查不到约定的，在交付中说明假设，**不得套用其他语言的后缀**。
