# 包与命名空间命名

**定位**：约束包、命名空间、模块与 crate 的命名形态；防止按层次命名导致重构受阻、包名违反宿主生态风格指南，以及在包名中重复限定词产生冗余名称。

## 语言形态

- 包名遵循宿主生态的官方风格指南：Java 按 Google Java Style，Kotlin 按 Kotlin Coding Conventions，Python 按 PEP 8，Go 按 Go Code Review Comments；Rust 模块与 crate 用 snake_case。
- npm 包小写；组织采用 scope 约定时，公开包加 scope，如 `@example/billing`；同一路径中避免 crate 与模块同名。

## 命名原则

- 按领域命名，不按层次命名：`billing.payments` 而非 `services.managers`。
- 避免名称重复（stuttering）：用 `billing.Invoice` 而非 `billing.BillingInvoice`，限定词能消除歧义的除外。
- 公开接口置于具名包中；公开入口与可见性边界（`internal/`、`_private` 等）由 `project-structure` 裁定，本文件只裁定包的名称形态。

## 正反例

| 好 | 差 | 原因 |
|---|---|---|
| `com.example.billing` | `com.example.Billing_App` | Java 包小写、不用下划线 |
| `billing.payments` | `services.managers` | 领域名经受得住重构，层次名则否 |
| `internal/parser` | `misc/parser` | `internal` 说明可见性契约 |

## 验收

- 新增包按领域命名并符合宿主生态风格指南，**使用层次名或违反风格指南即不得合并**。
- 公开 npm 包使用小写并遵循组织 scope 约定，同一路径避免 crate 与模块同名，**违反组织 scope 约定或同名即未通过**。
- 包名中的重复限定词已说明其消除歧义的作用，**无法说明即未通过**。
