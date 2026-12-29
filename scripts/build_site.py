"""Build the self-contained dark-theme HTML site from site_src/ fragments.

Each page in site_src/<name>.html contains the cards (the <section> elements).
This script wraps them with the shared CSS from the explaining-with-diagrams
skill template, inlines the generated SVGs ({{diagram:NAME}} tokens), and adds
navigation between pages.

Output: index.html at the repo root and docs/NN-*.html chapter pages.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "site_src"
DIAGRAMS = ROOT / "assets" / "diagrams"

# Pages in reading order. `out` is relative to the repo root.
PAGES = [
    {
        "src": "index",
        "out": "index.html",
        "emoji": "🧩",
        "h1": "Rubik's Cube, Explained with Pictures",
        "sub": "Learn to solve the 3×3 and the 5×5 cube. Start from zero, see every step, "
               "and fix parity without tears.",
        "nav": "Hub",
        "title": "Rubik's Cube, Explained with Pictures",
    },
    {
        "src": "01-cube-basics",
        "out": "docs/01-cube-basics.html",
        "emoji": "🧱",
        "h1": "Cube Basics, Explained with Pictures",
        "sub": "Meet the pieces, the colours, and the secret handshake called notation.",
        "nav": "1 · Basics",
        "title": "Cube Basics — Rubik's Cube, Explained with Pictures",
    },
    {
        "src": "02-3x3-beginner",
        "out": "docs/02-3x3-beginner.html",
        "emoji": "🏠",
        "h1": "Solve the 3×3, Explained with Pictures",
        "sub": "Build a tiny house from the ground up. Then paint the roof yellow.",
        "nav": "2 · 3×3",
        "title": "Solve the 3×3 — Rubik's Cube, Explained with Pictures",
    },
    {
        "src": "03-5x5-reduction",
        "out": "docs/03-5x5-reduction.html",
        "emoji": "🚂",
        "h1": "Solve the 5×5, Explained with Pictures",
        "sub": "Six tiled walls, twelve three-car trains. Build them, couple them, "
               "then solve it like a 3×3.",
        "nav": "3 · 5×5",
        "title": "Solve the 5×5 — Rubik's Cube, Explained with Pictures",
    },
    {
        "src": "04-parity-explained",
        "out": "docs/04-parity-explained.html",
        "emoji": "🪑",
        "h1": "Parity, Explained with Pictures",
        "sub": "Three-seat benches explain why a 5×5 can look broken and a 3×3 never can.",
        "nav": "4 · Parity",
        "title": "Parity Explained — Rubik's Cube, Explained with Pictures",
    },
    {
        "src": "05-oll-parity",
        "out": "docs/05-oll-parity.html",
        "emoji": "🔄",
        "h1": "5×5 Edge Parity, Explained with Pictures",
        "sub": "Two riders swapped seats on one bench. This dance puts them back.",
        "nav": "5 · OLL parity",
        "title": "5×5 Edge Parity — Rubik's Cube, Explained with Pictures",
    },
    {
        "src": "06-pll-parity",
        "out": "docs/06-pll-parity.html",
        "emoji": "🧭",
        "h1": "PLL Parity, and Why the 5×5 Has None",
        "sub": "Four-wheeled cubes can swap whole benches. The 5×5 cannot. "
               "Here is how to tell, and what to do instead.",
        "nav": "6 · PLL parity",
        "title": "PLL Parity — Rubik's Cube, Explained with Pictures",
    },
    {
        "src": "07-cheatsheet",
        "out": "docs/07-cheatsheet.html",
        "emoji": "📋",
        "h1": "Cheat Sheet, Explained with Pictures",
        "sub": "Every algorithm, every fix. Stick this page on the fridge.",
        "nav": "7 · Cheat sheet",
        "title": "Cheat Sheet — Rubik's Cube, Explained with Pictures",
    },
]

CSS = """
  :root {
    --indigo: #818cf8; --indigo-dark: #c7d2fe; --amber: #fbbf24;
    --pink: #f472b6; --green: #4ade80; --purple: #a78bfa;
    --ink: #e2e8f0; --muted: #94a3b8; --card: #111c2e;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; color: var(--ink); line-height: 1.6;
    font-family: 'Nunito', 'Segoe UI', system-ui, sans-serif;
    background:
      radial-gradient(circle at 10% 10%, #fde68a12 0, transparent 35%),
      radial-gradient(circle at 90% 20%, #a5f3fc12 0, transparent 35%),
      #0b1220;
  }
  .page { max-width: 980px; margin: 0 auto; padding: 32px 20px 80px; }
  header.hero { text-align: center; padding: 28px 16px 36px; }
  .hero h1 {
    font-family: 'Fredoka', 'Nunito', sans-serif;
    font-size: clamp(2rem, 5vw, 3.4rem); margin: 0 0 8px; color: var(--indigo-dark);
    letter-spacing: -0.5px;
  }
  .hero h1 .emoji { display: inline-block; animation: wiggle 2.4s ease-in-out infinite; }
  @keyframes wiggle { 0%,100% { transform: rotate(-6deg) scale(1); } 50% { transform: rotate(8deg) scale(1.12); } }
  .hero p.sub { font-size: clamp(1.05rem, 2.2vw, 1.3rem); color: var(--muted); margin: 0 auto; max-width: 640px; }
  section.card {
    background: var(--card); border-radius: 28px; padding: 28px clamp(18px, 4vw, 40px) 34px;
    margin: 28px 0; border: 3px solid #1e293b;
    box-shadow: 0 10px 30px #1e293b14, 0 2px 0 #1e293b0a;
  }
  .section-head { display: flex; align-items: center; gap: 14px; margin-bottom: 6px; }
  .badge {
    flex: 0 0 auto; width: 46px; height: 46px; border-radius: 50%;
    display: grid; place-items: center; font-family: 'Fredoka', sans-serif;
    font-size: 1.4rem; color: #fff; background: #4f46e5; box-shadow: 0 4px 0 #312e81;
  }
  section.card h2 { font-family: 'Fredoka', 'Nunito', sans-serif; font-size: clamp(1.45rem, 3vw, 2rem); margin: 0; color: var(--indigo-dark); }
  section.card h3 { font-family: 'Fredoka', 'Nunito', sans-serif; font-size: 1.18rem; color: var(--indigo-dark); margin: 22px 0 6px; }
  section.card p.lead { font-size: 1.12rem; color: var(--muted); margin: 8px 0 20px; }
  section.card p { margin: 10px 0; }
  section.card ul, section.card ol { margin: 8px 0 8px 1.25em; padding: 0; }
  section.card li { margin: 6px 0; }
  section.card a { color: var(--indigo); font-weight: 800; }
  .diagram { margin: 0; }
  .diagram svg { width: 100%; height: auto; display: block; border-radius: 20px; }
  figcaption { text-align: center; font-size: .98rem; color: var(--muted); margin-top: 12px; font-style: italic; }

  /* step cards */
  .steps { display: flex; flex-wrap: wrap; gap: 12px; align-items: stretch; justify-content: center; }
  .step { flex: 1 1 190px; max-width: 220px; background: #16233a; border-radius: 20px; padding: 18px 14px; text-align: center; border: 3px solid #263449; }
  .step:hover { transform: translateY(-4px) scale(1.02); box-shadow: 0 10px 18px #00000066; transition: .15s ease; }
  .step .icon { font-size: 2.4rem; line-height: 1.1; display: block; margin-bottom: 6px; }
  .step h3 { font-family: 'Fredoka', sans-serif; margin: 0 0 4px; font-size: 1.08rem; color: var(--indigo-dark); }
  .step p { margin: 0; font-size: .95rem; color: var(--muted); }
  .arrow { align-self: center; font-size: 1.6rem; color: #94a3b8; }
  @media (max-width: 640px) { .arrow { display: none; } }

  /* glossary */
  .glossary { width: 100%; border-collapse: separate; border-spacing: 0 8px; font-size: 1rem; }
  .glossary th { text-align: left; font-family: 'Fredoka', sans-serif; color: var(--indigo-dark); padding: 0 12px 4px; }
  .glossary td { background: #16233a; padding: 12px 14px; }
  .glossary tr td:first-child { border-radius: 14px 0 0 14px; font-weight: 800; }
  .glossary tr td:last-child { border-radius: 0 14px 14px 0; color: var(--muted); }
  .glossary td code { white-space: nowrap; }

  /* closing box */
  .takeaway { margin-top: 34px; background: linear-gradient(135deg, #4f46e5, #7c3aed); color: #fff; border-radius: 28px; padding: 28px 30px; text-align: center; box-shadow: 0 12px 30px #4f46e533; }
  .takeaway h2 { font-family: 'Fredoka', sans-serif; margin: 0 0 8px; font-size: 1.7rem; }
  .takeaway p { margin: 0 auto; max-width: 680px; font-size: 1.08rem; opacity: .95; }

  /* top navigation between pages */
  .topnav { display: flex; flex-wrap: wrap; gap: 8px; justify-content: center; margin-bottom: 18px; }
  .topnav a {
    text-decoration: none; font-weight: 800; font-size: .9rem; color: var(--indigo-dark);
    background: #111c2ee6; border: 2px solid #3730a3; border-radius: 999px; padding: 6px 14px;
  }
  .topnav a:hover { background: #1e1b4b; }
  .topnav a[aria-current="page"] { background: #4f46e5; color: #fff; border-color: #4f46e5; }

  /* Watch: click-to-load YouTube (no JS, works offline until opened) */
  .watch-grid { display: grid; gap: 16px; }
  .watch-item { background: #16233a; border: 3px solid #263449; border-radius: 20px; padding: 14px 16px; }
  details.player summary {
    cursor: pointer; list-style: none; display: flex; align-items: center; gap: 10px; flex-wrap: wrap;
    font-family: 'Fredoka', sans-serif; color: var(--indigo-dark); font-size: 1.02rem;
  }
  details.player summary::-webkit-details-marker { display: none; }
  details.player .play { background: #ef4444; color: #fff; border-radius: 999px; padding: 2px 10px; font-size: .85rem; }
  details.player .chan { color: var(--muted); font-family: 'Nunito', sans-serif; font-weight: 700; font-size: .88rem; margin-left: auto; }
  .vwrap { position: relative; padding-top: 56.25%; margin-top: 12px; border-radius: 14px; overflow: hidden; background: #0f172a; }
  .vwrap iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; }
  .yt-link { display: inline-block; margin-top: 8px; font-weight: 800; color: var(--indigo); font-size: .92rem; text-decoration: none; }
  .watch-for { margin: 6px 0 0; font-size: .95rem; color: var(--muted); }

  /* algorithms and code */
  code {
    background: #0f172a; border: 1px solid #263449; border-radius: 6px; padding: 1px 6px;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: .9em; color: var(--amber); white-space: nowrap;
  }
  .alg {
    display: block; background: #0f172a; border: 2px solid #263449; border-radius: 14px;
    padding: 12px 16px; margin: 12px 0; font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 1.02rem; color: var(--amber); overflow-x: auto; line-height: 1.7;
  }
  .alg-table { width: 100%; border-collapse: separate; border-spacing: 0 8px; font-size: .98rem; }
  .alg-table th { text-align: left; font-family: 'Fredoka', sans-serif; color: var(--indigo-dark); padding: 0 12px 4px; }
  .alg-table td { background: #16233a; padding: 10px 12px; vertical-align: top; }
  .alg-table tr td:first-child { border-radius: 14px 0 0 14px; font-weight: 800; }
  .alg-table tr td:last-child { border-radius: 0 14px 14px 0; }
  .alg-table td code { white-space: normal; }

  /* Try It */
  .lab-box {
    background: #0f172a; color: #e2e8f0; border-radius: 18px; padding: 16px 18px;
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: .92rem; overflow-x: auto; line-height: 1.7; margin: 12px 0 0; white-space: pre-wrap;
  }
  .lab-box .c { color: #94a3b8; }
  .todo { list-style: none; padding: 0; margin: 14px 0 0; }
  .todo li { padding: 6px 0 6px 30px; position: relative; }
  .todo li::before { content: "☐"; position: absolute; left: 4px; font-size: 1.15rem; color: var(--indigo); }
  .callout { background: #2a1f0a; border: 3px solid #78350f; border-radius: 18px; padding: 14px 18px; margin: 16px 0 0; }
  .callout.green { background: #0d2818; border-color: #166534; }
  .callout.red { background: #2a1215; border-color: #7f1d1d; }
  .callout.blue { background: #16324a; border-color: #38bdf8; }
  .callout p:first-child { margin-top: 0; }
  .callout p:last-child { margin-bottom: 0; }
  .pillrow { display: flex; flex-wrap: wrap; gap: 10px; justify-content: center; margin-top: 16px; }
  .pillrow a, .pillrow .pill {
    background: #1e1b4b; border: 2px solid #3730a3; color: var(--indigo-dark);
    border-radius: 999px; padding: 8px 16px; font-weight: 800; text-decoration: none; font-size: .93rem;
  }
  .nextprev { display: flex; justify-content: space-between; gap: 12px; flex-wrap: wrap; margin-top: 22px; }
  .nextprev a {
    text-decoration: none; font-weight: 800; color: var(--indigo-dark); background: #16233a;
    border: 2px solid #3730a3; border-radius: 16px; padding: 10px 16px;
  }
  .nextprev a:hover { background: #1e1b4b; }
  .credit { text-align: center; color: var(--muted); font-size: .92rem; margin-top: 26px; }
  .credit a { color: var(--indigo); font-weight: 800; }
  .watch-list { margin: 10px 0 0; padding-left: 1.2em; }
  .watch-list a { color: var(--indigo); font-weight: 800; }
  @media (max-width: 640px) {
    .glossary th, .alg-table th { display: none; }
    .glossary td, .alg-table td { display: block; border-radius: 0 !important; }
    .glossary tr, .alg-table tr { display: block; margin-bottom: 10px; }
    .glossary td:first-child, .alg-table td:first-child { border-radius: 14px 14px 0 0 !important; }
    .glossary td:last-child, .alg-table td:last-child { border-radius: 0 0 14px 14px !important; }
  }
"""

FONTS = (
    '<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700'
    '&family=Nunito:wght@500;700;800&display=swap" rel="stylesheet">'
)


def _rel(from_out: str, to_out: str) -> str:
    """Relative link from one output page to another."""
    from pathlib import Path as _P
    start = _P(from_out).parent
    rel = str(_P(to_out)).replace("\\", "/")
    from_dir = str(start).replace("\\", "/")
    if from_dir == ".":
        return rel
    return "../" * len(from_dir.split("/")) + rel


def _diagram_lookup() -> dict[str, str]:
    diag: dict[str, str] = {}
    for path in sorted(DIAGRAMS.glob("*.svg")):
        diag[path.stem] = path.read_text(encoding="utf-8").strip()
    return diag


def _inline_diagrams(html: str, diagrams: dict[str, str], page_name: str) -> str:
    def repl(match: re.Match[str]) -> str:
        name = match.group(1)
        if name not in diagrams:
            raise SystemExit(f"{page_name}: unknown diagram {name!r}")
        return diagrams[name]
    return re.sub(r"\{\{diagram:([A-Za-z0-9_.-]+)\}\}", repl, html)


def build(out_root: Path | None = None) -> list[Path]:
    out_root = ROOT if out_root is None else out_root
    diagrams = _diagram_lookup()
    written: list[Path] = []
    for i, page in enumerate(PAGES):
        out_rel = page["out"]
        src_path = SRC / f"{page['src']}.html"
        if not src_path.exists():
            raise SystemExit(f"missing source fragment: {src_path}")
        body = _inline_diagrams(src_path.read_text(encoding="utf-8").strip(), diagrams, page["src"])
        if "{{diagram:" in body:
            raise SystemExit(f"{page['src']}: unresolved diagram token")

        nav_links = []
        for other in PAGES:
            href = _rel(out_rel, other["out"])
            current = ' aria-current="page"' if other["src"] == page["src"] else ""
            nav_links.append(f'<a href="{href}"{current}>{other["nav"]}</a>')
        nav = '<nav class="topnav" aria-label="Site">' + "".join(nav_links) + "</nav>"

        prev_link = ""
        next_link = ""
        if i > 0:
            prev_page = PAGES[i - 1]
            prev_link = f'<a href="{_rel(out_rel, prev_page["out"])}">← {prev_page["nav"]}</a>'
        if i < len(PAGES) - 1:
            next_page = PAGES[i + 1]
            next_link = f'<a href="{_rel(out_rel, next_page["out"])}">{next_page["nav"]} →</a>'
        nextprev = f'<div class="nextprev">{prev_link}{next_link}</div>' if (prev_link or next_link) else ""

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{page['title']}</title>
{FONTS}
<style>{CSS}</style>
</head>
<body>
<div class="page">

  {nav}

  <header class="hero">
    <h1><span class="emoji">{page['emoji']}</span> {page['h1']}</h1>
    <p class="sub">{page['sub']}</p>
  </header>

{body}

  {nextprev}

  <p class="credit">Text and diagrams: <a href="{_rel(out_rel, 'LICENSE')}">CC BY-SA 4.0</a> · scripts: <a href="{_rel(out_rel, 'scripts/LICENSE')}">MIT</a> · <a href="{_rel(out_rel, 'CONTRIBUTING.md')}">how these pages are built</a>.</p>

</div>
</body>
</html>
"""
        out_path = out_root / out_rel
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(html, encoding="utf-8")
        written.append(out_path)
    return written


if __name__ == "__main__":
    paths = build()
    print(f"Built {len(paths)} pages:")
    for p in paths:
        print("  " + str(p.relative_to(ROOT)))
