---
name: via54-git-sovereignty
description: Use when managing self-hosted Gitea and GitHub dual-push privacy boundaries, running gh CLI Dependabot/PR security audits, cleaning duplicate/ghost lockfiles, or applying lightweight branch protection.
license: MIT
metadata:
  author: veawho
  version: 1.0.0
  tags: git gitea github dependabot security-audit lockfile branch-protection
---

# via54-git-sovereignty — Dual-Remote Git Isolation, gh Security Audit & Lockfiles

> **中文摘要**: via54-git-sovereignty — 双端 Git 隐私隔离、安全审计与锁文件治理。Use when managing self-hosted Gitea and GitHub dual-push privacy boundaries, running gh CLI Dependabot/PR security audits, cleaning duplicate/ghost lockfiles, or applying lightweight branch protection.

## When to Use

- Auditing repositories via `gh` CLI for Dependabot alerts, stale/conflicting PRs, Secret Scanning coverage, and Actions failures.
- Enforcing strict separation between private self-hosted Gitea-only repos and public/mirrored GitHub repos.
- Resolving dual lockfiles (`package-lock.json` + `pnpm-lock.yaml`), registry URL drift, or ghost dev-dependency trees.

## When NOT to Use

- Do NOT run `git filter-repo` history rewrites without an offline bare-repo backup and explicit multi-remote rollback plan.
- Do NOT delete repositories when read-only `gh repo archive` satisfies lifecycle retirement.
- Do NOT use for general NAS DSM Docker configuration (use `via54-nas-dsm-ops`).

## Non-Negotiable Safeguards

1. **Strict Remote Isolation**: Maintain an explicit allowlist of self-hosted-only private repositories; verify pre-push so they never leak to public GitHub.
2. **Audit Workflow (`gh` CLI)**: Check default-branch CI, open PR mergeability/diff size, paginated Dependabot alerts, Code/Secret Scanning metadata (never echo secret values!), and branch protection.
3. **Lockfile Hygiene**: One package manager per repo matching CI; regenerate against canonical `registry.npmjs.org` when refreshing locks for Dependabot; never blindly override breaking majors (test build!).
4. **Lightweight Protection**: Protect public default branches with `allow_force_pushes=false` and `allow_deletions=false` without blocking single-owner fast-forward pushes.

> **中文注释**: 历史仓退场一律优先 **只读 Archive（绝不 Delete）**，且先更新下游链接与 Profile 文档。

See `references/security-audit-checklist.md`.
