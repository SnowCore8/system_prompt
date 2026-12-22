# 标记

**定位**：规定 `TODO`、`FIXME`、`HACK`、`NOTE` 与 `WARNING` 的必填内容与检索写法；防止缺失负责人或移除条件的标记成为虚假信号并长期滞留代码库。

标记让注释可被工具检索：`TODO`、`FIXME`、`HACK`、`NOTE` 与 `WARNING` 各有固定含义与必填内容，缺失内容的标记属于虚假信号。

## 规则

- `TODO` 表示有负责人的计划内工作，必须带负责人、动作与 issue 或移除触发条件：`// TODO(maria): drop the shim after v2 ships (#512).`
- `FIXME` 与 `HACK` 表示已知缺陷或捷径，必须带错误行为、负责人与移除触发条件。
- `NOTE` 与 `WARNING` 表示上下文或隐患，按条件、后果、必需动作的顺序说明；未指明动作的警告无法让读者行动。
- 标记遵循项目的拼写，全部使用同一种写法；裸的“以后修复”不属于标记，属于遗漏。
- issue 引用使用平台可解析的语法：`#123`、`owner/repo#123` 或完整链接。
- 所标记的工作完成时，在同一次变更中删除标记；长期不动的标记是虚假信号，要么完成、要么清理。

## 正反例

| 好 | 差 | 原因 |
|---|---|---|
| `// TODO(maria): drop the shim after v2 ships (#512).` | `// TODO: fix later` | 前者有负责人与移除触发条件 |
| `// WARNING: on timeout the partial batch is dropped; retry the batch.` | `// WARNING: be careful` | 前者写明条件、后果与动作 |

## 验收

- 每个 `TODO`、`FIXME`、`HACK` 都带负责人与移除触发条件，`WARNING` 写明条件、后果与动作。
- 已完成工作的标记在同一次变更中删除，issue 引用使用平台可解析语法。
