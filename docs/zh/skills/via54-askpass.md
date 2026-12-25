# via54-askpass — 跨平台唯一凭据与确认弹窗

- **标识符**: `via54-askpass` · **版本**: `v1.4.0` · **路径**: `skills/via54-askpass/SKILL.md`
- **触发词**: `凭据弹窗`、`输入密码`、`安全输入APIKey`、`动态验证码TOTP`

## 适用场景（When to Use）

- Any time a CLI, script, or AI agent needs a password, API key, token, SSH passphrase, TOTP code, `sudo` password, or explicit high-risk confirmation.
- Replacing legacy WinForms, Tkinter, `Read-Host -AsSecureString`, `getpass`, `zenity`, `osascript`, or GCM modal prompts.
- Storing secrets directly into encrypted vault storage via `via54askpass vault`.

## 互斥边界（When NOT to Use）

- Do NOT ask users to paste secrets directly into chat.
- Do NOT use for general Windows Scheduled Task window-hiding (use `via54-os-binary-ops`).
- Do NOT use for GitHub security alert scanning (use `via54-git-sovereignty`).

## 正负触发测试示例

**正例（应触发）**：
- Need a sudo password via via54askpass
- Prompt user for API key without chat leakage
- Request TOTP code for SSH login

**负例（不应触发）**：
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

## 零泄漏 MCP 集成（v1.4.0）

- **不单独起 `via54_askpass_mcp.py` 进程**，零泄漏能力直接并入现有 MCP：
  - `via54-ops`：`ops_askpass_confirm`（只返回布尔值）、`ops_askpass_vault_store`（物理丢弃 `stdout` 直接加密入库）
  - `via54-webauth`：在进程内私有调用 `secret / pass / totp`，绝不把明文返回给大模型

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
