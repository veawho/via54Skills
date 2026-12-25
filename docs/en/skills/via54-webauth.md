# via54-webauth — Zero-Knowledge Website Credential & Browser Execution Broker

- **Slug**: `via54-webauth` · **Version**: `v1.0.0` · **Source**: `skills/via54-webauth/SKILL.md`
- **Triggers**: `blind browser login`, `vaultwarden webauth`, `encrypted storageState`, `origin-pinned login`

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
2. **L2 · Encrypted Session Reuse**: `webauth_open_session(site_key, url)` restores AES-256-GCM encrypted `storageState` automatically.
3. **L3 · Domain-Bound Blind Login + Live TOTP**: `webauth_list_accounts` returns opaque handles; `webauth_blind_login` enforces top-frame origin pinning, confirms via `via54askpass`, and injects secrets straight into the DOM.
4. **L4 · Human-in-the-Loop Handoff**: Stop immediately on CAPTCHAs, QR/Passkey logins, SMS codes, payments, or risk alerts.

## Trigger Test Fixtures

**Positive cases**:
- Log into an admin portal via Vaultwarden without exposing the password to the LLM
- Reuse an AES-256-GCM encrypted Playwright storageState session safely
- Inject a live RFC 6238 TOTP code using domain-bound blind fill

**Negative cases**:
- Prompt for a local sudo password via via54askpass
- Run a clinical PubMed PICO literature review
- Audit GitHub Dependabot alerts with gh CLI
