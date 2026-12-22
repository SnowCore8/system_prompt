# 文件与目录命名

**定位**：约束文件、目录、测试文件、fixture、迁移与静态资产的命名；防止导入路径随命名方式变化、目录名称过于笼统而吸收无关代码，以及迁移与资产无法按名称定位用途。

## 命名形态

- 名称使用小写，不含空格与版本后缀；每种语言选定一种大小写：Python 与 Rust 模块用 snake_case，Web 资产与文档用 kebab-case，仅语言要求时用 PascalCase。
- 按主要导出或职责命名文件，不按层次命名：用 `user_repository.py` 而非 `db.py`，用 `billing/invoice_calculator.go` 而非 `helpers.go`。
- 目录中集合用复数名词（`users/`、`orders/`），单个功能用单数名词（`billing/`）；除项目已记录边界外避免 `misc/`、`common/`、`utils/`，无边界目录是否移除由 `project-structure` 裁定。

## 测试与固定资源

- 测试文件与被测单元同名并带语言后缀：`user_service_test.py`、`UserServiceTest.java`、`user-service.test.ts`。
- fixture 放 `fixtures/` 或 `testdata/`，快照放 `__snapshots__/` 或 `snapshots/`，基准文件放 `golden/`。
- 迁移文件带时间戳并保持有序：`20261114093000_add_order_status.sql`。
- 静态资产用 kebab-case，相关时带倍率或尺寸，不编码营销活动或人名：`hero-image@2x.png`、`icon-close.svg`。

## 正反例

| 好 | 差 | 原因 |
|---|---|---|
| `order_repository.py` | `repo2.py` | 说明概念与职责 |
| `billing/invoice_calculator.go` | `helpers.go` | 笼统名称会吸引不相关的代码 |
| `20261114093000_add_order_status.sql` | `migration.sql` | 顺序与意图可见 |
| `user-service.test.ts` | `test1.ts` | 与被测单元和测试运行器约定一致 |

## 验收

- 新增文件名称使用小写、不含空格与版本后缀，并符合该语言选定的大小写，**出现空格、版本后缀或交叉大小写即未通过**。
- 迁移文件名称带时间戳且先后可辨，静态资产以 kebab-case 命名并带所需倍率或尺寸，**顺序不可判或资产名含活动与人名即未通过**。
- 目录中集合用复数、单个功能用单数，未新建无所有者的 `misc/`、`common/`、`utils/` 目录，**违反即不得合并**。
