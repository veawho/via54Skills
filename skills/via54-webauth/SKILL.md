---
name: via54-webauth
description: Use when an AI agent needs to manage website credentials in a self-hosted Vaultwarden/Bitwarden vault or run authenticated browser automation with zero-knowledge domain-bound blind DOM login, RFC 6238 TOTP injection, isolated browser sessions, and encrypted cookie persistence.
license: MIT
metadata:
  author: veawho
  version: 1.0.0
  tags: webauth vaultwarden bitwarden mcp playwright blind-login totp browser-security
---

# via54-webauth — Zero-Knowledge Website Credential & Browser Execution Broker

> **中文摘要**: via54-webauth — 基于自托管 Vaultwarden/Bitwarden + 域名绑定盲填注入 + 隔离浏览器上下文 + AES-256-GCM 加密会话态的零知识网页认证规范，确保明文密码与 TOTP 动态码永不进入大模型上下文。

## When to Use

- Accessing or automating authenticated web portals where no official CLI or OAuth API exists.
- Managing website logins and TOTP codes in a self-hosted Vaultwarden / Bitwarden vault via opaque account handles (`acc_*`).
- Reusing isolated, AES-256-GCM encrypted Playwright `storageState` sessions across agent runs without touching the user's daily browser profile.

## When NOT to Use

- Do NOT use for plain interactive password/API-key/sudo prompts outside website login automation (use `via54-askpass`).
- Do NOT use when an official REST/GraphQL API, CLI, or OAuth MCP already covers the task (prefer API-first L1).
- Do NOT use to bypass CAPTCHAs, anti-bot challenges, QR/Passkey prompts, or payment gates.

## Authentication Priority (L1 → L4)

1. **L1 · API / OAuth First**: Prefer official CLI, REST API, or MCP tools over browser driving whenever available.
2. **L2 · Encrypted Session Reuse**: Open an isolated per-site browser context via `webauth_open_session(site_key, url)`. Saved AES-256-GCM `storageState` (`<state-dir>/<site_key>.v54sess`) is restored automatically.
3. **L3 · Domain-Bound Blind Login + Live TOTP**: Fetch an opaque handle via `webauth_list_accounts(domain)`, then call `webauth_blind_login`. The broker enforces top-frame origin pinning, prompts `via54askpass confirm`, injects credentials and live TOTP directly into the DOM, wipes memory, and never returns plaintext secrets.
4. **L4 · Human-in-the-Loop Handoff**: Stop immediately and hand off to the user for CAPTCHA/Turnstile/slider checks, QR or Passkey/WebAuthn logins, SMS codes, payments, or account risk alerts.

## MCP Tools (10)

| Tool | Purpose |
| :--- | :--- |
| `webauth_status` | Check `<vaultwarden-url>` health, `bw` CLI status, Playwright availability, and encrypted session counts |
| `webauth_unlock` | Unlock Vaultwarden in process memory via `via54askpass` (`BW_SESSION` never hits disk) |
| `webauth_lock` | Lock Vaultwarden and wipe the in-memory session and handle table |
| `webauth_list_accounts` | List login entries as opaque handles (`acc_*`) with masked usernames and `allowed_origins` |
| `webauth_open_session` | Open an isolated per-site browser context pinned to `url` origin, restoring encrypted `storageState` if present |
| `webauth_inspect_page` | Return URL, title, visible controls/selectors, and text preview (never reads password values) |
| `webauth_blind_login` | Verify top-frame origin pinning, confirm via `via54askpass`, blind-fill username/password/live-TOTP straight into DOM |
| `webauth_act` | Execute `goto`, `click`, `fill`, `select`, `press`, `wait`, or `screenshot` (blocks raw `fill` on `input[type="password"]`; confirms `risk="high"`) |
| `webauth_save_session` | Encrypt `storageState` with AES-256-GCM and save atomically |
| `webauth_close_session` | Close the isolated browser session cleanly (optionally saving encrypted state first) |

## Standard Workflow

```text
1. webauth_status()
2. webauth_unlock()                                            # only if locked; uses via54askpass
3. webauth_list_accounts(domain="example.com")                 # returns opaque handle only
4. webauth_open_session(site_key="example_ops", url="https://example.com/dashboard")
5. webauth_inspect_page(session_id)                            # verify restored session state
6. If redirected to login:
     webauth_blind_login(session_id, account_handle, require_confirm=true)
     webauth_save_session(session_id)                          # persist AES-256-GCM cookies
7. webauth_act(session_id, action=..., risk="low"|"high")
8. webauth_close_session(session_id, save_before_close=true)
```

## Hard Security Rules

1. **Never** ask users to paste passwords, TOTP seeds, API keys, or cookies into chat.
2. **Never** fill `input[type="password"]` through `webauth_act(action="fill")`; always use `webauth_blind_login`.
3. **Always** enforce top-frame origin pinning before injecting any credential or TOTP value.
4. **Always** keep `require_confirm=true` on blind login and `risk="high"` on destructive/irreversible writes.
5. **Always** scope Vaultwarden automation to a dedicated low-privilege account and collection (`Agent-Allowed`); never expose banking or primary email logins.
