# 传输与生命周期

**定位**：说明 stdio 与 Streamable HTTP 两种传输的边界、无状态请求处理与生命周期管理；防止混用传输导致分帧、路由或取消语义错配，或把生命周期建立在进程内会话状态上。

## stdio 传输

- **一个 stdio 服务器只服务启动它的那个客户端进程**：stdin/stdout 承载协议消息，服务器退出即进程结束。
- 协议帧只写 stdout；stderr 只写日志，stdout 上的任何非协议输出都会使客户端解析失败。
- 适用于本地单用户工具；多个客户端共享同一服务器时改用 Streamable HTTP。

## Streamable HTTP 传输

- 传输是无状态的：每个请求独立处理，不依赖会话标识；协议版本与客户端能力随每个请求的 `_meta` 传递。
- 每个消息是对单个 MCP 端点的 HTTP POST；响应为 JSON 对象或与该请求绑定的 SSE 流。
- 每个 POST 请求携带 `MCP-Protocol-Version`、`Mcp-Method` 头，协议版本与 `_meta` 一致；涉及名称的 `tools/call`、`resources/read` 与 `prompts/get` 同时携带 `Mcp-Name`；请求体是事实来源，头与体不一致时返回 HeaderMismatch 拒绝请求。
- 响应流中断即请求丢失，客户端以新的请求 ID 重新发起；不依赖 `Last-Event-ID` 或事件 ID 续传。
- 端点只放协议路由；认证、限流与审计在网关或服务器入口处理，不放进工具。
- 超时、断开与重连要可恢复：读取可重试，写入按幂等契约处理。
- 不使用已弃用的 HTTP+SSE 传输。

## 生命周期

- 不依赖协议级初始化握手；服务端实现 `server/discover`，公布支持的协议版本、能力与身份。
- 每个请求在 `_meta` 中携带协议版本与客户端能力；客户端标识自身，服务端在每个结果的 `_meta` 中标识自身。
- 请求缺少或携带不受支持的协议版本时返回结构化版本错误，不猜测版本。
- 需要跨调用状态时，服务端签发显式句柄并作为普通工具参数传递；不依赖进程内会话状态。
- 启动时做依赖校验，依赖缺失时以清晰错误退出，不静默降级。
- 退出路径干净：关闭资源、落盘状态，以退出码区分正常与异常。
- 状态变更可观测：记录请求、工具调用与失败，便于排查与审计。

## 验收

- stdio 服务器只服务启动它的那个客户端进程，协议帧只写 stdout，日志只写 stderr。
- Streamable HTTP 对每个请求独立处理，协议版本与客户端能力放在 `_meta`；每个 POST 带 `MCP-Protocol-Version`、`Mcp-Method` 头，`tools/call`、`resources/read`、`prompts/get` 带 `Mcp-Name`，头与请求体不一致时返回 HeaderMismatch。
- 响应流中断后客户端以新请求 ID 重试，不依赖 `Last-Event-ID`；未使用 HTTP+SSE。
- 服务端实现 `server/discover`，请求缺少或不支持协议版本时返回结构化版本错误，跨调用状态通过显式句柄传递。
