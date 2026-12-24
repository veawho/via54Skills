# via54-runtime-consolidation — Python 运行时收敛与 Go 重写决策

- **标识符**: `via54-runtime-consolidation` · **版本**: `v2.0.0` · **路径**: `skills/via54-runtime-consolidation/SKILL.md`
- **触发词**: `Python转Go评估`、`合并重复venv`、`精简后台守护进程`、`二进制收敛`

## 适用场景（When to Use）

- Auditing and merging duplicated Python virtual environments, redundant service daemons, or overlapping CLI binaries.
- Running the Go-rewrite decision matrix (memory footprint, cold-start latency, C-extension reliance, concurrency profile).
- Post-merge verification (`md5`, live PIDs, listening ports, HTTP probes).

## 互斥边界（When NOT to Use）

- Do NOT use solely for macOS Gatekeeper/Windows popup-suppression issues (use `via54-os-binary-ops`).
- Do NOT merge repositories without verifying all active consumers, scheduled tasks, and rollback shims.

## 正负触发测试示例

**正例（应触发）**：
- Evaluate if a Python daemon should be rewritten in Go
- Merge two overlapping Python venvs safely using uv
- Reconcile duplicated launchd/systemd units after consolidation

**负例（不应触发）**：
- Fix macOS Gatekeeper quarantine on an existing binary
- Audit GitHub Dependabot vulnerabilities
- Configure Tailscale multi-node load balancing

## Unified Decision Matrix

| Situation | Recommended Path |
|---|---|
| Overlapping pure-Python libs, low memory pain | **Merge venvs** with `uv pip install` + shim wrapper |
| High idle RAM, slow cold start, zero heavy ML/C deps | **Rewrite in Go** (single static binary) |
| Heavy ML/PDF/SciPy dependencies or native GUI | **Isolate** behind clean JSON/MCP boundary |

> **中文注释**: 本技能整合原 `via54merge` 与 `via54goport`。不要为了合并而合并；必须以实测进程、端口与依赖交集作为证据。

See `references/merge-guide.md` and `references/goport-matrix.md` for step-by-step checklists and scaffold patterns.
