# Windows Zero-Popup Scheduled Task Pattern

1. Build a tiny GUI-subsystem launcher (`-H=windowsgui` in Go) that spawns child commands with `CREATE_NO_WINDOW` and redirects stdout/stderr to a log file.
2. Register tasks with `Hidden=$true` and `$env:COMPUTERNAME\<username>` (never stale pre-rename hostnames).
3. Offload 24/7 services from desktop workstations onto Linux/NAS hosts whenever possible.
