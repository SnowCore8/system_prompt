---
name: naming
description: 当项目存在命名不一致、命名含义模糊、跨层命名冲突，或需要为新标识符确定名称时加载。管辖文件、目录、包、类型、函数、变量、API、数据库、配置、测试、提交、分支与标签的命名。
argument-hint: '[路径或符号]'
---

# 命名

名称是代码库中阅读次数最多的接口。好名称说明事物是什么、做什么、贴合语言并在各层之间稳定；坏名称迫使每个读者钻进实现才能理解意图。
本 skill 规定命名的决策流程与各类命名产物的规则集，既服务于写名称的作者，也服务于审查名称的评审者。

## 触发信号

当项目存在命名不一致、命名含义模糊、跨层命名冲突，或需要为新标识符确定名称时加载。

## 管辖范围

本 skill 管辖文件、目录、包、类型、函数、变量、API、数据库、配置、测试、提交、分支与标签的命名。

## 边界排除

API 版本化与 schema 演进归 `api-data`；格式化与行宽归 `code-style`；测试命名之外的测试策略归 `testing-quality`。

生成代码、第三方引入代码与外部协议字段保留原名，在边界处隔离并把映射记入命名表。重命名属于一次变更，不是顺手清理：先读全部引用，在授权范围内更新测试、文档与 fixture；公开名称视为 API。同一概念只允许一个名称，同一名称不得指两件事；新增术语在第二处使用前登记进命名表。

## 效力层级

效力按下列层级判定，高层覆盖低层，低层只在高层未规定时补充。

1. 平台、语言与宿主约束：Go 的导出标识符、C# 的接口约定与 PEP 8 属于语言要求，不存在豁免。
2. 本 skill 的规则：名称的术语、大小写、语法形式、禁用同义词与命名表以本文件与 `references/` 为准。
3. 项目约定与事实：现有代码、命名表、lint 配置与语言版本是输入；项目约定只在本 skill 未规定处补充，不得覆盖本 skill。
4. 个人偏好，不得覆盖以上三层。

## 编码约束

### 第 NAM-1 条（一个概念，一个名称，并使用领域语言）

一、同一事物有多种叫法属于缺陷，同一名称指两件事属于冲突；优先采用用户与产品使用的词，记录被禁用的同义词。

### 第 NAM-2 条（命名意图，而不是实现）

一、`activeUsers` 优于 `filteredList2`；`retryCount` 优于 `loopCounter`。

### 第 NAM-3 条（遵循语言）

一、不得从其他语言引入大小写或前缀；Python 中的 `IUserStore` 与 Go 中的 `user_repository` 均属错误。

### 第 NAM-4 条（可搜索、可读出声）

一、除循环索引外，避免单字母与双字母名称、省略元音的写法以及辅音连缀。

### 第 NAM-5 条（不得编码类型）

一、不得采用匈牙利命名法，不得添加 `obj`、`str`、`arr`、`list` 后缀；仅当类型无法表达时，方得编码单位、范围或含义（`timeout_ms`、`amount_cents`）。

### 第 NAM-6 条（优先肯定式）

一、`isEnabled` 优于 `isNotDisabled`；不得构造双重否定。

### 第 NAM-7 条（集合用复数）

一、`users` 包含多个用户；映射写作 `usersById`，不得写作 `userMap`。

### 第 NAM-8 条（按作用域控制长度）

一、局部变量一到两个词，公开 API 两到四个词；长名称胜于含糊名称，前提是每个词都承载含义。

### 第 NAM-9 条（不得在请求之外重命名）

一、一致性具有价值，但批量重命名属于另一次需要审查的变更。

### 第 NAM-10 条（GitHub 命名产物使用受控词表）

一、标签取小写受控集合，多词标签选定连字符或空格一种写法（GitHub 默认标签如`good first issue` 保留原写法）；仓库名小写 kebab；工作流、job 与复用 action
使用稳定标识，发布标题等于发布标签名；词表与维护人置于仓库中，新增条目先检查同义词。

## 维度索引

每个维度的完整规则、默认值与示例见对应文件；详情列的节号即该文件中的章节编号。

| 编号 | 维度名 | 首条规则 | 详情 |
|---|---|---|---|
| 1 | 文件与目录 | 名称与语言选定的单一大写规则一致，不含空格与版本后缀，测试文件与被测单元同名。 | `references/files.md` 第 1 节 |
| 2 | 包与命名空间 | 包用反向域名或简短小写名称，按领域而非层次命名，公开接口置于具名包。 | `references/packages.md` 第 1 节 |
| 3 | 类型与接口 | 类型用单数名词短语，接口体现能力或角色，C# 之外不使用 I 前缀。 | `references/types.md` 第 1 节 |
| 4 | 函数与方法 | 动作用动词短语，谓词用布尔形容词，一个名称对应一个动作。 | `references/functions.md` 第 1 节 |
| 5 | 变量、参数与常量 | 按作用域控制长度，不编码类型，常量用 UPPER_SNAKE 并带单位。 | `references/variables.md` 第 1 节 |
| 6 | API 与序列化 | 资源用复数，路径用 kebab-case，每个 schema 只选一种 JSON 键大小写。 | `references/api.md` 第 1 节 |
| 7 | 数据库与配置 | 表用复数 snake_case，列用单数，索引带前缀，环境变量用带应用前缀的 UPPER_SNAKE。 | `references/database-config.md` 第 1 节 |
| 8 | 测试与提交 | 测试名写行为加条件，提交用 `type(scope): summary` 并说明原因。 | `references/tests-commits.md` 第 1 节 |
| 9 | 分支、标签与资产 | 分支用 `type/slug`，发布标签用带 v 前缀的 SemVer，资产文件用 kebab-case。 | `references/branches-tags-assets.md` 第 1 节 |

## 参考资料

编码规则的完整说明见以下文件；在执行对应编码活动前阅读。

- `references/files.md`、`references/packages.md`、`references/types.md`
- `references/functions.md`、`references/variables.md`、`references/api.md`
- `references/database-config.md`、`references/tests-commits.md`、`references/branches-tags-assets.md`
