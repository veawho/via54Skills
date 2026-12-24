---
name: via54-hermes-pitfalls
description: Use when diagnosing silent failures, stale gateway status, .env/state.db drift, memory corruption, or channel disconnect issues in Hermes Agent deployments.
license: MIT
metadata:
  author: veawho
  version: 2.0.0
  tags: hermes gateway sqlite troubleshooting pitfalls recovery
---

# via54-hermes-pitfalls — Hermes Agent Silent Failures & Recovery Guide

> **中文摘要**: via54-hermes-pitfalls — Hermes Agent 静默故障与排障手册。Use when diagnosing silent failures, stale gateway status, .env/state.db drift, memory corruption, or channel disconnect issues in Hermes Agent deployments.

## When to Use

- Debugging Hermes Agent gateway, `.env`, `state.db`, memory sync, Telegram/Feishu adapters, or dual Desktop/WSL setups.
- Verifying live process health instead of trusting cached status manifests.

## When NOT to Use

- Do NOT use for general Feishu SDK setup unrelated to Hermes (use `via54-feishu`).
- Do NOT use for multi-node Tailscale routing across arbitrary agents (use `via54-sovereign-mesh`).

## Live Iron Rule

> **中文注释**: 每条故障结论必须至少有 **2 种实时命令输出**（进程 `ps`、端口监听、真实 HTTP/日志探针）支持，严禁依赖历史备份清单猜测。

## Fast Triage Order

1. **Real Process & Port Check**: confirm PID ownership, listening sockets, and fresh log timestamps.
2. **Environment Drift**: check `.env` precedence across Desktop vs WSL vs Launchd/Systemd units.
3. **Database Health**: inspect `state.db` WAL mode, lock contention, and read/write permissions.
4. **External Skill Paths**: ensure `external_dirs` points to the canonical `skills/` directory.

See `references/incidents.md` for full categorized incident catalog and verified remediations.
