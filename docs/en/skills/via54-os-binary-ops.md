# via54-os-binary-ops — Cross-Platform Native Binary & Zero-Popup Service Ops

- **Slug**: `via54-os-binary-ops` · **Version**: `v2.0.0` · **Source**: `skills/via54-os-binary-ops/SKILL.md`
- **Triggers**: `windows zero popup`, `scheduled task console flash`, `macos gatekeeper fix`, `launchd deploy`

## When to Use

- macOS 12+ Gatekeeper / `com.apple.quarantine` / `com.apple.provenance` / `spctl` / `launchd` throttle issues.
- Windows Scheduled Task console popup elimination via GUI-subsystem wrapper (`via54-run.exe` pattern), SID hostname-change fixes, and log redirection.
- Linux `systemd` service hardening and restart policy setup.

## When NOT to Use

- Do NOT use for interactive password/token/confirmation dialogs (use `via54-askpass`).
- Do NOT use to decide whether to merge venvs or rewrite Python in Go (use `via54-runtime-consolidation`).

## Trigger Test Fixtures

**Positive cases**:
- Convert a flashing Windows Scheduled Task to a zero-popup GUI wrapper
- Fix macOS com.apple.quarantine rejecting a native Go binary
- Debug systemd or launchd auto-restart throttling

**Negative cases**:
- Prompt user for sudo password or API key
- Evaluate rewriting a Python service in Go
- Configure Synology DSM reverse proxy

## Platform Quick Reference

| OS | Common Issue | Standard Fix |
|---|---|---|
| **macOS** | Gatekeeper rejects binary / `launchd` throttle | Install in user-owned bin, strip quarantine xattr, keep foreground exit clean |
| **Windows** | Scheduled Task flashes cmd/pwsh window | Wrap execution with GUI-subsystem launcher + `--log <file>`, `Hidden=true`, use `$env:COMPUTERNAME\<user>` SID |
| **Linux** | Crash-loop / missing PATH in cron/systemd | Explicit `Environment=PATH=...`, `Restart=on-failure`, `RestartSec=5` |

> **中文注释**: Windows 侧已吸收零弹窗治理规范，避免与旧 `via54macfix` 或独立弹窗技能重复。

See `references/macos-gatekeeper.md` and `references/windows-zero-popup.md` for full runbooks.
