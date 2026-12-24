# 文件与目录命名

**定位**：面向新增或移动文件、目录、测试文件、fixture 与迁移的开发者与审查者；本文件约束名称形态与职责表达，防止导入路径随命名方式变化、目录名称过于笼统而吸收无关代码，以及迁移无法按名称定位用途，成功判据是文件与目录名符合语言大小写约定、能读出职责，迁移可凭名称判断顺序与意图。

## 命名形态

- 名称必须使用小写，**不得包含空格与版本后缀**。
- 每种语言必须选定一种大小写：Python 与 Rust 模块用 snake_case，文档用 kebab-case，仅语言要求时用 PascalCase。
- 文件必须按主要导出或职责命名，不按层次命名：用 `user_repository.py` 而非 `db.py`，用 `billing/invoice_calculator.go` 而非 `helpers.go`。
- 目录中集合必须使用复数名词（`users/`、`orders/`），单个功能必须使用单数名词（`billing/`）。
- 除项目已记录边界外，**优先避免** `misc/`、`common/`、`utils/`；无边界目录是否移除由 `project-structure` 裁定。

## 测试与固定资源

- 测试文件必须与被测单元同名并带语言后缀，如 `user_service_test.py`、`UserServiceTest.java`、`user-service.test.ts`。
- fixture 必须放 `fixtures/` 或 `testdata/`，快照放 `__snapshots__/` 或 `snapshots/`，基准文件放 `golden/`。
- 迁移文件必须带时间戳并保持有序，如 `20261114093000_add_order_status.sql`。

## 示例

| 写法 | 示例 | 原因 |
|---|---|---|
| 好 | `order_repository.py`、`billing/invoice_calculator.go`、`20261114093000_add_order_status.sql` | 说明概念与职责，顺序与意图可见 |
| 好 | `user-service.test.ts` | 与被测单元和测试运行器约定一致 |
| 差 | `repo2.py`、`helpers.go`、`migration.sql`、`test1.ts` | 笼统名称吸收无关代码，或无法定位被测单元与顺序 |
| 边界 | `user_service.py` 位于 `users/` 目录 | 单数功能目录下的 Python 模块，仍须用 snake_case |

## 不确定性处理

- 语言大小写约定或已记录的目录边界不明确时，先查项目配置与既有目录；仍无法确认的，在交付中标注假设并请求确认，**不得新建无归属目录**。

## 验收

- 新增文件名称使用小写、不含空格与版本后缀，并符合该语言选定的大小写（宿主语言要求 PascalCase 的除外），**出现空格、版本后缀或违反该语言大小写约定即未通过**。
- 迁移文件名称带时间戳且先后可辨，**顺序不可判即未通过**。
- 目录中集合用复数、单个功能用单数，未新建无所有者的 `misc/`、`common/`、`utils/` 目录，**违反即不得合并**。
