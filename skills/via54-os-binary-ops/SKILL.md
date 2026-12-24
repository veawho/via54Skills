---
name: via54-os-binary-ops
description: Use when deploying native binaries on macOS (Gatekeeper/xattr/launchd), Windows (zero-popup GUI-subsystem launcher and Scheduled Tasks), or Linux (systemd user/system services).
license: MIT
metadata:
  author: veawho
  version: 2.0.0
  tags: macos gatekeeper launchd windows scheduled-task zero-popup systemd
---

# via54-os-binary-ops — Cross-Platform Native Binary & Zero-Popup Service Ops

> **中文摘要**: via54-os-binary-ops — 跨平台原生二进制部署与零弹窗守护运维。Use when deploying native binaries on macOS (Gatekeeper/xattr/launchd), Windows (zero-popup GUI-subsystem launcher and Scheduled Tasks), or Linux (systemd user/system services).

## When to Use

- macOS 12+ Gatekeeper / `com.apple.quarantine` / `com.apple.provenance` / `spctl` / `launchd` throttle issues.
- Windows Scheduled Task console popup elimination via GUI-subsystem wrapper (`via54-run.exe` pattern), SID hostname-change fixes, and log redirection.
- Linux `systemd` service hardening and restart policy setup.

## When NOT to Use

- Do NOT use for interactive password/token/confirmation dialogs (use `via54-askpass`).
- Do NOT use to decide whether to merge venvs or rewrite Python in Go (use `via54-runtime-consolidation`).

## Platform Quick Reference

| OS | Common Issue | Standard Fix |
|---|---|---|
| **macOS** | Gatekeeper rejects binary / `launchd` throttle | Install in user-owned bin, strip quarantine xattr, keep foreground exit clean |
| **Windows** | Scheduled Task flashes cmd/pwsh window | Wrap execution with GUI-subsystem launcher + `--log <file>`, `Hidden=true`, use `$env:COMPUTERNAME\<user>` SID |
| **Linux** | Crash-loop / missing PATH in cron/systemd | Explicit `Environment=PATH=...`, `Restart=on-failure`, `RestartSec=5` |

> **中文注释**: Windows 侧已吸收零弹窗治理规范，避免与旧 `via54macfix` 或独立弹窗技能重复。

See `references/macos-gatekeeper.md` and `references/windows-zero-popup.md` for full runbooks.
