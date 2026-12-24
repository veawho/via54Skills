# via54-feishu — 飞书/Lark 机器人集成、群归档与排障

- **标识符**: `via54-feishu` · **版本**: `v2.0.0` · **路径**: `skills/via54-feishu/SKILL.md`
- **触发词**: `飞书机器人接入`、`Lark长连接`、`飞书群聊归档`、`飞书消息去重排障`

## 适用场景（When to Use）

- Building or debugging Feishu/Lark bot integrations (WebSocket vs Webhook, permission scopes, event dedup).
- Choosing Pattern A (inbox/outbox bridge) vs Pattern B (direct SDK adapter) across macOS/Windows/Linux.
- Archiving group messages and attachments with `via54Larkgroups`.

## 互斥边界（When NOT to Use）

- Do NOT hardcode real App IDs, secrets, tenant tokens, or chat IDs in public configs or skills (use `via54-askpass` / env vars).
- Do NOT use for Hermes gateway-specific SQLite/memory bugs (use `via54-hermes-pitfalls`).

## 正负触发测试示例

**正例（应触发）**：
- Connect an agent bridge to a Feishu WebSocket bot
- Debug duplicate message delivery in a Feishu Go bot
- Archive daily Feishu group chats to Markdown via via54Larkgroups

**负例（不应触发）**：
- Request sudo or API key via native dialog
- Audit GitHub Dependabot PRs
- Configure Synology DSM Docker containers

## Integration Pattern Choice

| Pattern | Best For | Pros |
|---|---|---|
| **Pattern A: Inbox/Outbox Bridge** | Local desktop agents / multi-tool hosts | Zero public ingress, easy audit & retry |
| **Pattern B: Direct SDK Adapter** | Standalone Go/Python bots (`oapi-sdk-go`) | Low latency, native WebSocket long-connection |

## Essential Safeguards

1. Deduplicate inbound events by `message_id` (TTL >= 10m) before dispatching to any LLM.
2. Keep `gorilla/websocket >= v1.5.3` in Go bots (`GHSA-w67g-5rqw-f597`).
3. Use `<feishu-app-id>` / env injection; never commit credentials.

> **中文注释**: 详细权限清单、多系统部署与历史排障案例已拆入 `references/bot-and-ipc-runbook.md`。
