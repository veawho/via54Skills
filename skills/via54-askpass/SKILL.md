---
name: via54-askpass
description: Use when an AI agent or terminal script needs a password, API key, token, TOTP code, sudo passphrase, or high-risk confirmation via the native via54askpass dialog without echoing secrets.
license: MIT
metadata:
  author: veawho
  version: 1.4.0
  tags: security askpass credentials totp vault secret-prompt
---

# via54-askpass — Sole Cross-Platform Credential & Confirmation Prompt

> **中文摘要**: via54-askpass — 跨平台唯一凭据与确认弹窗。Use when an AI agent or terminal script needs a password, API key, token, TOTP code, sudo passphrase, or high-risk confirmation via the native via54askpass dialog without echoing secrets.

## When to Use

- Any time a CLI, script, or AI agent needs a password, API key, token, SSH passphrase, TOTP code, `sudo` password, or explicit high-risk confirmation.
- Replacing legacy WinForms, Tkinter, `Read-Host -AsSecureString`, `getpass`, `zenity`, `osascript`, or GCM modal prompts.
- Storing secrets directly into encrypted vault storage via `via54askpass vault`.

## When NOT to Use

- Do NOT ask users to paste secrets directly into chat.
- Do NOT use for general Windows Scheduled Task window-hiding (use `via54-os-binary-ops`).
- Do NOT use for GitHub security alert scanning (use `via54-git-sovereignty`).

## Standard Invocations

```bash
via54askpass secret --title "<service>" --prompt "<description>" --note "<purpose>" --lang zh
via54askpass totp --title "<service>" --lang zh
via54askpass confirm --title "<action>" --prompt "<summary>" --command "<cmd>" --lang zh
via54askpass pass                         # Reuse unlocked master session if active
via54askpass vault --vault-key <key-name> # Prompt and store encrypted into vault
```

> **中文注释**: `stdout` 仅输出单行原始 UTF-8 值（`--no-newline` 去换行）；提示与错误全走 `stderr`。严禁回显、记录、总结或落盘返回值。

## Zero-Leak MCP Integration

Do NOT spawn a standalone `via54_askpass_mcp.py` server. Zero-leak access is integrated directly into existing MCP servers:

- **Exposed via `via54-ops` MCP** (safe, no plaintext returned to LLM):
  - `ops_askpass_confirm(title, prompt, command?, lang?)` — opens the native `via54askpass confirm` dialog and returns only `{ approved, exit_code, status }`. Helper prompt only; does not replace code-level confirmation gates inside high-risk tools.
  - `ops_askpass_vault_store(vault_key, title?, prompt?, note?, lang?)` — opens `via54askpass vault` and encrypts the entered secret directly into `v54-vault`, discarding `stdout` (`DEVNULL`) so plaintext never enters LLM context.
- **Private in-process consumption (`via54-webauth` MCP & CLI scripts)**:
  - `secret`, `pass`, and `totp` MUST NEVER be exposed as plaintext-returning MCP tools. Callers such as `webauth_unlock`, `webauth_blind_login`, and `webauth_act(risk="high")` invoke `via54askpass` privately in-process and wipe/scrub values immediately.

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
