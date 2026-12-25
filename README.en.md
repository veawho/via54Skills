<!-- via54Lab-brand-header:start -->
<div align="center">
  <img src="./assets/via54-icon-128.png?v=70" alt="via54Skills" width="64" height="64" />
  <br/>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/via54lab-mark-dark.svg?v=71" />
    <img src="./assets/via54lab-mark.svg?v=71" alt="54" height="36" />
  </picture>
  <p><strong>via54Skills</strong></p>
</div>
<!-- via54Lab-brand-header:end -->

<!-- via54Lab-growth-cta:start -->
<p align="center">
  <a href="https://via54.net/index/plugin-via54skills.html"><strong>🚀 Skills Guide</strong></a> · 
  <a href="https://veawho.github.io/via54Skills/en/"><strong>📚 Bilingual Docs</strong></a> · 
  <a href="https://via54.net/index/blog/sovereign-5-node-ai-mesh-askpass-aaif-skills.html"><strong>📖 AAIF Governance</strong></a> · 
  <a href="https://via54.net/mcp"><strong>🔌 MCP Index</strong></a> · 
  <a href="https://via54.net/index/services.html?utm_source=github&utm_medium=readme&utm_campaign=via54Skills"><strong>🛠️ Custom Dev (30s Estimate)</strong></a>
</p>
<p align="center"><sub>Enterprise private deployment, RAG tuning &amp; custom MCP integration — <a href="https://via54.net/index/services.html?utm_source=github&utm_medium=readme&utm_campaign=via54Skills">get a 30s estimate &amp; full source code delivery on via54.net</a>.</sub></p>
<!-- via54Lab-growth-cta:end -->

# via54Skills

> **Language / 语言**: [← 中文（默认）](README.md) · **English**

Cross-compatible Agent Skills Single Source of Truth (SSOT) for Hermes Agent, Claude Code, OpenClaw, OpenCode, Codex CLI, and Gemini CLI, compliant with the **AAIF / agentskills.io** progressive-disclosure standard.

## v2.0 Standards

- **Canonical Layout**: Every skill MUST live at `skills/<slug>/SKILL.md` with optional `references/` and `scripts/` subdirectories.
- **Naming Convention**: Lowercase kebab-case (`via54-<domain>-<action>`, matching `^[a-z0-9]+(-[a-z0-9]+)*$`, max 64 chars).
- **Progressive Disclosure**: Each `SKILL.md` MUST stay ≤250 lines and include explicit `## When to Use` and `## When NOT to Use` boundaries.
- **Contract & OpSec Gate**: [`skills/registry.json`](skills/registry.json) enforces >=3 positive/negative trigger fixtures and mutex arbitration rules; CI runs `python3 scripts/validate_skills.py` and `--scan-dist` to block private IPs/CIDRs, internal hostnames, personal absolute paths, and secret prefixes.

## Catalog — All 17 Canonical Skills (One-Click Access)

| Skill | What It Does (Plain English) | Quick Links |
|---|---|---|
| `via54-askpass` | Pops up one safe native dialog whenever an AI agent or terminal needs a password, API key, or TOTP code so secrets never touch chat. | [Skill](skills/via54-askpass/SKILL.md) · [Docs](https://veawho.github.io/via54Skills/en/skills/via54-askpass) |
| `via54-medit` | Ask a clinical question and it searches PubMed, OpenAlex, and other sources in parallel, deduplicates results, and grades evidence quality. | [Skill](skills/via54-medit/SKILL.md) · [Docs](https://veawho.github.io/via54Skills/en/skills/via54-medit) |
| `via54-evidence-slide-audit` | Checks every slide claim and citation against the original PDF, highlights exact proof boxes, and scores slide layout to stop overlaps. | [Skill](skills/via54-evidence-slide-audit/SKILL.md) · [Docs](https://veawho.github.io/via54Skills/en/skills/via54-evidence-slide-audit) |
| `via54-sciforge` | Runs end-to-end research workflows: literature synthesis, sandboxed simulations with stats tests, evolutionary optimization, and report drafting. | [Skill](skills/via54-sciforge/SKILL.md) · [Docs](https://veawho.github.io/via54Skills/en/skills/via54-sciforge) |
| `via54-socialroi` | Estimates search lift, e-commerce spillover, AI recommendation share, and ROI before you spend budget on Chinese or global social platforms. | [Skill](skills/via54-socialroi/SKILL.md) · [Docs](https://veawho.github.io/via54Skills/en/skills/via54-socialroi) |
| `via54-prompt-generation` | Turns a Chinese brief or reference image into tailored English prompts and storyboards for 17 AI image and video platforms. | [Skill](skills/via54-prompt-generation/SKILL.md) · [Docs](https://veawho.github.io/via54Skills/en/skills/via54-prompt-generation) |
| `via54-feishu` | Connects AI agents to Feishu/Lark bots (long connections with deduplication) and archives group chat histories and attachments locally. | [Skill](skills/via54-feishu/SKILL.md) · [Docs](https://veawho.github.io/via54Skills/en/skills/via54-feishu) |
| `via54-hermes-pitfalls` | Step-by-step triage playbook when Hermes Agent looks alive but stops responding, locks its SQLite database, or drops channels. | [Skill](skills/via54-hermes-pitfalls/SKILL.md) · [Docs](https://veawho.github.io/via54Skills/en/skills/via54-hermes-pitfalls) |
| `via54-runtime-consolidation` | Helps you decide whether to merge duplicated Python virtual environments/daemons or rewrite a heavy service into a single Go binary. | [Skill](skills/via54-runtime-consolidation/SKILL.md) · [Docs](https://veawho.github.io/via54Skills/en/skills/via54-runtime-consolidation) |
| `via54-os-binary-ops` | Fixes everyday OS deployment headaches: silent zero-popup Windows Scheduled Tasks, macOS Gatekeeper blocks, and Linux systemd auto-start. | [Skill](skills/via54-os-binary-ops/SKILL.md) · [Docs](https://veawho.github.io/via54Skills/en/skills/via54-os-binary-ops) |
| `via54-sovereign-mesh` | Connects your desktop, laptop, NAS, and cloud server into a private mesh so AI tasks automatically route to the best machine by load. | [Skill](skills/via54-sovereign-mesh/SKILL.md) · [Docs](https://veawho.github.io/via54Skills/en/skills/via54-sovereign-mesh) |
| `via54-brand-pipeline` | Generates every web and desktop icon/logo from one master SVG, handles light/dark variants, and prevents duplicate logos in headers. | [Skill](skills/via54-brand-pipeline/SKILL.md) · [Docs](https://veawho.github.io/via54Skills/en/skills/via54-brand-pipeline) |
| `via54-git-sovereignty` | Syncs repos across local Gitea and GitHub without leaking private repos, audits Dependabot/PRs via `gh`, cleans lockfiles, and protects branches. | [Skill](skills/via54-git-sovereignty/SKILL.md) · [Docs](https://veawho.github.io/via54Skills/en/skills/via54-git-sovereignty) |
| `via54-nas-dsm-ops` | Runs always-on tools and single-page dashboards cleanly on a Synology NAS with reverse proxy, Docker, ffmpeg7, and cron snapshots. | [Skill](skills/via54-nas-dsm-ops/SKILL.md) · [Docs](https://veawho.github.io/via54Skills/en/skills/via54-nas-dsm-ops) |
| `via54-webauth` | Lets AI agents log into websites through self-hosted Vaultwarden using domain-bound blind fill, isolated browsers, and AES-256-GCM encrypted sessions. | [Skill](skills/via54-webauth/SKILL.md) · [Docs](https://veawho.github.io/via54Skills/en/skills/via54-webauth) |
| `via54-download` | Runs multi-connection resumable downloads for large files, Metalink mirrors, BitTorrent/magnet/eD2K links, and authenticated browser handoffs via MCP or CLI. | [Skill](skills/via54-download/SKILL.md) · [Docs](https://veawho.github.io/via54Skills/en/skills/via54-download) |
| `via54-scholabot` | Fast single-binary Go CLI for multi-source academic search, SEC EDGAR filings, OpenFDA FAERS pharmacovigilance reports, and DOI open-access lookups. | [Skill](skills/via54-scholabot/SKILL.md) · [Docs](https://veawho.github.io/via54Skills/en/skills/via54-scholabot) |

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
