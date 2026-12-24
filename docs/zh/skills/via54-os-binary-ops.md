# via54-os-binary-ops — 跨平台原生二进制部署与零弹窗守护运维

- **标识符**: `via54-os-binary-ops` · **版本**: `v2.0.0` · **路径**: `skills/via54-os-binary-ops/SKILL.md`
- **触发词**: `Windows零弹窗`、`计划任务黑框治理`、`macOS公证拦截`、`launchd自启排障`

## 适用场景（When to Use）

- macOS 12+ Gatekeeper / `com.apple.quarantine` / `com.apple.provenance` / `spctl` / `launchd` throttle issues.
- Windows Scheduled Task console popup elimination via GUI-subsystem wrapper (`via54-run.exe` pattern), SID hostname-change fixes, and log redirection.
- Linux `systemd` service hardening and restart policy setup.

## 互斥边界（When NOT to Use）

- Do NOT use for interactive password/token/confirmation dialogs (use `via54-askpass`).
- Do NOT use to decide whether to merge venvs or rewrite Python in Go (use `via54-runtime-consolidation`).

## 正负触发测试示例

**正例（应触发）**：
- Convert a flashing Windows Scheduled Task to a zero-popup GUI wrapper
- Fix macOS com.apple.quarantine rejecting a native Go binary
- Debug systemd or launchd auto-restart throttling

**负例（不应触发）**：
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
