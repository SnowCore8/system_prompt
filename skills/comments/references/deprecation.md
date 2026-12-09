# 弃用声明

弃用声明给调用方一条迁移路径：标明替代项与移除版本，使调用方在移除发生前完成切换。

## 规则

- 采用语言自带的弃用机制，声明中写明替代项与移除版本：`@deprecated Use create_invoice; removed in v3.0.`
- 仅有 `@deprecated` 而没有替代项的声明使调用方无路可走；替代项必须可执行。
- 本 skill 只规定弃用标记的语法与替代项写法。
- 弃用声明随发布说明一起公告；移除后删除该声明，不留永久的 `legacy_` 前缀。

## 正反例

| 好 | 差 | 原因 |
|---|---|---|
| `@deprecated Use create_invoice; removed in v3.0.` | 仅有 `@deprecated` | 调用方缺乏迁移路径 |
