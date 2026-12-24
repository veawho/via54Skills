# via54-runtime-consolidation — Python Venv/Daemon Consolidation & Go Rewrite

- **Slug**: `via54-runtime-consolidation` · **Version**: `v2.0.0` · **Source**: `skills/via54-runtime-consolidation/SKILL.md`
- **Triggers**: `python to go rewrite`, `consolidate python venvs`, `merge redundant daemons`, `runtime consolidation`

## When to Use

- Auditing and merging duplicated Python virtual environments, redundant service daemons, or overlapping CLI binaries.
- Running the Go-rewrite decision matrix (memory footprint, cold-start latency, C-extension reliance, concurrency profile).
- Post-merge verification (`md5`, live PIDs, listening ports, HTTP probes).

## When NOT to Use

- Do NOT use solely for macOS Gatekeeper/Windows popup-suppression issues (use `via54-os-binary-ops`).
- Do NOT merge repositories without verifying all active consumers, scheduled tasks, and rollback shims.

## Trigger Test Fixtures

**Positive cases**:
- Evaluate if a Python daemon should be rewritten in Go
- Merge two overlapping Python venvs safely using uv
- Reconcile duplicated launchd/systemd units after consolidation

**Negative cases**:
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
