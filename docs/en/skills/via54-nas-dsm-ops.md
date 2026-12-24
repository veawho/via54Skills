# via54-nas-dsm-ops — Synology DSM Self-Hosting, Reverse Proxy & Portal Ops

- **Slug**: `via54-nas-dsm-ops` · **Version**: `v1.0.0` · **Source**: `skills/via54-nas-dsm-ops/SKILL.md`
- **Triggers**: `synology dsm ops`, `nas reverse proxy`, `docker control plane`, `static telemetry portal`

## When to Use

- Operating 24/7 self-hosted hubs on Synology DSM (reverse proxy, TLS, Docker Compose, ffmpeg7, cron telemetry).
- Offloading always-on services from Windows workstations onto NAS.
- Building zero-CORS same-origin static portals backed by periodic JSON collectors (`.json` + `.gz`).

## When NOT to Use

- Do NOT publish real NAS LAN IPs, tailnet URLs, DSM account names, or sudo passwords in public docs.
- Do NOT use for general multi-node routing specs unrelated to DSM (use `via54-sovereign-mesh`).
- Do NOT use for Git remote auditing (use `via54-git-sovereignty`).

## Trigger Test Fixtures

**Positive cases**:
- Deploy a lightweight Go/Python service in Docker on Synology DSM
- Serve a live single-page status portal from a 1-minute cron JSON snapshot
- Audit and trim unused DSM packages cleanly

**Negative cases**:
- Design cross-host AI agent routing policies
- Fix Windows Scheduled Task console popups
- Audit GitHub Dependabot PRs

## Recommended Architecture Pattern

1. **Offload Always-On Daemons**: Host knowledge base, Git server, OAuth proxy, and dashboards on NAS (`<nas-host>`) instead of desktop laptops.
2. **Same-Origin Static Portal**: Run a 1-minute cron collector that writes `<portal-root>/assets/ui/mesh_live.json` + `.gz` so the browser UI loads instantaneously with zero CORS errors.
3. **Minimal Package Surface**: Periodically audit DSM packages and remove unused heavy runtimes (such as duplicate WebStation/OAuth services) only after verifying dependent services.
4. **Sudo & Secrets**: Never store sudo passwords in scripts or chat; invoke `via54askpass` or interactive SSH prompts.

> **中文注释**: 本技能只保留脱敏后的 DSM 通用架构模式，实际节点端口与路径请留存于私有基础设施仓。

See `references/portal-and-docker-patterns.md`.
