#!/usr/bin/env python3
"""Regenerate every SVG in assets/diagrams/ from scripts/diagrams.py.

Usage: python3 scripts/generate_diagrams.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from diagrams import DIAGRAM_DIR, build_all, verify_algorithms  # noqa: E402


def main() -> int:
    verify_algorithms()
    written = build_all()
    print(f"Verified algorithms and wrote {len(written)} diagrams to {DIAGRAM_DIR.relative_to(Path.cwd()) if DIAGRAM_DIR.is_relative_to(Path.cwd()) else DIAGRAM_DIR}")
    for path in written:
        print(f"  {path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
