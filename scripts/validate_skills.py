#!/usr/bin/env python3
"""Strict AAIF/agentskills.io + OpSec + trigger-contract validator for via54Skills.

Checks:
1. Canonical layout: all SKILL.md files live strictly under skills/<slug>/SKILL.md
   (zero stray root-level skill directories, zero duplicate names).
2. Frontmatter & Progressive Disclosure:
   - name matches directory slug and ^[a-z0-9]+(-[a-z0-9]+)*$ (<=64 chars)
   - description <= 1024 chars
   - license, metadata.author, metadata.version present
   - SKILL.md body <= 250 lines
   - Required sections: '## When to Use' and '## When NOT to Use'
3. Trigger contract (skills/registry.json):
   - Every canonical skill has >= 3 positive and >= 3 negative trigger test cases
   - Zero banned broad standalone triggers ('同步', '合并', '修复', 'sync', 'merge', 'fix')
   - Zero exact trigger collisions across skills
   - Mutex arbitration pairs declared
4. OpSec redline scanner (skills/, docs/ excluding dist/cache, scripts/ except this file):
   - Private IPv4/CIDR, IPv6 ULA, tailnet/mDNS domains (.ts.net/.local)
   - Windows drive absolute user/project paths, UNC paths, macOS /Users/<name>/ paths
   - Secret prefixes (OpenAI/GitHub/AWS/Feishu AppID/private keys)
   - Specific private workstation/host names
   - Optional .opsec-allowlist.json entries must have owner, reason, expires (ISO date),
     must not be expired, and cannot exempt entire files.
   - Pass --scan-dist to also scan built VitePress output docs/.vitepress/dist.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
REGISTRY_PATH = SKILLS_DIR / "registry.json"
ALLOWLIST_PATH = REPO_ROOT / ".opsec-allowlist.json"

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_SKILL_LINES = 250
MAX_DESC_CHARS = 1024

BANNED_BROAD_TRIGGERS = {
    "同步",
    "合并",
    "修复",
    "升级",
    "优化",
    "整理",
    "sync",
    "merge",
    "fix",
    "upgrade",
    "optimize",
    "clean",
}

OPSEC_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("private_ipv4_10", re.compile(r"\b10\.(?:\d{1,3}\.){2}\d{1,3}(?:/\d{1,2})?\b")),
    ("private_ipv4_192", re.compile(r"\b192\.168\.\d{1,3}\.\d{1,3}(?:/\d{1,2})?\b")),
    ("private_ipv4_172", re.compile(r"\b172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3}(?:/\d{1,2})?\b")),
    ("cgnat_tailscale_ip", re.compile(r"\b100\.(?:6[4-9]|[7-9]\d|1[01]\d|12[0-7])\.\d{1,3}\.\d{1,3}(?:/\d{1,2})?\b")),
    ("ipv6_ula", re.compile(r"\b(?:fc|fd)[0-9a-f]{2}:[0-9a-f:]+\b", re.IGNORECASE)),
    ("tailnet_domain", re.compile(r"\b[a-z0-9-]+\.ts\.net\b", re.IGNORECASE)),
    ("mdns_local", re.compile(r"\b[a-z0-9-]{3,}\.local\b", re.IGNORECASE)),
    ("win_abs_path", re.compile(r"\b[A-Za-z]:[\\/]{1,2}(?:Users|agent|Program Files)[\\/]", re.IGNORECASE)),
    ("unc_path", re.compile(r"(?<!:)\\\\[A-Za-z0-9._-]+\\[A-Za-z0-9$._-]+")),
    ("macos_home_path", re.compile(r"/Users/(?!<)[a-zA-Z0-9._-]+/")),
    ("secret_sk", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{18,}\b")),
    ("secret_ghp", re.compile(r"\bghp_[A-Za-z0-9]{20,}\b")),
    ("secret_ghpat", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{22,}\b")),
    ("secret_aws", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("secret_privkey", re.compile(r"-----BEGIN (?:RSA |OPENSSH |EC |ED25519 )?PRIVATE KEY-----")),
    ("feishu_appid", re.compile(r"\bcli_[a-f0-9]{16,}\b", re.IGNORECASE)),
    ("private_hostname", re.compile(r"\b(?:via54lab-main|via54lab-lpl|via54-nas(?!-dsm)|via54-cloud)\b", re.IGNORECASE)),
]

TEXT_EXTS = {
    ".md", ".mts", ".ts", ".js", ".mjs", ".cjs", ".py", ".json", ".yaml", ".yml",
    ".html", ".css", ".txt", ".sh", ".ps1", ".toml", ".xml", ".svg",
}


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?", text, re.DOTALL)
    if not match:
        raise ValueError("Missing YAML frontmatter delimited by ---")
    raw = match.group(1)
    body = text[match.end():]
    data: dict[str, Any] = {}
    current_map: str | None = None
    for line in raw.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith("  ") and current_map:
            k, sep, v = line.strip().partition(":")
            if sep and isinstance(data.get(current_map), dict):
                data[current_map][k.strip()] = v.strip().strip('"').strip("'")
            continue
        current_map = None
        k, sep, v = line.partition(":")
        if not sep:
            continue
        key = k.strip()
        val = v.strip()
        if val == "":
            data[key] = {}
            current_map = key
        else:
            data[key] = val.strip('"').strip("'")
    return data, body


def load_allowlist(errors: list[str]) -> list[tuple[str, str]]:
    if not ALLOWLIST_PATH.exists():
        return []
    try:
        entries = json.loads(ALLOWLIST_PATH.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f".opsec-allowlist.json invalid JSON: {exc}")
        return []
    if not isinstance(entries, list):
        errors.append(".opsec-allowlist.json must be a JSON array")
        return []
    today = dt.date.today()
    valid: list[tuple[str, str]] = []
    for idx, item in enumerate(entries):
        if not isinstance(item, dict):
            errors.append(f"allowlist[{idx}]: must be an object")
            continue
        for req in ("pattern", "owner", "reason", "expires"):
            if not str(item.get(req, "")).strip():
                errors.append(f"allowlist[{idx}]: missing required field '{req}'")
        pat = str(item.get("pattern", "")).strip()
        if pat in (".*", ".+", "*") or len(pat) < 4:
            errors.append(f"allowlist[{idx}]: overly broad pattern '{pat}' rejected")
            continue
        exp_raw = str(item.get("expires", "")).strip()
        try:
            exp = dt.date.fromisoformat(exp_raw)
            if exp < today:
                errors.append(f"allowlist[{idx}]: expired on {exp_raw}")
                continue
        except ValueError:
            errors.append(f"allowlist[{idx}]: invalid ISO expires date '{exp_raw}'")
            continue
        valid.append((str(item.get("rule", "*")), pat))
    return valid


def is_allowlisted(rule: str, snippet: str, allowlist: list[tuple[str, str]]) -> bool:
    for a_rule, a_pat in allowlist:
        if a_rule in ("*", rule) and a_pat in snippet:
            return True
    return False


def validate_layout_and_skills(errors: list[str]) -> set[str]:
    found: set[str] = set()
    # Disallow any SKILL.md outside skills/<slug>/
    for p in REPO_ROOT.rglob("SKILL.md"):
        rel = p.relative_to(REPO_ROOT)
        if any(part in (".git", "node_modules", "dist", "cache") for part in rel.parts):
            continue
        if len(rel.parts) != 3 or rel.parts[0] != "skills":
            errors.append(f"Non-canonical SKILL.md location (must be skills/<slug>/SKILL.md): {rel}")

    if not SKILLS_DIR.is_dir():
        errors.append("Missing skills/ directory")
        return found

    for child in sorted(SKILLS_DIR.iterdir()):
        if not child.is_dir():
            continue
        slug = child.name
        skill_md = child / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"skills/{slug}: missing SKILL.md")
            continue
        if not NAME_RE.match(slug) or len(slug) > 64:
            errors.append(f"skills/{slug}: invalid slug (must match ^[a-z0-9]+(-[a-z0-9]+)*$, <=64)")
        text = skill_md.read_text(encoding="utf-8")
        lines = text.splitlines()
        if len(lines) > MAX_SKILL_LINES:
            errors.append(f"skills/{slug}/SKILL.md: {len(lines)} lines exceeds {MAX_SKILL_LINES} (split heavy content to references/)")
        try:
            fm, body = parse_frontmatter(text)
        except ValueError as exc:
            errors.append(f"skills/{slug}/SKILL.md: {exc}")
            continue
        name = str(fm.get("name", "")).strip()
        if name != slug:
            errors.append(f"skills/{slug}/SKILL.md: frontmatter name '{name}' != directory slug '{slug}'")
        if name in found:
            errors.append(f"Duplicate skill name: {name}")
        found.add(name)
        desc = str(fm.get("description", "")).strip()
        if not desc or desc == "|" or desc == ">":
            errors.append(f"skills/{slug}/SKILL.md: description must be a non-empty single-line string")
        elif len(desc) > MAX_DESC_CHARS:
            errors.append(f"skills/{slug}/SKILL.md: description length {len(desc)} > {MAX_DESC_CHARS}")
        if not str(fm.get("license", "")).strip():
            errors.append(f"skills/{slug}/SKILL.md: missing license")
        meta = fm.get("metadata") if isinstance(fm.get("metadata"), dict) else {}
        if not str(meta.get("author", "")).strip() or not str(meta.get("version", "")).strip():
            errors.append(f"skills/{slug}/SKILL.md: missing metadata.author or metadata.version")
        if "## When to Use" not in body:
            errors.append(f"skills/{slug}/SKILL.md: missing '## When to Use' section")
        if "## When NOT to Use" not in body:
            errors.append(f"skills/{slug}/SKILL.md: missing '## When NOT to Use' section")
    return found


def validate_registry(found_skills: set[str], errors: list[str]) -> None:
    if not REGISTRY_PATH.is_file():
        errors.append("Missing skills/registry.json contract schema")
        return
    try:
        reg = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"skills/registry.json invalid JSON: {exc}")
        return
    skills = reg.get("skills", [])
    if not isinstance(skills, list) or not skills:
        errors.append("skills/registry.json: 'skills' must be a non-empty array")
        return
    reg_slugs: set[str] = set()
    trigger_owner: dict[str, str] = {}
    for entry in skills:
        slug = str(entry.get("slug", "")).strip()
        if not slug:
            errors.append("registry entry missing slug")
            continue
        reg_slugs.add(slug)
        if not str(entry.get("owner", "")).strip() or not str(entry.get("version", "")).strip():
            errors.append(f"registry[{slug}]: missing owner or version")
        triggers = [str(t).strip() for t in (entry.get("triggers_zh", []) + entry.get("triggers_en", []))]
        if len(triggers) < 4:
            errors.append(f"registry[{slug}]: must define at least 4 zh/en triggers")
        for trig in triggers:
            norm = trig.lower()
            if norm in BANNED_BROAD_TRIGGERS:
                errors.append(f"registry[{slug}]: banned broad standalone trigger '{trig}'")
            if norm in trigger_owner and trigger_owner[norm] != slug:
                errors.append(f"registry trigger collision '{trig}' between {trigger_owner[norm]} and {slug}")
            trigger_owner[norm] = slug
        pos = entry.get("positive_cases", [])
        neg = entry.get("negative_cases", [])
        if len(pos) < 3 or len(neg) < 3:
            errors.append(f"registry[{slug}]: requires >=3 positive_cases and >=3 negative_cases")
    missing_in_reg = sorted(found_skills - reg_slugs)
    missing_on_disk = sorted(reg_slugs - found_skills)
    if missing_in_reg:
        errors.append(f"Skills on disk missing from registry.json: {missing_in_reg}")
    if missing_on_disk:
        errors.append(f"Skills in registry.json missing on disk: {missing_on_disk}")
    if not reg.get("mutex_arbitration"):
        errors.append("skills/registry.json: missing mutex_arbitration rules")


def scan_opsec(errors: list[str], allowlist: list[tuple[str, str]], scan_dist: bool) -> int:
    roots = [SKILLS_DIR, REPO_ROOT / "docs", REPO_ROOT / "scripts"]
    if scan_dist:
        dist_dir = REPO_ROOT / "docs" / ".vitepress" / "dist"
        if not dist_dir.is_dir():
            errors.append("--scan-dist requested but docs/.vitepress/dist does not exist")
            return 0
        roots.append(dist_dir)
    # Also scan top-level READMEs
    explicit_files = [REPO_ROOT / "README.md", REPO_ROOT / "README.en.md"]
    scanned = 0
    seen: set[Path] = set()
    self_path = Path(__file__).resolve()

    def check_file(fp: Path) -> None:
        nonlocal scanned
        if fp in seen or not fp.is_file() or fp.resolve() == self_path:
            return
        if fp.suffix.lower() not in TEXT_EXTS:
            return
        seen.add(fp)
        scanned += 1
        try:
            content = fp.read_text(encoding="utf-8", errors="replace")
        except Exception as exc:
            errors.append(f"OpSec read error {fp}: {exc}")
            return
        rel = fp.relative_to(REPO_ROOT)
        for lineno, line in enumerate(content.splitlines(), 1):
            for rule, pat in OPSEC_PATTERNS:
                for m in pat.finditer(line):
                    snippet = m.group(0)
                    if is_allowlisted(rule, snippet, allowlist):
                        continue
                    # Do not echo full secret values in logs
                    masked = snippet[:6] + "..." if rule.startswith(("secret_", "feishu_")) else snippet
                    errors.append(f"OpSec [{rule}] {rel}:{lineno} -> {masked}")

    for root in roots:
        if not root.exists():
            continue
        is_dist_root = root.name == "dist"
        for fp in root.rglob("*"):
            if not is_dist_root and any(part in ("dist", "cache", "node_modules", ".git") for part in fp.parts):
                continue
            check_file(fp)
    for fp in explicit_files:
        check_file(fp)
    return scanned


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate via54Skills layout, triggers, and OpSec hygiene")
    parser.add_argument("--scan-dist", action="store_true", help="Also scan docs/.vitepress/dist output")
    args = parser.parse_args()

    errors: list[str] = []
    allowlist = load_allowlist(errors)
    found = validate_layout_and_skills(errors)
    validate_registry(found, errors)
    scanned = scan_opsec(errors, allowlist, scan_dist=args.scan_dist)

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} issue(s), {len(found)} skills, {scanned} files scanned):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        f"VALIDATION PASSED: {len(found)} canonical skills, registry contract OK, "
        f"OpSec clean ({scanned} files scanned, scan_dist={args.scan_dist})."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
