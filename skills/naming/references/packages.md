# 包与命名空间命名

**定位**：面向创建包、命名空间、模块与 crate 的开发者与架构审查者；本文件约束包名形态与命名原则，防止按层次命名导致重构受阻、包名违反宿主生态风格指南，以及在包名中重复限定词产生冗余名称，成功判据是包名按领域命名、符合宿主生态风格指南且在需要时可说明限定词的消歧作用。

## 语言形态

- 包名必须遵循宿主生态的官方风格指南：Java 按 Google Java Style，Kotlin 按 Kotlin Coding Conventions，Python 按 PEP 8，Go 按 Go Code Review Comments。
- Rust 模块与 crate 必须使用 snake_case。
- npm 包名必须使用小写；组织采用 scope 约定时，公开包必须加 scope，如 `@example/billing`。
- 同一路径中必须避免 crate 与模块同名。

## 命名原则

- 包必须按领域命名，不按层次命名：`billing.payments` 而非 `services.managers`。
- 包名必须避免重复限定词（stuttering）：用 `billing.Invoice` 而非 `billing.BillingInvoice`；限定词能消除歧义的除外。
- 公开接口必须置于具名包中。
- 公开入口与可见性边界（`internal/`、`_private` 等）由 `project-structure` 裁定，本文件只裁定包的名称形态。

## 示例

| 写法 | 示例 | 原因 |
|---|---|---|
| 好 | `com.example.billing`、`billing.payments`、`internal/parser` | 符合宿主生态大小写，领域名经受得住重构 |
| 差 | `com.example.Billing_App`、`services.managers`、`misc/parser` | 违反 Java 包命名、使用层次名、目录无可见性契约 |
| 边界 | `billing.BillingInvoice` | 限定词重复；若能说明其消歧作用才允许保留 |

## 不确定性处理

- 宿主生态风格指南或组织 scope 约定无法确认时，先查仓库现有包与配置；仍无法确认的，在交付中标注假设并请用户确认，**不得自定命名空间**。

## 验收

- 新增包按领域命名并符合宿主生态风格指南，**使用层次名或违反风格指南即不得合并**。
- 公开 npm 包使用小写并遵循组织 scope 约定，同一路径避免 crate 与模块同名，**违反组织 scope 约定或同名即未通过**。
- 包名中的重复限定词已说明其消除歧义的作用，**无法说明即未通过**。
