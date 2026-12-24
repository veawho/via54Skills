# Synology DSM Portal & Docker Pattern

1. Serve single-page dashboards as static HTML/JS with pre-compressed `.gz` files.
2. Write live cluster JSON snapshots atomically (`.tmp` -> `os.replace`) via a 1-minute cron collector.
3. Place TLS/auth reverse proxy in front of internal container ports.
4. Keep sudo/API credentials out of scripts; prompt exclusively via `via54askpass`.
