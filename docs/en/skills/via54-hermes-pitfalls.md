# via54-hermes-pitfalls — Hermes Agent Silent Failures & Recovery Guide

- **Slug**: `via54-hermes-pitfalls` · **Version**: `v2.0.0` · **Source**: `skills/via54-hermes-pitfalls/SKILL.md`
- **Triggers**: `hermes silent failure`, `hermes gateway stale`, `hermes state.db`, `hermes troubleshooting`

## When to Use

- Debugging Hermes Agent gateway, `.env`, `state.db`, memory sync, Telegram/Feishu adapters, or dual Desktop/WSL setups.
- Verifying live process health instead of trusting cached status manifests.

## When NOT to Use

- Do NOT use for general Feishu SDK setup unrelated to Hermes (use `via54-feishu`).
- Do NOT use for multi-node Tailscale routing across arbitrary agents (use `via54-sovereign-mesh`).

## Trigger Test Fixtures

**Positive cases**:
- Diagnose why Hermes gateway says running while Telegram is silent
- Fix stale .env or state.db lock in Hermes Agent
- Verify Hermes skill external_dirs loading

**Negative cases**:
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
