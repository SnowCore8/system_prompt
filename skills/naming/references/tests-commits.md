# 测试与提交命名

面向编写测试或提交变更的开发者与审查者；本文件约束测试函数、测试替身类别与提交标题的命名，防止测试名无法说明行为与条件、测试替身名称与真实行为不符，以及提交标题无法从类型和摘要定位变更，成功判据是测试名同时写出行为与条件、替身名称匹配实际行为，且提交标题的类型与摘要符合受控集合和长度上限。

## 测试

- 测试函数名必须写行为加条件，如 `test_list_orders_returns_empty_for_new_user`。
- 测试文件的命名见 `references/files.md`。
- 测试替身必须按含义区分：`Fake` 是可运行的替代实现，`Stub` 返回预设值，`Mock` 记录并断言调用，`Spy` 记录调用。
- 测试替身名称必须与其实际行为匹配。

## 提交

- 提交标题必须遵循 Conventional Commits 1.0.0。
- type 必须取本项目受控集合（`feat`、`fix`、`refactor`、`docs`、`test`、`chore`、`build`、`ci`、`style`、`revert`、`release`）。
- summary 必须使用祈使式且不超过 72 个字符。
- 提交正文必须另起一段说明原因，**不得重复标题**。
- 提交命名只裁定措辞。
- issue 引用的语法与「裸的以后修复」判断依 `comments`；本文件只裁定提交措辞。

## 示例

| 写法 | 示例 | 原因 |
|---|---|---|
| 好 | `test_list_orders_returns_empty_for_new_user`、`FakeClock` | 名称同时写出行为与条件，替身是可运行替代实现 |
| 差 | `test_orders`、`MockClock` 实际返回固定时间且不记录调用 | 只写被测对象不写条件，替身类别与行为不符 |
| 边界 | `test_list_orders_skips_deleted_when_filter_archived` | 行为与条件较长但完整，仍属于合格测试名 |

## 边界情况

- 项目受控 type 集合或 issue 引用规则不明确时，先查提交历史与 `comments` 约定；仍无法确认的，在交付中标注假设，**不得自造 type**。
