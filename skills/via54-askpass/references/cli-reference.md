# via54-askpass CLI Reference

All values print raw UTF-8 to stdout (`-n`/`--no-newline` strips trailing newline); diagnostics go to stderr.

- `secret`: masked secret input with reveal toggle
- `totp`: 6-digit OTP verification
- `confirm`: explicit yes/no confirmation with optional `--command` preview
- `pass`: reuse unlocked master passphrase session
- `vault`: encrypt directly into local vault without echoing to stdout
