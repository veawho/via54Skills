<!-- via54Lab-brand-header:start -->
<div align="center">
  <img src="./assets/via54-icon-128.png?v=62" alt="via54Skills" width="64" height="64" />
  <br/>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/via54lab-mark-dark.svg?v=71" />
    <img src="./assets/via54lab-mark.svg?v=71" alt="54" height="36" />
  </picture>
  <p><strong>via54Skills</strong></p>
</div>
<!-- via54Lab-brand-header:end -->

# via54Skills

> **Language / 语言**: [← 中文（默认）](README.md) · **English**

Cross-compatible Agent Skills Single Source of Truth (SSOT) for Hermes Agent, Claude Code, OpenClaw, OpenCode, Codex CLI, and Gemini CLI, compliant with the **AAIF / agentskills.io** progressive-disclosure standard.

## v2.0 Standards

- **Canonical Layout**: Every skill MUST live at `skills/<slug>/SKILL.md` with optional `references/` and `scripts/` subdirectories.
- **Naming Convention**: Lowercase kebab-case (`via54-<domain>-<action>`, matching `^[a-z0-9]+(-[a-z0-9]+)*$`, max 64 chars).
- **Progressive Disclosure**: Each `SKILL.md` MUST stay ≤250 lines and include explicit `## When to Use` and `## When NOT to Use` boundaries.
- **Contract & OpSec Gate**: [`skills/registry.json`](skills/registry.json) enforces >=3 positive/negative trigger fixtures and mutex arbitration rules; CI runs `python3 scripts/validate_skills.py` and `--scan-dist` to block private IPs/CIDRs, internal hostnames, personal absolute paths, and secret prefixes.

## Catalog (14 Canonical Skills)

| Skill | Version | Summary |
|---|---|---|
| [`via54-askpass`](skills/via54-askpass/SKILL.md) | `v1.3.0` | Sole Cross-Platform Credential & Confirmation Prompt |
| [`via54-medit`](skills/via54-medit/SKILL.md) | `v2.0.0` | Multi-Source Evidence-Based Medicine Literature Router |
| [`via54-evidence-slide-audit`](skills/via54-evidence-slide-audit/SKILL.md) | `v1.0.0` | PDF Citation Evidence & Academic Slide Audit |
| [`via54-sciforge`](skills/via54-sciforge/SKILL.md) | `v1.0.0` | Autonomous Scientific Research, Simulation & Evolution |
| [`via54-socialroi`](skills/via54-socialroi/SKILL.md) | `v4.0.0` | Omni-Channel Social ROI, Spillover & GEO Modeling |
| [`via54-prompt-generation`](skills/via54-prompt-generation/SKILL.md) | `v3.1.0` | 17-Platform AI Image & Video Prompt Engine |
| [`via54-feishu`](skills/via54-feishu/SKILL.md) | `v2.0.0` | Feishu/Lark Bot Integration, Archiving & Runbook |
| [`via54-hermes-pitfalls`](skills/via54-hermes-pitfalls/SKILL.md) | `v2.0.0` | Hermes Agent Silent Failures & Recovery Guide |
| [`via54-runtime-consolidation`](skills/via54-runtime-consolidation/SKILL.md) | `v2.0.0` | Python Venv/Daemon Consolidation & Go Rewrite |
| [`via54-os-binary-ops`](skills/via54-os-binary-ops/SKILL.md) | `v2.0.0` | Cross-Platform Native Binary & Zero-Popup Service Ops |
| [`via54-sovereign-mesh`](skills/via54-sovereign-mesh/SKILL.md) | `v1.0.0` | Multi-Node Sovereign AI Mesh & Agent Routing |
| [`via54-brand-pipeline`](skills/via54-brand-pipeline/SKILL.md) | `v1.0.0` | Single-Source Vector Brand & Multi-Platform UI Pipeline |
| [`via54-git-sovereignty`](skills/via54-git-sovereignty/SKILL.md) | `v1.0.0` | Dual-Remote Git Isolation, gh Security Audit & Lockfiles |
| [`via54-nas-dsm-ops`](skills/via54-nas-dsm-ops/SKILL.md) | `v1.0.0` | Synology DSM Self-Hosting, Reverse Proxy & Portal Ops |

> Legacy `via54goport` and `via54merge` have been consolidated into `via54-runtime-consolidation` with compatibility redirect pages in the docs site.

## Install & Validate

```bash
# Validate layout, trigger contract, and OpSec hygiene
python3 scripts/validate_skills.py

# Standalone open-source installer (multi-node managed workstations should use via54Nexus Skills Manager instead)
python3 scripts/sync_skills.py --target claude --mode copy --dry-run

# Build and scan bilingual VitePress documentation
npm run docs:build && python3 scripts/validate_skills.py --scan-dist
```

## License

MIT
