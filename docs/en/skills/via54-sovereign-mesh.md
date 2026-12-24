# via54-sovereign-mesh — Multi-Node Sovereign AI Mesh & Agent Routing

- **Slug**: `via54-sovereign-mesh` · **Version**: `v1.0.0` · **Source**: `skills/via54-sovereign-mesh/SKILL.md`
- **Triggers**: `multi-node mesh`, `cross-device agent routing`, `mcp fleet dispatch`, `load-balanced failover`

## When to Use

- Designing multi-device AI topologies (primary workstation, thin laptop, 24/7 NAS hub, public cloud edge).
- Setting up capability-tagged task dispatch (`gpu.fast`, `linux`, `win`, `public-edge`) with automatic failover.
- Synchronizing MCP server configs and skill paths from one central registry.

## When NOT to Use

- Do NOT publish real internal IPs, Tailscale hostnames, SSH keys, or ACL tokens (store real topology strictly in private runbooks).
- Do NOT use for Synology DSM-specific package/proxy tasks (use `via54-nas-dsm-ops`).
- Do NOT use for Git remote dual-push rules (use `via54-git-sovereignty`).

## Trigger Test Fixtures

**Positive cases**:
- Design role separation across workstation, thin client, NAS, and cloud edge
- Configure intent-based routing and failover across AI CLI agents
- Keep MCP server registries consistent across multiple agent harnesses

**Negative cases**:
- Configure Synology DSM Docker/ffmpeg7 packages
- Run GitHub Dependabot security audits
- Consolidate Python venvs on one machine

## Reference Topology (Sanitized Placeholders)

- **Workstation (`<workstation-node>`, Windows)**: primary coding/GUI host; keep heavy always-on daemons offloaded to NAS.
- **Thin / GPU Worker (`<worker-node>`, Linux/WSL)**: GPU standby, headless CLI agents, batch jobs.
- **24/7 Hub (`<nas-host>`, Linux)**: control plane, knowledge base, Gitea, reverse proxy, telemetry collector.
- **Public Edge (`<cloud-edge>`, Linux)**: TLS termination and controlled public web ingress only.

## Routing Safeguards

1. Route by explicit capability + live CPU/memory telemetry, never blindly to one host.
2. Tag tasks with unique `task_id`, timeout, and idempotent retry semantics.
3. Degrade gracefully when a peer node sleeps or loses WAN access.

> **中文注释**: 真实网段、主机名与端口清单请仅存私有基础设施仓，本公网技能只提供脱敏架构模板。

See `references/routing-topology-template.md`.
