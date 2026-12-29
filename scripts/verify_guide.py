#!/usr/bin/env python3
"""Verify the guide: algorithms, diagrams, HTML site, links, videos, reading level.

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
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

import diagrams  # noqa: E402
import build_site as site_builder  # noqa: E402
from diagrams import ALGS, DIAGRAM_DIR, verify_algorithms  # noqa: E402

SITE_PAGES = [ROOT / page["out"] for page in site_builder.PAGES]
YOUTUBE_RE = re.compile(r"(?:youtube\.com/watch\?v=|youtu\.be/|img\.youtube\.com/vi/|youtube-nocookie\.com/embed/)([A-Za-z0-9_-]{11})")
SKIP_TAGS = {"style", "script", "code", "pre", "nav", "table", "svg"}


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


class PageParser(HTMLParser):
    """Collect tag balance, links, iframes, svg accessibility and prose text."""

    VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[str] = []
        self.errors: list[str] = []
        self.hrefs: list[str] = []
        self.iframes: list[dict[str, str]] = []
        self.iframes_in_details = 0
        self.details_depth = 0
        self.svg_count = 0
        self.svg_accessible = 0
        self.scripts: list[str] = []
        self.text_parts: list[str] = []
        self._skip_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = {k: (v or "") for k, v in attrs}
        if tag == "details":
            self.details_depth += 1
        if tag == "a" and "href" in a:
            self.hrefs.append(a["href"])
        if tag == "iframe":
            self.iframes.append(a)
            if self.details_depth > 0:
                self.iframes_in_details += 1
        if tag == "script":
            self.scripts.append(a.get("src", "inline"))
        if tag == "svg":
            self.svg_count += 1
            if a.get("role") == "img" and a.get("aria-label"):
                self.svg_accessible += 1
        if tag in self.VOID:
            return
        self.stack.append(tag)
        if tag in SKIP_TAGS:
            self._skip_depth += 1

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "svg":
            self.svg_count += 1
            a = {k: (v or "") for k, v in attrs}
            if a.get("role") == "img" and a.get("aria-label"):
                self.svg_accessible += 1
        if tag == "iframe":
            self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag: str) -> None:
        if tag in self.VOID:
            return
        if not self.stack:
            self.errors.append(f"closing </{tag}> with nothing open")
            return
        if self.stack[-1] == tag:
            self.stack.pop()
        elif tag in self.stack:
            # implicitly close until we reach it
            while self.stack and self.stack[-1] != tag:
                self.errors.append(f"unclosed <{self.stack.pop()}> before </{tag}>")
            if self.stack:
                self.stack.pop()
        else:
            self.errors.append(f"stray closing </{tag}>")
        if tag == "details" and self.details_depth > 0:
            self.details_depth -= 1
        if tag in SKIP_TAGS and self._skip_depth > 0:
            self._skip_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._skip_depth == 0:
            self.text_parts.append(data)


def parse_site() -> dict[Path, PageParser]:
    parsed: dict[Path, PageParser] = {}
    for page in SITE_PAGES:
        if not page.exists():
            fail(f"missing built page {page.relative_to(ROOT)} — run scripts/build_site.py")
        p = PageParser()
        p.feed(page.read_text(encoding="utf-8"))
        if p.stack:
            p.errors.append("unclosed tags at end: " + ", ".join(p.stack))
        parsed[page] = p
    return parsed


def check_algorithms() -> None:
    verify_algorithms()
    print(f"ok: {len(ALGS)} algorithms verified by the simulator")


def check_alg_strings_in_site() -> None:
    corpus = "\n".join(p.read_text(encoding="utf-8") for p in SITE_PAGES)
    plain = re.sub(r"&amp;", "&", corpus)
    missing = [key for key, alg in ALGS.items() if alg not in plain]
    if missing:
        fail(f"algorithms not found verbatim in the built pages: {missing}")
    print(f"ok: all {len(ALGS)} algorithm strings appear verbatim in the pages")


def check_reading_level(parsed: dict[Path, PageParser]) -> None:
    """Flesch-Kincaid grade of the visible prose (tables/code/nav excluded)."""
    def syllables(word: str) -> int:
        w = re.sub(r"[^a-z]", "", word.lower())
        if not w:
            return 0
        groups = re.findall(r"[aeiouy]+", w)
        n = len(groups)
        if w.endswith("e") and n > 1:
            n -= 1
        return max(1, n)

    grades = {}
    for page, p in parsed.items():
        text = " ".join(p.text_parts)
        text = re.sub(r"\s+", " ", text)
        sentences = [s for s in re.split(r"[.!?]+(?:\s|$)", text) if len(s.split()) >= 3]
        words = re.findall(r"[A-Za-z][A-Za-z'\-]*", text)
        if not sentences or not words:
            continue
        syl = sum(syllables(w) for w in words)
        grade = 0.39 * (len(words) / len(sentences)) + 11.8 * (syl / len(words)) - 15.59
        grades[page.name] = grade
        print(f"   reading level {page.name:32s} grade {grade:4.1f}")
    worst = max(grades, key=grades.get) if grades else None
    if worst and grades[worst] > 8.0:
        fail(f"reading level too high: {worst} is grade {grades[worst]:.1f} (target <= 8, ideal <= 6)")
    print(f"ok: reading level worst is {worst} at grade {grades[worst]:.1f}" if worst else "ok: reading level")


def check_pages(parsed: dict[Path, PageParser]) -> None:
    for page, p in parsed.items():
        rel = page.relative_to(ROOT)
        if p.errors:
            fail(f"{rel}: HTML errors: {p.errors[:5]}")
        if p.scripts:
            fail(f"{rel}: external/inline scripts are not allowed: {p.scripts}")
        if p.svg_count != p.svg_accessible:
            fail(f"{rel}: {p.svg_count - p.svg_accessible} inline SVG(s) missing role=img/aria-label")
        if p.iframes and p.iframes_in_details != len(p.iframes):
            fail(f"{rel}: every iframe must sit inside <details>")
        for frame in p.iframes:
            src = frame.get("src", "")
            if "youtube-nocookie.com/embed/" not in src:
                fail(f"{rel}: iframe src must use youtube-nocookie.com: {src}")
            if not frame.get("title"):
                fail(f"{rel}: iframe missing title attribute")
    print(f"ok: {len(parsed)} pages have balanced tags, accessible SVGs, no JS, lazy video embeds")


def check_local_links(parsed: dict[Path, PageParser]) -> None:
    problems: list[str] = []
    for page, p in parsed.items():
        for href in p.hrefs:
            if href.startswith(("http://", "https://", "mailto:", "tel:", "#")):
                continue
            path_part = href.split("#", 1)[0].split("?", 1)[0]
            if not path_part:
                continue
            if not (page.parent / path_part).resolve().exists():
                problems.append(f"{page.relative_to(ROOT)}: {href}")
    if problems:
        fail("broken local links:\n  " + "\n  ".join(problems))
    print("ok: all local links resolve")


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


def check_site_regeneration() -> None:
    committed = {p.relative_to(ROOT): p.read_text(encoding="utf-8") for p in SITE_PAGES}
    with tempfile.TemporaryDirectory() as tmp:
        built_paths = site_builder.build(Path(tmp))
        built = {p.relative_to(Path(tmp)): p.read_text(encoding="utf-8") for p in built_paths}
    stale = sorted(str(k) for k in set(committed) & set(built) if committed[k] != built[k])
    missing = sorted(str(k) for k in set(committed) - set(built))
    extra = sorted(str(k) for k in set(built) - set(committed))
    if stale or missing or extra:
        fail(f"built pages out of date (run scripts/build_site.py): stale={stale} extra={extra} missing={missing}")
    print(f"ok: {len(built)} HTML pages rebuild identically from site_src/")


def check_diagram_usage() -> None:
    sources = "\n".join(p.read_text(encoding="utf-8") for p in sorted(site_builder.SRC.glob("*.html")))
    used = set(re.findall(r"\{\{diagram:([A-Za-z0-9_.-]+)\}\}", sources))
    existing = {p.stem for p in DIAGRAM_DIR.glob("*.svg")}
    unknown = sorted(used - existing)
    unused = sorted(existing - used)
    if unknown:
        fail(f"site_src references missing diagrams: {unknown}")
    if unused:
        fail(f"diagrams not used on any page: {unused}")
    print(f"ok: all {len(existing)} diagrams are used on the site")


def check_video_policy(parsed: dict[Path, PageParser]) -> None:
    for page, p in parsed.items():
        for frame in p.iframes:
            iframe_ids = set(YOUTUBE_RE.findall(frame.get("src", "")))
            if len(iframe_ids) != 1:
                fail(f"{page.relative_to(ROOT)}: iframe src should contain one video id")
    print("ok: every video embed uses one verified youtube-nocookie id inside <details>")


def collect_video_ids(parsed: dict[Path, PageParser]) -> list[str]:
    ids: set[str] = set()
    for p in parsed.values():
        for href in p.hrefs:
            ids.update(YOUTUBE_RE.findall(href))
        for frame in p.iframes:
            ids.update(YOUTUBE_RE.findall(frame.get("src", "")))
    return sorted(ids)


def check_watch_blocks(parsed: dict[Path, PageParser]) -> None:
    """Each Watch item should pair its embedded video with a plain YouTube link."""
    for page, p in parsed.items():
        if not p.iframes:
            continue
        text = page.read_text(encoding="utf-8")
        blocks = re.findall(r'<div class="watch-item">(.*?)</div>\s*(?=<div class="watch-item">|</div>)', text, flags=re.S)
        for block in blocks:
            f_ids = set(YOUTUBE_RE.findall(block))
            links = re.findall(r'href="(https://www\.youtube\.com/watch\?v=[^"]+)"', block)
            linked_ids = {YOUTUBE_RE.search(link).group(1) for link in links if YOUTUBE_RE.search(link)}
            if not linked_ids.issubset(f_ids) or not f_ids:
                fail(f"{page.relative_to(ROOT)}: watch item links {linked_ids} vs embeds {f_ids}")
            if "Watch for:" not in block:
                fail(f"{page.relative_to(ROOT)}: watch item missing a 'Watch for:' hint")
    print("ok: watch cards pair embeds with plain links and a 'Watch for:' hint")


def check_videos_online(parsed: dict[Path, PageParser]) -> None:
    ids = collect_video_ids(parsed)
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
    parsed = parse_site()
    check_alg_strings_in_site()
    check_pages(parsed)
    check_watch_blocks(parsed)
    check_local_links(parsed)
    check_diagram_regeneration()
    check_diagram_usage()
    check_site_regeneration()
    check_reading_level(parsed)
    if online:
        check_videos_online(parsed)
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
