# via54-git-sovereignty — 双端 Git 隐私隔离、安全审计与锁文件治理

- **标识符**: `via54-git-sovereignty` · **版本**: `v1.0.0` · **路径**: `skills/via54-git-sovereignty/SKILL.md`
- **触发词**: `Git双推隔离`、`GitHub安全审计`、`Dependabot清零`、`锁文件治理`

## 适用场景（When to Use）

- Auditing repositories via `gh` CLI for Dependabot alerts, stale/conflicting PRs, Secret Scanning coverage, and Actions failures.
- Enforcing strict separation between private self-hosted Gitea-only repos and public/mirrored GitHub repos.
- Resolving dual lockfiles (`package-lock.json` + `pnpm-lock.yaml`), registry URL drift, or ghost dev-dependency trees.

## 互斥边界（When NOT to Use）

- Do NOT run `git filter-repo` history rewrites without an offline bare-repo backup and explicit multi-remote rollback plan.
- Do NOT delete repositories when read-only `gh repo archive` satisfies lifecycle retirement.
- Do NOT use for general NAS DSM Docker configuration (use `via54-nas-dsm-ops`).

## 正负触发测试示例

**正例（应触发）**：
- Run a full Dependabot, PR, Secret Scanning, and CI audit via gh CLI
- Remove ghost or duplicate npm/pnpm lockfiles safely
- Apply anti-force-push branch protection across public GitHub repos

**负例（不应触发）**：
- Design multi-node Tailscale agent routing
- Configure Synology DSM reverse proxy
- Consolidate local Python venvs

## Non-Negotiable Safeguards

1. **Strict Remote Isolation**: Maintain an explicit allowlist of self-hosted-only private repositories; verify pre-push so they never leak to public GitHub.
2. **Audit Workflow (`gh` CLI)**: Check default-branch CI, open PR mergeability/diff size, paginated Dependabot alerts, Code/Secret Scanning metadata (never echo secret values!), and branch protection.
3. **Lockfile Hygiene**: One package manager per repo matching CI; regenerate against canonical `registry.npmjs.org` when refreshing locks for Dependabot; never blindly override breaking majors (test build!).
4. **Lightweight Protection**: Protect public default branches with `allow_force_pushes=false` and `allow_deletions=false` without blocking single-owner fast-forward pushes.

> **中文注释**: 历史仓退场一律优先 **只读 Archive（绝不 Delete）**，且先更新下游链接与 Profile 文档。

See `references/security-audit-checklist.md`.
