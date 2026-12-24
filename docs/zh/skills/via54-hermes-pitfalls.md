# via54-hermes-pitfalls — Hermes Agent 静默故障与排障手册

- **标识符**: `via54-hermes-pitfalls` · **版本**: `v2.0.0` · **路径**: `skills/via54-hermes-pitfalls/SKILL.md`
- **触发词**: `Hermes静默故障`、`Hermes网关状态异常`、`Hermes记忆库排障`、`state.db锁定`

## 适用场景（When to Use）

- Debugging Hermes Agent gateway, `.env`, `state.db`, memory sync, Telegram/Feishu adapters, or dual Desktop/WSL setups.
- Verifying live process health instead of trusting cached status manifests.

## 互斥边界（When NOT to Use）

- Do NOT use for general Feishu SDK setup unrelated to Hermes (use `via54-feishu`).
- Do NOT use for multi-node Tailscale routing across arbitrary agents (use `via54-sovereign-mesh`).

## 正负触发测试示例

**正例（应触发）**：
- Diagnose why Hermes gateway says running while Telegram is silent
- Fix stale .env or state.db lock in Hermes Agent
- Verify Hermes skill external_dirs loading

**负例（不应触发）**：
- Integrate a standalone Feishu Go bot
- Consolidate unrelated Python venvs
- Generate AI image prompts

## Live Iron Rule

> **中文注释**: 每条故障结论必须至少有 **2 种实时命令输出**（进程 `ps`、端口监听、真实 HTTP/日志探针）支持，严禁依赖历史备份清单猜测。

## Fast Triage Order

1. **Real Process & Port Check**: confirm PID ownership, listening sockets, and fresh log timestamps.
2. **Environment Drift**: check `.env` precedence across Desktop vs WSL vs Launchd/Systemd units.
3. **Database Health**: inspect `state.db` WAL mode, lock contention, and read/write permissions.
4. **External Skill Paths**: ensure `external_dirs` points to the canonical `skills/` directory.

See `references/incidents.md` for full categorized incident catalog and verified remediations.
