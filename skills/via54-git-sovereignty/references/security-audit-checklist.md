# GitHub Security Audit Checklist

1. List repos with `gh repo list <owner> --json name,isPrivate,isArchived,defaultBranchRef`.
2. Fetch paginated Dependabot alerts, open PR mergeability/CI rollups, Secret Scanning status (counts/types only — never secret payloads), and branch protection.
3. Eliminate ghost/duplicate lockfiles, regenerate locks against `registry.npmjs.org`, verify full local build.
4. Archive retired repos read-only (`gh repo archive --yes`); never delete.
