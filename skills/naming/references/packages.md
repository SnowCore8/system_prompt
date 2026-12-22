# 包与命名空间命名

**定位**：约束包、命名空间、模块与 crate 的命名形态；防止按层次命名导致重构受阻、包名违反宿主生态风格指南，以及在包名中重复限定词产生冗余名称。

## 语言形态

- 包名必须遵循宿主生态的官方风格指南：Java 必须按 Google Java Style，Kotlin 必须按 Kotlin Coding Conventions，Python 必须按 PEP 8，Go 必须按 Go Code Review Comments；Rust 模块与 crate 必须用 snake_case，**不得自定义与生态冲突的写法**。
- npm 包必须小写，公开时**必须加 scope**：`@example/billing`；同一路径中**不得让 crate 与模块同名**，否则导入时无法区分。

## 命名原则

- 包必须按领域命名，不得按层次命名：应当使用 `billing.payments` 而非 `services.managers`，**层次名会随重构失效**。
- 名称必须避免重复（stuttering）：应当使用 `billing.Invoice` 而非 `billing.BillingInvoice`，仅当限定词能消除歧义时才可保留重复。
- 公开接口必须置于具名包中；公开入口与可见性边界（`internal/`、`_private` 等）必须由 `project-structure` 裁定，本文件只裁定包的名称形态，**不得越界重复裁定可见性**。

## 正反例

| 好 | 差 | 原因 |
|---|---|---|
| `com.example.billing` | `com.example.Billing_App` | Java 包小写、不用下划线 |
| `billing.payments` | `services.managers` | 领域名经受得住重构，层次名则否 |
| `internal/parser` | `misc/parser` | `internal` 说明可见性契约 |

## 验收

- 新增包时必须确认名称按领域命名且符合宿主生态风格指南，评审时应当对照官方风格要求逐项核对，**违反风格指南即不得合并**。
- 公开 npm 包必须确认使用小写与 scope，且不存在 crate 与模块同名，**缺 scope 或同名即不得发布**。
- 包名出现重复限定词时必须确认该限定词用于消除歧义，否则必须去除，**重复限定词未说明理由即未通过**。
