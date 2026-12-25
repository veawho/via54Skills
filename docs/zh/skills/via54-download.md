# via54-download — 多连接与多协议下载引擎

- **标识符**: `via54-download` · **版本**: `v1.0.0` · **路径**: `skills/via54-download/SKILL.md`
- **触发词**: `多连接下载`、`断点续传下载`、`磁力种子下载`、`下载接管加速`

## 适用场景（When to Use）

- 使用 HTTP/HTTPS Range 多连接分段与自适应并发下载大文件。
- 通过 `.via54ctl` 控制文件进行断点续传，或下载 Metalink（`.meta4`/`.metalink`）多镜像聚合包。
- 下载 BitTorrent `.torrent` 种子、`magnet:` 磁力链接或 `ed2k://|file|...` 链接。
- 需要代理（HTTP CONNECT / SOCKS5）、限速、SHA256 校验，或通过 `handoff_download` 接管浏览器带鉴权下载。

## 互斥边界（When NOT to Use）

- 简单的单行健康检查、小 JSON API 请求或网页抓取 → 使用 `curl` 或网页读取工具。
- 网站账密管理、盲填登录或隔离浏览器会话 → 使用 `via54-webauth`（仅在需要接管受保护文件下载时把会话头交给 `handoff_download`）。
- 交互式密码 / API Key / TOTP 弹窗输入 → 使用 `via54-askpass`。

## 控制面优先级

1. **MCP 优先（`via54-download`，9 个 stdio 工具）**：`probe_url`、`download`、`handoff_download`、`list_downloads`、`get_download`、`pause_download`、`resume_download`、`cancel_download`、`download_stats`。
2. **CLI 兜底（`via54dl` / `python -m via54dl`）**：零第三方依赖，`download`、`probe`、`handoff`、`serve`、`mcp`、`bench`。
3. **HTTP REST + SSE**：`python -m via54dl serve --port 8770 --token <token>`。

## 正负触发测试示例

**正例（应触发）**：
- Download a large ISO with multi-connection Range splitting and resume support
- Hand off an authenticated browser download with Cookie and Referer headers
- Fetch a magnet link or Metalink archive via via54dl MCP tools

**负例（不应触发）**：
- Run a quick curl health check against a local status endpoint
- Log into an admin web portal using Vaultwarden blind fill
- Run clinical PICO extraction across PubMed studies
