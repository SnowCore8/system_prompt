# Transport and Lifecycle

This file defines the boundaries of the stdio and Streamable HTTP transports, stateless request handling, and lifecycle management, avoiding mixed transports mismatching framing, routing, or cancellation semantics, or lifecycle being built on in-process session state. After completion, confirm every request is verifiable per the locked revision's header rules and recoverable from explicit state.

## stdio transport

- **One stdio server serves only the client process that started it**: stdin/stdout carry protocol messages, and the server exits when the process ends.
- Protocol frames are written only to stdout; stderr is only for logs; **any non-protocol output on stdout makes client parsing fail**.
- stdio is for local single-user tools; when multiple clients share the same server, switch to Streamable HTTP.

## Streamable HTTP transport

- The transport is stateless by default: each request is handled independently, not relying on a session identifier; when the protocol requires a session, use `Mcp-Session-Id` and declare the session lifecycle on the server; sessions carry only protocol-level state, and business cross-call state is passed by explicit handle; protocol version and client capabilities are carried in each request's `_meta`.
- Every message must be an HTTP POST to a single MCP endpoint; the response is a JSON object or an SSE stream bound to that request.
- Every POST request must carry the `MCP-Protocol-Version` and `Mcp-Method` headers, consistent with the protocol version and `_meta`.
- Name-bearing `tools/call`, `resources/read`, and `prompts/get` must also carry `Mcp-Name`.
- The request body is the source of truth; when headers and body disagree, the request must be rejected with HeaderMismatch.
- A response stream that breaks mid-flight loses the request; the client must re-issue with a new request ID and must not rely on `Last-Event-ID` or event IDs to resume.
- Endpoints carry only protocol routing; authentication, rate limiting, and auditing must be handled at the gateway or server entry; **do not put them in tools**.
- Timeouts, disconnections, and reconnections must be recoverable: reads may be retried, writes must be handled per the idempotency contract.
- The deprecated HTTP+SSE transport must not be used.

| Approach | Example | Reason |
|---|---|---|
| Good | The POST body carries the protocol version and client capabilities in `_meta` and calls `repo.list`, headers `MCP-Protocol-Version`, `Mcp-Method: tools/call`, `Mcp-Name: repo.list` | Headers and body agree, routing by name works, and the request-header and `_meta` requirements are met |
| Bad | The request body calls `repo.create` while the header says `Mcp-Name: repo.list` | Headers and body disagree; the request must be rejected with HeaderMismatch |
| Boundary | The SSE stream breaks mid-response; the client re-issues the read with a new request ID | Stateless recovery, without relying on event-ID resumption |

## Lifecycle

- The server must not rely on a protocol-level initialization handshake; it must implement `server/discover` and publish supported protocol versions, capabilities, and identity.
- Every request must carry the protocol version and client capabilities in `_meta`; the client must identify itself.
- The server must identify itself in every result's `_meta`.
- When a request lacks or carries an unsupported protocol version, a structured version error must be returned; **do not guess the version**.
- When cross-call state is needed, the server must issue an explicit handle and pass it as an ordinary tool parameter; **do not rely on in-process session state** (including storing business state in `Mcp-Session-Id`).
- The server must perform dependency checks at startup; when dependencies are missing, it must exit with a clear error; **do not degrade silently**.
- Exit paths must be clean: close resources, flush state, and distinguish normal from abnormal with exit codes.
- State changes must be observable: record requests, tool calls, and failures for troubleshooting and auditing.

## Boundary cases

- When protocol headers or lifecycle clauses conflict with the locked revision `<mcp-spec-revision>`, follow the locked revision and record the conflict in the delivery note.
- When it cannot be confirmed whether the client supports `server/discover` or the declared protocol version, mark the assumption and unverified item in the result or delivery note; do not assume compatibility.
