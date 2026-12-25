# via54-download — Multi-Connection & Multi-Protocol Download Engine

- **Slug**: `via54-download` · **Version**: `v1.0.0` · **Source**: `skills/via54-download/SKILL.md`
- **Triggers**: `multi-connection download`, `via54dl download`, `resumable download`, `browser download handoff`

## When to Use

- Downloading large HTTP/HTTPS files with multi-connection Range splitting and AIMD adaptive concurrency.
- Resuming interrupted downloads via `.via54ctl` control files or fetching multi-mirror Metalink (`.meta4`/`.metalink`) archives.
- Downloading BitTorrent `.torrent`, `magnet:`, or `ed2k://|file|...` sources.
- Applying HTTP CONNECT / SOCKS5 proxies, rate limits, SHA256 verification, or browser session handoff (`handoff_download`).

## When NOT to Use

- Do NOT use for quick single-line HTTP health probes, small REST JSON API calls, or HTML scraping (use `curl` or web reader tools).
- Do NOT use for website login vaulting or isolated browser automation (use `via54-webauth`, then hand off protected file downloads to `handoff_download`).
- Do NOT use for interactive password, API key, or TOTP prompts (use `via54-askpass`).

## Control Plane Priority

1. **MCP First (`via54-download`, 9 stdio tools)**: `probe_url`, `download`, `handoff_download`, `list_downloads`, `get_download`, `pause_download`, `resume_download`, `cancel_download`, `download_stats`.
2. **CLI Fallback (`via54dl` / `python -m via54dl`)**: Zero-dependency Python CLI supporting `download`, `probe`, `handoff`, `serve`, `mcp`, and `bench`.
3. **HTTP REST + SSE**: `python -m via54dl serve --port 8770 --token <token>`.

## Trigger Test Fixtures

**Positive cases**:
- Download a large ISO with multi-connection Range splitting and resume support
- Hand off an authenticated browser download with Cookie and Referer headers
- Fetch a magnet link or Metalink archive via via54dl MCP tools

**Negative cases**:
- Run a quick curl health check against a local status endpoint
- Log into an admin web portal using Vaultwarden blind fill
- Run clinical PICO extraction across PubMed studies
