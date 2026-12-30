#!/usr/bin/env python3
"""Sync canonical shared files into every standalone visual skill directory.

Single source of truth lives in `shared/`. Running `--write` vendors copies into:
- `skills/DESIGN.md`, `skills/MOTION.md`, `skills/STORYBOARD.md` (repo-level links)
- `skills/<visual-skill>/references/{DESIGN.md, MOTION.md, STORYBOARD.md}`
- `skills/<visual-skill>/scripts/serve.py`

Running `--check` exits non-zero if any vendored copy has drifted from `shared/`.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
SHARED_DIR = REPO_ROOT / "shared"
SKILLS_DIR = REPO_ROOT / "skills"

VISUAL_SKILLS = (
    "vision-simulator-with-visuals",
    "grill-with-visuals",
    "alignment-overview-with-visuals",
)


def sync_targets() -> list[tuple[Path, Path]]:
    pairs: list[tuple[Path, Path]] = [
        (SHARED_DIR / "DESIGN.md", SKILLS_DIR / "DESIGN.md"),
        (SHARED_DIR / "MOTION.md", SKILLS_DIR / "MOTION.md"),
        (SHARED_DIR / "STORYBOARD.md", SKILLS_DIR / "STORYBOARD.md"),
    ]
    for skill in VISUAL_SKILLS:
        sdir = SKILLS_DIR / skill
        pairs.append((SHARED_DIR / "DESIGN.md", sdir / "references" / "DESIGN.md"))
        pairs.append((SHARED_DIR / "MOTION.md", sdir / "references" / "MOTION.md"))
        pairs.append((SHARED_DIR / "STORYBOARD.md", sdir / "references" / "STORYBOARD.md"))
        pairs.append((SHARED_DIR / "serve.py", sdir / "scripts" / "serve.py"))
    return pairs


def run_sync(write: bool) -> int:
    drifted: list[str] = []
    for src, dst in sync_targets():
        if not src.is_file():
            print(f"Missing shared source: {src.relative_to(REPO_ROOT)}", file=sys.stderr)
            return 2
        src_bytes = src.read_bytes()
        dst_bytes = dst.read_bytes() if dst.is_file() else None
        if dst_bytes != src_bytes:
            rel = str(dst.relative_to(REPO_ROOT))
            if write:
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_bytes(src_bytes)
                if src.suffix == ".py":
                    dst.chmod(0o755)
                print(f"Synced {rel}")
            else:
                drifted.append(rel)

    if not write and drifted:
        print("Shared skill files out of sync (run `python3 scripts/sync_skills.py --write`):", file=sys.stderr)
        for item in drifted:
            print(f"- {item}", file=sys.stderr)
        return 1

    if not write:
        print("All shared skill files are in sync.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync shared DESIGN.md, MOTION.md, STORYBOARD.md, and serve.py into skills/")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="Copy shared/ files into skills/")
    mode.add_argument("--check", action="store_true", help="Verify all copies match shared/ without writing")
    args = parser.parse_args()
    return run_sync(write=args.write)


if __name__ == "__main__":
    sys.exit(main())
