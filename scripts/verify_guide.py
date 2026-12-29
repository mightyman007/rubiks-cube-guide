#!/usr/bin/env python3
"""Verify the guide: algorithms, diagrams, local links, docs coverage, videos.

Usage:
    python3 scripts/verify_guide.py            # offline checks
    python3 scripts/verify_guide.py --online   # also check YouTube links
"""
from __future__ import annotations

import json
import re
import sys
import tempfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

import diagrams  # noqa: E402
from diagrams import ALGS, DIAGRAM_DIR, verify_algorithms  # noqa: E402

DOCS = sorted((ROOT / "docs").glob("*.md"))
MARKDOWN = [ROOT / "README.md", ROOT / "CONTRIBUTING.md", *DOCS]
IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)")
YOUTUBE_RE = re.compile(r"(?:youtube\.com/watch\?v=|youtu\.be/|img\.youtube\.com/vi/)([A-Za-z0-9_-]{11})")


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def check_algorithms() -> None:
    verify_algorithms()
    print(f"ok: {len(ALGS)} algorithms verified by the simulator")


def check_alg_strings_in_docs() -> None:
    corpus = "\n".join(p.read_text(encoding="utf-8") for p in MARKDOWN)
    missing = [key for key, alg in ALGS.items() if alg not in corpus]
    if missing:
        fail(f"algorithms not found verbatim in markdown: {missing}")
    print(f"ok: all {len(ALGS)} algorithm strings appear verbatim in the docs")


def check_local_links() -> None:
    problems: list[str] = []
    for md in MARKDOWN:
        text = md.read_text(encoding="utf-8")
        for target in [*IMAGE_RE.findall(text), *LINK_RE.findall(text)]:
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = target.split("#", 1)[0]
            if not path_part:
                continue
            resolved = (md.parent / path_part).resolve()
            if not resolved.exists():
                problems.append(f"{md.relative_to(ROOT)}: missing {target}")
    if problems:
        fail("broken local links:\n  " + "\n  ".join(problems))
    print("ok: all local image and file links resolve")


def check_diagram_regeneration() -> None:
    committed = {p.name: p.read_text(encoding="utf-8") for p in sorted(DIAGRAM_DIR.glob("*.svg"))}
    if not committed:
        fail("no committed SVGs in assets/diagrams/")
    with tempfile.TemporaryDirectory() as tmp:
        old = diagrams.DIAGRAM_DIR
        diagrams.DIAGRAM_DIR = Path(tmp)
        try:
            built_paths = diagrams.build_all()
        finally:
            diagrams.DIAGRAM_DIR = old
        built = {p.name: p.read_text(encoding="utf-8") for p in sorted(built_paths)}
    missing = sorted(set(committed) - set(built))
    extra = sorted(set(built) - set(committed))
    stale = sorted(name for name in set(committed) & set(built) if committed[name] != built[name])
    if missing or extra or stale:
        details = []
        if missing:
            details.append(f"stale SVGs not produced by the script: {missing}")
        if extra:
            details.append(f"new SVGs not committed yet: {extra}")
        if stale:
            details.append(f"SVGs out of date (run generate_diagrams.py): {stale}")
        fail("; ".join(details))
    print(f"ok: {len(built)} diagrams regenerate identically")


def check_orphan_diagrams() -> None:
    text = "\n".join(md.read_text(encoding="utf-8") for md in MARKDOWN)
    referenced = set(re.findall(r"assets/diagrams/([A-Za-z0-9_.-]+\.svg)", text))
    existing = {p.name for p in DIAGRAM_DIR.glob("*.svg")}
    unreferenced = sorted(existing - referenced)
    if unreferenced:
        fail(f"diagrams not referenced in any markdown file: {unreferenced}")
    print(f"ok: all {len(existing)} diagrams are referenced in the docs")


def check_video_ids_match() -> None:
    problems: list[str] = []
    for md in MARKDOWN:
        for line in md.read_text(encoding="utf-8").splitlines():
            ids = set(YOUTUBE_RE.findall(line))
            if len(ids) > 1:
                problems.append(f"{md.relative_to(ROOT)}: line mixes video ids {sorted(ids)}")
    if problems:
        fail("thumbnail/link video id mismatch:\n  " + "\n  ".join(problems))
    print("ok: video thumbnails and links use matching video ids")


def collect_video_ids() -> list[str]:
    ids: set[str] = set()
    for md in MARKDOWN:
        for video_id in YOUTUBE_RE.findall(md.read_text(encoding="utf-8")):
            ids.add(video_id)
    return sorted(ids)


def check_videos_online() -> None:
    ids = collect_video_ids()
    for video_id in ids:
        url = f"https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v={video_id}&format=json"
        req = urllib.request.Request(url, headers={"User-Agent": "rubiks-cube-guide-verifier/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                data = json.load(resp)
        except Exception as exc:  # noqa: BLE001 - report any network/parse error
            fail(f"YouTube video {video_id} is not reachable: {exc}")
        print(f"ok: {video_id} — {data.get('author_name')}: {data.get('title')}")
    print(f"ok: {len(ids)} video links are live")


def main(argv: list[str]) -> int:
    online = "--online" in argv
    check_algorithms()
    check_alg_strings_in_docs()
    check_local_links()
    check_diagram_regeneration()
    check_orphan_diagrams()
    check_video_ids_match()
    if online:
        check_videos_online()
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
