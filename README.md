# Rubik's Cube, Explained with Pictures 🧩

**A picture-first guide to solving the 3×3 and 5×5 Rubik's Cube — explained as if you've never touched a cube before.**

**Live site:** https://mightyman007.github.io/rubiks-cube-guide/

Every idea starts with one plain-English picture. No jargon wall. No 50-algorithm dump. Just one metaphor world per page,
one short verified video, one tiny safe exercise, and then the real cubing words in a decoder.

- **3×3:** layer-by-layer beginner method in 7 steps, with a handful of short recipes.
- **5×5:** reduction method — build six tiled walls, couple twelve three-car trains, then solve it like a 3×3.
- **Parity, finally simple:** what 5×5 edge parity really is (two outer riders swapped seats on one bench), how to spot it,
  and a verified recipe shown checkpoint by checkpoint.
- **The honest PLL parity page:** a 5×5 does **not** have PLL parity. Learn why, see real 4×4 PLL parity, and fix the
  normal 3×3 cases it gets confused with.

Every diagram comes from a real cube simulator. Every algorithm is machine-checked to do what the page says. Every video ID
is checked against YouTube's oEmbed endpoint before shipping.

---

## Start here

| # | Page | What you get |
|---|------|--------------|
| — | [Hub](https://mightyman007.github.io/rubiks-cube-guide/) | The big idea, word decoder, video credits |
| 1 | [Cube basics](docs/01-cube-basics.html) | A town with six districts: pieces, colours, clockwise, notation |
| 2 | [Solve the 3×3](docs/02-3x3-beginner.html) | Build a tiny house: ground floor → middle → yellow roof |
| 3 | [Solve the 5×5](docs/03-5x5-reduction.html) | Tiled walls and three-car trains |
| 4 | [Parity explained](docs/04-parity-explained.html) | Three-seat benches: why parity is legal on big cubes |
| 5 | [5×5 edge parity](docs/05-oll-parity.html) | The fix, five checkpoints, memory aid |
| 6 | [PLL parity & lookalikes](docs/06-pll-parity.html) | Why the 5×5 has none; T perm and U perm |
| 7 | [Cheat sheet](docs/07-cheatsheet.html) | Every recipe and troubleshooting fix on one page |

Local preview (after cloning): open `index.html` in a browser, or run `python3 -m http.server` in the repo root.

---

## How the pages are made

The site follows the **explaining-with-diagrams** house style (the same style as
[homelab-from-scratch](https://mightyman007.github.io/homelab-from-scratch/)):

- **One metaphor spine per page** — six-district town, tiny house, three-car trains, three-seat benches.
- **Dark theme by default**, self-contained HTML pages: inline CSS, inline SVG, no JavaScript.
- **Every card has a diagram**, a one-sentence caption, and short sentences (reading grade ≈ 4).
- **Word Decoder 🔎** — plain words first, real terms in the table.
- **Watch It Click Into Place ▶** — lazy `<details>` embeds from `youtube-nocookie.com`, plus a plain link and a "Watch for:" hint.
- **Try It 🛠️** — a tiny reversible exercise with a checkable "Done when" box.
- **The Whole Thing in One Breath** — the page in one closing paragraph.

### Repository layout

```
rubiks-cube-guide/
├── index.html                      ← built hub page (GitHub Pages entry)
├── docs/
│   ├── 01-cube-basics.html         ← built chapter pages (self-contained)
│   └── … 02 … 07
├── site_src/                       ← page content fragments (edit these)
│   ├── index.html
│   └── 01-cube-basics.html … 07-cheatsheet.html
├── assets/diagrams/                ← generated dark-theme SVGs (inlined at build time)
├── scripts/
│   ├── cube_engine.py              ← dependency-free N×N cube simulator
│   ├── svg.py                      ← SVG renderer (dark palette, nets, isometric views)
│   ├── diagrams.py                 ← diagram definitions + algorithm checks
│   ├── generate_diagrams.py        ← regenerate assets/diagrams/*.svg
│   ├── build_site.py               ← build index.html + docs/*.html from site_src/
│   ├── verify_guide.py             ← verify algorithms, pages, links, videos, reading level
│   └── LICENSE                     ← MIT (scripts only)
├── AGENTS.md                       ← instructions for AI agents working in this repo
├── CONTRIBUTING.md
├── LICENSE                         ← CC BY-SA 4.0 (text + diagrams)
└── .github/workflows/verify.yml
```

### Local commands

```bash
# 1. rebuild the dark-theme diagrams (runs algorithm checks first)
python3 scripts/generate_diagrams.py

# 2. rebuild the self-contained HTML pages from site_src/
python3 scripts/build_site.py

# 3. full check: algorithms, HTML balance, SVG accessibility, local links,
#    diagram/site regeneration, video embeds, reading level
python3 scripts/verify_guide.py

# 4. also check every video link is live (needs internet)
python3 scripts/verify_guide.py --online
```

Only the Python standard library is required. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to add a card, diagram,
algorithm, or video.

---

## Video credits

All videos are the work of their creators and are **linked and embedded from YouTube, never rehosted**.
Huge thanks to these cubers — go give them a like and subscribe.

| Creator | Video | Used for |
|---------|-------|----------|
| **J Perm** | [Learn How to Solve a Rubik's Cube in 10 Minutes (Beginner Tutorial)](https://www.youtube.com/watch?v=7Ron6MN45LY) | Hub, basics, every 3×3 step |
| **J Perm** | [Beginner Method Rubik's Cube Example Solve](https://www.youtube.com/watch?v=DepFQpJ5KqU) | 3×3 full example solve |
| **J Perm** | [Learn How to Solve a 5x5 in 8 Minutes (Beginner Tutorial)](https://www.youtube.com/watch?v=d1I-jJlVwB4) | 5×5 reduction and parity |
| **J Perm** | [5x5 Beginner Method — Full Example Solve](https://www.youtube.com/watch?v=XrnMAf5R3oE) | 5×5 full example solve |
| **M Cuberzz** | [4X4 and 5X5 Parity Tutorial (Made Easy in 3 mins)](https://www.youtube.com/watch?v=vBaYJ7a-Bb4) | Parity explained |
| **Cuber Stu** | [4x4 & 5x5 Rubik's Cube OLL Parity Tutorial](https://www.youtube.com/watch?v=IvW1Ee9g2Nc) | Edge parity fix |
| **J Perm** | [Rubik's Cube: Easy 2-Look PLL Tutorial (Beginner CFOP)](https://www.youtube.com/watch?v=f_Yor-ydZjs) | PLL parity lookalikes |

## Licence

- Guide text and diagrams: **[Creative Commons Attribution-ShareAlike 4.0](LICENSE)** (CC BY-SA 4.0).
- Code in [`scripts/`](scripts/): **[MIT](scripts/LICENSE)**.
- Linked videos belong to their creators.
