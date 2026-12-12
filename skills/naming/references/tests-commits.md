# 测试与提交命名

测试名写行为与条件，提交标题写类型、范围与摘要：两者都让读者无需打开内容即知发生了什么。

## 测试

- 测试函数名写行为加条件：`test_list_orders_returns_empty_for_new_user`；测试文件的命名见 `references/files.md`。
- 测试替身按含义区分：`Fake` 是可运行的替代实现，`Stub` 返回预设值，`Mock` 记录并断言调用，`Spy` 记录调用；名称必须与行为匹配。

## 提交

- 提交标题遵循 Conventional Commits 1.0.0：type 取本项目受控集合（`feat`、`fix`、`refactor`、`docs`、`test`、`chore`、`build`、`ci`、`style`、`revert`、`release`），summary 用祈使式且不超过 72 个字符。
- 提交正文另起一段说明原因，不重复标题；提交命名只裁定措辞。
- issue 引用的语法与“裸的以后修复”判断依 `comments`；本文件只裁定提交措辞。
