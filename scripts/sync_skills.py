#!/usr/bin/env python3
"""Lightweight open-source installer for via54Skills.

Note: On sovereign multi-node via54Lab workstations managed by via54Nexus,
prefer via54Nexus's built-in Skills Manager (with SHA256 drift checks and
automatic backups). This script is provided for standalone open-source users
who want to copy or symlink skills from skills/<slug>/ into a client directory.
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"

TARGETS = {
    "claude": Path.home() / ".claude" / "skills",
    "codex": Path.home() / ".codex" / "skills",
    "gemini": Path.home() / ".gemini" / "config" / "skills",
    "openclaw": Path.home() / ".agents" / "skills",
    "opencode": Path.home() / ".config" / "opencode" / "skills",
    "hermes": Path.home() / ".hermes" / "skills",
}


def list_skills() -> list[Path]:
    return sorted(
        p for p in SKILLS_DIR.iterdir() if p.is_dir() and (p / "SKILL.md").is_file()
    )


def install_skill(src: Path, dest_root: Path, mode: str, dry_run: bool) -> None:
    dest = dest_root / src.name
    if dry_run:
        print(f"[DRY-RUN] {mode} {src} -> {dest}")
        return
    dest_root.mkdir(parents=True, exist_ok=True)
    if dest.exists() or dest.is_symlink():
        if dest.is_symlink() or dest.is_file():
            dest.unlink()
        else:
            shutil.rmtree(dest)
    if mode == "symlink":
        os.symlink(src, dest, target_is_directory=True)
    else:
        shutil.copytree(src, dest)
    print(f"[OK] {mode} {src.name} -> {dest}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Install canonical via54Skills into a target agent directory")
    parser.add_argument("--target", choices=sorted(TARGETS), required=True, help="Target agent client")
    parser.add_argument("--mode", choices=("copy", "symlink"), default="copy", help="Install mode")
    parser.add_argument("--skills", nargs="*", help="Optional subset of skill slugs")
    parser.add_argument("--dry-run", action="store_true", help="Print actions without modifying disk")
    args = parser.parse_args()

    available = {p.name: p for p in list_skills()}
    selected = args.skills if args.skills else sorted(available)
    missing = [s for s in selected if s not in available]
    if missing:
        print(f"Unknown skill slug(s): {missing}", file=sys.stderr)
        return 2

    dest_root = TARGETS[args.target]
    for slug in selected:
        install_skill(available[slug], dest_root, args.mode, args.dry_run)
    print(f"Done: {len(selected)} skill(s) processed for {args.target} ({dest_root}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
