# 标记

**定位**：规定 `TODO`、`FIXME`、`HACK`、`NOTE` 与 `WARNING` 的必填内容与检索写法；防止缺失必填内容或移除条件的标记成为虚假信号并长期滞留代码库。

标记让注释可被工具检索：`TODO`、`FIXME`、`HACK`、`NOTE` 与 `WARNING` 各有固定含义与必填内容，缺失内容的标记属于虚假信号。

## 规则

- `TODO` 表示计划内工作，必须写明原因、动作与移除触发条件；有负责人机制时标明负责人，有工单系统时关联 issue：`// TODO(maria): v1 clients still call this shim; drop it after v2 ships (#512).`
- `FIXME` 与 `HACK` 表示已知缺陷或捷径，必须写明原因、错误行为或捷径与移除触发条件；有负责人机制时标明负责人，有工单系统时关联 issue。
- `NOTE` 与 `WARNING` 表示上下文或隐患，按条件、后果、必需动作的顺序说明；未指明动作的警告无法让读者行动。
- 标记遵循项目的拼写，全部使用同一种写法；裸的“以后修复”不属于标记，属于遗漏。
- issue 引用使用平台可解析的语法：`#123`、`owner/repo#123` 或完整链接。
- 所标记的工作完成时，在同一次变更中删除标记；长期不动的标记是虚假信号，要么完成、要么清理。
- 未就绪标记按全局智能体行为约束披露与消解：交付时说明位置、原因、影响与消解条件，条件满足后主动消解、补齐实现并验证。

## 正反例

| 好 | 差 | 原因 |
|---|---|---|
| `// TODO(maria): v1 clients still call this shim; drop it after v2 ships (#512).` | `// TODO: fix later` | 前者写明原因、动作、负责人、移除触发条件与 issue |
| `// WARNING: on timeout the partial batch is dropped; retry the batch.` | `// WARNING: be careful` | 前者写明条件、后果与动作 |

## 验收

- `TODO` 写明原因、动作与移除触发条件，`FIXME` 与 `HACK` 写明原因、错误行为或捷径与移除触发条件，三者有负责人机制时带负责人、有工单系统时关联 issue；`NOTE` 与 `WARNING` 写明条件、后果与必需动作。
- 已完成工作的标记在同一次变更中删除，issue 引用使用平台可解析语法。
