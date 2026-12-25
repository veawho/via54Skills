---
name: via54-download
description: Use when downloading large files, multi-mirror/Metalink archives, BitTorrent/magnet links, eD2K links, resumable/rate-limited/proxy transfers, SHA256-verified downloads, or browser-handoff authenticated files via via54Download (CLI, REST API, or 9-tool MCP server).
license: MIT
metadata:
  author: veawho
  version: 1.0.0
  tags: download via54dl mcp cli range resume metalink torrent magnet ed2k sha256
---

# via54-download — Multi-Connection & Multi-Protocol Download Engine

> **中文摘要**: via54-download — 零依赖多连接分段下载引擎（HTTP/HTTPS Range、Metalink、BitTorrent/Magnet、eD2K），支持断点续传、自适应并发、代理/限速、SHA256 校验与浏览器鉴权下载接管（MCP 9 工具 + CLI + REST/SSE）。

## When to Use

- Downloading large HTTP/HTTPS files with multi-connection Range splitting and AIMD adaptive concurrency.
- Resuming interrupted transfers safely via `.via54ctl` control files.
- Fetching multi-mirror archives via Metalink (`.meta4` / `.metalink`) with automatic checksum verification.
- Downloading BitTorrent `.torrent` files, `magnet:` links, or `ed2k://|file|...` links.
- Running proxy-routed (HTTP CONNECT / SOCKS5), rate-limited, or SHA256-verified transfers.
- Taking over authenticated downloads from a browser session via `handoff_download` (carrying `Cookie`, `Referer`, and `User-Agent`).

## When NOT to Use

- Do NOT use for quick single-line HTTP health probes, small REST JSON API calls, or HTML page scraping (use `curl` or web reader tools).
- Do NOT use for logging into websites or managing Vaultwarden passwords (use `via54-webauth`, then pass session headers via `handoff_download` only when downloading a protected file).
- Do NOT use for interactive password, API key, or TOTP prompts (use `via54-askpass`).

## Control Plane Priority

1. **MCP First (`via54-download`, 9 stdio tools)**: Prefer native MCP calls when registered in the agent harness.
2. **CLI Fallback (`via54dl` / `python -m via54dl`)**: Zero-dependency Python entrypoint for scripted or headless transfers.
3. **HTTP REST + SSE**: Run `python -m via54dl serve --port 8770 --token <token>` for remote orchestration (`/v1/probe`, `/v1/downloads`, `/v1/events`, `/v1/handoff`; `/health` and `/openapi.json` are unauthenticated).

## MCP Tools (9)

| Tool | Purpose |
| :--- | :--- |
| `probe_url` | Inspect total size, HTTP Range support, Content-Type, and suggested concurrency |
| `download` | Submit an HTTP(S), Metalink, `.torrent`, `magnet:`, or `ed2k:` download task |
| `handoff_download` | Take over a browser download with `cookie`, `referer`, `user_agent`, and extra `headers` |
| `list_downloads` | List all tasks with progress, speed, active connections, and status |
| `get_download` | Query full state and metrics for a single `task_id` |
| `pause_download` | Pause a task while keeping its resume control file intact |
| `resume_download` | Resume a paused or failed task from the saved bitmap/control state |
| `cancel_download` | Cancel a task (`delete_file=true` also removes partial data) |
| `download_stats` | Return aggregate task counts, active connections, and total throughput |

## CLI Cheat-Sheet

```bash
# Probe Range support & recommended connections
python -m via54dl probe https://example.com/archive.iso

# Multi-connection HTTP/HTTPS download (or Metalink .meta4/.metalink)
python -m via54dl download https://example.com/archive.iso -o ./downloads/archive.iso -c 16

# BitTorrent / Magnet (out/dir is always a directory)
python -m via54dl download "magnet:?xt=urn:btih:..." -d ./downloads --seed-time 0 --no-upload

# eD2K link (out/dir is always a directory)
python -m via54dl download "ed2k://|file|archive.iso|123456|0123.../" -d ./downloads

# Authenticated browser handoff
python -m via54dl handoff https://example.com/file.zip --cookie "<cookie>" --referer https://example.com/

# Start REST control plane or MCP stdio server
python -m via54dl serve --port 8770 --token <token> -d ./downloads
python -m via54dl mcp -d ./downloads
```

## Operational Notes

- For long-running MCP transfers, pass `wait=false` and poll `get_download(task_id)` instead of blocking a tool call until timeout.
- For BitTorrent and eD2K tasks, `out_path` / `--out` always represents the **destination directory** (filenames fall back to their parent directory).
- Run `probe_url` before launching high-concurrency jobs; servers reporting no Range support automatically fall back to a single stream.
- Use `--rate` / `rate_limit` or `--proxy` when operating over metered or restricted links, and verify downloaded release artifacts against published SHA256 checksums.
