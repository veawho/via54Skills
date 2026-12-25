# via54-webauth — 零知识网站凭据与隔离浏览器执行代理

- **标识符**: `via54-webauth` · **版本**: `v1.0.0` · **路径**: `skills/via54-webauth/SKILL.md`
- **触发词**: `网站自动登录`、`Vaultwarden盲填`、`隔离浏览器会话`、`加密Cookie复用`

## 适用场景（When to Use）

- 在没有官方 CLI / OAuth API 的后台或门户上，由 Agent 安全执行已登录状态下的网页操作。
- 通过自托管 Vaultwarden / Bitwarden 配合不透明句柄（`acc_*`）管理网站账密与 TOTP 动态码。
- 在不触碰日常主力浏览器 Profile 的前提下，跨会话复用 AES-256-GCM 加密的 `storageState`。

## 互斥边界（When NOT to Use）

- 非网站登录场景下的密码 / API Key / sudo / 确认弹窗 → 使用 `via54-askpass`。
- 目标站点已有官方 API / CLI / OAuth MCP 时优先直接调用（L1）。
- 遇到验证码、滑块、扫码登录、Passkey/WebAuthn 或支付环节时严禁绕过，立即转人工。

## 四级认证策略（L1 → L4）

1. **L1 · API / OAuth 优先**：能走 CLI / API / MCP 就不碰浏览器。
2. **L2 · 加密会话复用**：`webauth_open_session` 自动解密恢复对应站点的 `*.v54sess`。
3. **L3 · 域名绑定盲填 + 实时 TOTP**：`webauth_list_accounts` 返回句柄，`webauth_blind_login` 强校验顶层域名 + `via54askpass confirm` 确认后直写 DOM，明文绝不进大模型上下文。
4. **L4 · 人工接管红线**：验证码 / 扫码 / Passkey / 短信验证 / 支付 / 风控告警立即暂停通知用户。

## 正负触发测试示例

**正例（应触发）**：
- Log into an admin portal via Vaultwarden without exposing the password to the LLM
- Reuse an AES-256-GCM encrypted Playwright storageState session safely
- Inject a live RFC 6238 TOTP code using domain-bound blind fill

**负例（不应触发）**：
- Prompt for a local sudo password via via54askpass
- Run a clinical PubMed PICO literature review
- Audit GitHub Dependabot alerts with gh CLI
