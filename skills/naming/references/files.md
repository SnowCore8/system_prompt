# 文件与目录命名

**定位**：约束文件、目录、测试文件、fixture、迁移与静态资产的命名；防止导入路径随命名方式变化、目录名称过于笼统而吸收无关代码，以及迁移与资产无法按名称定位用途。

## 命名形态

- 文件名称必须使用小写，不得含空格与版本后缀；每种语言必须选定一种大小写：Python 与 Rust 模块必须用 snake_case，Web 资产与文档必须用 kebab-case，仅当语言要求时才可使用 PascalCase，**否则跨平台导入路径不一致**。
- 文件必须按主要导出或职责命名，不得按层次命名：应当使用 `user_repository.py` 而非 `db.py`，使用 `billing/invoice_calculator.go` 而非 `helpers.go`，**笼统名称会导致无关代码堆积**。
- 目录中集合必须用复数名词（`users/`、`orders/`），单个功能必须用单数名词（`billing/`）；除项目已记录的边界外必须避免 `misc/`、`common/`、`utils/`，无边界目录的处理必须由 `project-structure` 裁定，**不得在两个 skill 中给出不同结论**。

## 测试与固定资源

- 测试文件必须与被测单元同名并带语言后缀：`user_service_test.py`、`UserServiceTest.java`、`user-service.test.ts`，**否则测试运行器或读者无法对应被测单元**。
- fixture 必须放 `fixtures/` 或 `testdata/`，快照必须放 `__snapshots__/` 或 `snapshots/`，基准文件必须放 `golden/`，**不得散落在源码目录**。
- 迁移文件必须带时间戳并保持有序：`20261114093000_add_order_status.sql`，**否则迁移顺序不可判定**。
- 静态资产必须用 kebab-case，相关时必须带倍率或尺寸，**不得编码营销活动或人名**：`hero-image@2x.png`、`icon-close.svg`。

## 正反例

| 好 | 差 | 原因 |
|---|---|---|
| `order_repository.py` | `repo2.py` | 说明概念与职责 |
| `billing/invoice_calculator.go` | `helpers.go` | 笼统名称会吸引不相关的代码 |
| `20261114093000_add_order_status.sql` | `migration.sql` | 顺序与意图可见 |
| `user-service.test.ts` | `test1.ts` | 与被测单元和测试运行器约定一致 |

## 验收

- 新增文件时必须核对名称大小写符合宿主语言约定且不含空格与版本后缀，并确认导入路径可在目标平台解析，**不通过即不得提交**。
- 迁移文件必须能看出时间戳顺序与意图，评审时应当由维护者核对文件名与目录约定，**顺序或意图不可辨即未通过**。
- 新增目录必须确认复数或单数名词约定，并确认没有新建无所有者、无边界、无测试的 `utils`、`common`、`misc` 目录，**违反即不得合并**。
