# via54-askpass — Sole Cross-Platform Credential & Confirmation Prompt

- **Slug**: `via54-askpass` · **Version**: `v1.4.0` · **Source**: `skills/via54-askpass/SKILL.md`
- **Triggers**: `askpass prompt`, `credential dialog`, `totp prompt`, `vault secret`

## When to Use

- Any time a CLI, script, or AI agent needs a password, API key, token, SSH passphrase, TOTP code, `sudo` password, or explicit high-risk confirmation.
- Replacing legacy WinForms, Tkinter, `Read-Host -AsSecureString`, `getpass`, `zenity`, `osascript`, or GCM modal prompts.
- Storing secrets directly into encrypted vault storage via `via54askpass vault`.

## When NOT to Use

- Do NOT ask users to paste secrets directly into chat.
- Do NOT use for general Windows Scheduled Task window-hiding (use `via54-os-binary-ops`).
- Do NOT use for GitHub security alert scanning (use `via54-git-sovereignty`).

## Trigger Test Fixtures

**Positive cases**:
- Need a sudo password via via54askpass
- Prompt user for API key without chat leakage
- Request TOTP code for SSH login

**Negative cases**:
- Consolidate Python venvs
- Search PubMed papers for clinical guideline
- Design multi-node Tailscale router

## Standard Invocations

```bash
via54askpass secret --title "<service>" --prompt "<description>" --note "<purpose>" --lang zh
via54askpass totp --title "<service>" --lang zh
via54askpass confirm --title "<action>" --prompt "<summary>" --command "<cmd>" --lang zh
via54askpass pass                         # Reuse unlocked master session if active
via54askpass vault --vault-key <key-name> # Prompt and store encrypted into vault
```

> **中文注释**: `stdout` 仅输出单行原始 UTF-8 值（`--no-newline` 去换行）；提示与错误全走 `stderr`。严禁回显、记录、总结或落盘返回值。

## Zero-Leak MCP Integration (v1.4.0)

- Do **not** spawn a standalone `via54_askpass_mcp.py` process. Integrate directly into existing MCP servers:
  - `via54-ops`: `ops_askpass_confirm` (boolean only) and `ops_askpass_vault_store` (discards `stdout` and encrypts directly into vault)
  - `via54-webauth`: consumes `secret / pass / totp` strictly in-process without ever returning plaintext to the LLM

## Exit Codes

| Code | Meaning |
|---:|---|
| `0` | Success (value written to `stdout`) |
| `1` | User cancelled |
| `2` | Invalid arguments |
| `3` | No desktop session available |
| `4` | Timed out |
| `5` | Validation failed |

## Hard Security Rules

1. Pass secret values only via in-memory variables, stdin pipes, or scoped child-process env vars.
2. Disable GUI prompts in Git (`credential.guiPrompt=false`, `credential.modalPrompt=false`, `core.askPass=<install-dir>/via54askpass.exe`).
3. Verify zero competing popup wrappers remain on PATH.

See `references/cli-reference.md` for full flags and protocol classification details.
