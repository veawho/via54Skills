# Sanitized Multi-Node Mesh Topology Template

| Node Role | Placeholder IP | Responsibilities |
|---|---|---|
| `<workstation-node>` | `192.0.2.10` | Primary interactive coding & desktop GUI |
| `<worker-node>` | `192.0.2.20` | Headless Linux CLI agents & GPU standby |
| `<nas-host>` | `192.0.2.30` | 24/7 control plane, Gitea, KB, static portal |
| `<cloud-edge>` | `203.0.113.10` | Controlled public TLS reverse proxy |
