# Agent guide — rubiks-cube-guide

This repo is a picture-first study guide built with the **explaining-with-diagrams** skill.
Before writing or editing any page, load that skill and follow its style checklist.

## Non-negotiables

- **Edit `site_src/*.html` for page content, then run `python3 scripts/build_site.py`.**
  Never hand-edit the built pages (`index.html`, `docs/*.html`).
- **Edit `scripts/diagrams.py` for diagrams, then run `python3 scripts/generate_diagrams.py` and rebuild.**
  Never hand-edit `assets/diagrams/*.svg`; they are generated (dark palette in `scripts/svg.py`).
- **One metaphor spine per page.** Current spines:
  1. Basics — a town with six districts
  2. 3×3 — a tiny house (ground floor, second storey, yellow roof)
  3. 5×5 — tiled walls and three-car trains
  4. Parity — three-seat benches
  5. Edge parity — the same benches, one swapped pair
  6. PLL parity — the same benches, fixed anchors
  7. Cheat sheet — the fridge sheet
- **Write for a smart 10-year-old.** Sentences ≤ 15 words; FK grade ≤ 6 (the verifier fails above 8).
  Technical terms go in the Word Decoder table, after the picture explains them.
- **Every explanatory card needs a diagram**, a caption that says what to notice, and a short lead paragraph.
- **Every page ends with Word Decoder 🔎 and The Whole Thing in One Breath.**
- **Watch cards:** lazy `<details>` + `youtube-nocookie.com` embed + plain YouTube link + **Watch for:** hint.
  Never add a video ID without checking oEmbed (`python3 scripts/verify_guide.py --online`).
- **Try It cards:** reversible exercise only, with a checkable **Done when** line.
- **Accuracy over cuteness:** every algorithm in `ALGS` must be machine-verified in `verify_algorithms()` and appear
  verbatim in a page. A 5×5 has edge parity only — no PLL parity. Never claim otherwise.

## Commands

```bash
python3 scripts/generate_diagrams.py   # verify algorithms + write assets/diagrams/*.svg
python3 scripts/build_site.py          # write index.html + docs/*.html from site_src/
python3 scripts/verify_guide.py        # offline checks (run before committing)
python3 scripts/verify_guide.py --online   # also checks YouTube links
```

After visual changes, screenshot with Chromium at `1280px` and `375px` widths and check both.
