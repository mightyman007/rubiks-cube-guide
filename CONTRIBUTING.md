# Contributing

Thanks for helping improve the guide! Issues and pull requests are welcome — whether it's a typo, a clearer metaphor,
a better diagram, or a broken video link.

## House style (please keep it)

These pages follow the **explaining-with-diagrams** style used by
[homelab-from-scratch](https://mightyman007.github.io/homelab-from-scratch/):

- **One metaphor spine per page** — never mix worlds inside a page
  (six-district town, tiny house, three-car trains, three-seat benches).
- **Write like a 4th grader** — sentences ≤ 15 words, everyday words first, technical terms saved for the Word Decoder.
- **Every card has a picture**, a one-sentence caption, and a short lead paragraph. No walls of text.
- **Dark by default** — use the CSS classes in `site_src/` (`.card`, `.glossary`, `.alg`, `.alg-table`, `.callout`,
  `.steps`, `.lab-box`, `.todo`, `.takeaway`, `.watch-item`). Never paste a light-theme SVG.
- **Closing boxes** — every page ends with **Word Decoder 🔎** and **The Whole Thing in One Breath**.
- **Watch cards** — lazy `<details>` + `youtube-nocookie.com` iframe + plain YouTube link + a **"Watch for:"** hint.
  Verify every video ID before shipping.
- **Try It cards** — one tiny, reversible exercise with a checkable **Done when** item.
- Keep abbreviations like "PLL" out of the lead paragraphs. Explain with the picture, then name the term in the decoder.

## Ways to help

- **Typos, unclear wording, or a step that tripped you up** — open an issue or a small PR.
- **Diagram improvements** — edit the scenario in [`scripts/diagrams.py`](scripts/diagrams.py) and regenerate.
  Never hand-edit SVGs in `assets/diagrams/` (they are overwritten).
- **Algorithm improvements** — every algorithm must be verified by the simulator. Add it to `ALGS` in
  `scripts/diagrams.py`, add an assertion in `verify_algorithms()`, and make sure the exact string appears in a page.
- **Video suggestions** — prefer well-known, stable tutorials; keep the creator credit in `README.md`; check the link is live.

## Editing a page

Page **content** lives in `site_src/*.html` (fragments of cards). The files in the repo root `index.html` and
`docs/*.html` are **built** — do not edit them by hand.

```bash
# edit site_src/05-oll-parity.html, then rebuild the pages
python3 scripts/build_site.py

# edit scripts/diagrams.py, then rebuild the diagrams and the pages that inline them
python3 scripts/generate_diagrams.py
python3 scripts/build_site.py

# check everything (offline)
python3 scripts/verify_guide.py

# also check video links are live (needs internet)
python3 scripts/verify_guide.py --online
```

Use `{{diagram:NAME}}` inside a `<figure class="diagram">` to inline a generated SVG, for example:

```html
<figure class="diagram">
  {{diagram:05-oll-parity-steps}}
  <figcaption>One sentence telling the reader what to notice.</figcaption>
</figure>
```

Preview locally with `python3 -m http.server` in the repo root, or open `index.html` directly. Test both a wide window
and 375px phone width.

## Editing diagrams

1. Open [`scripts/diagrams.py`](scripts/diagrams.py).
2. Find the `emit("...")` call for the diagram you want.
3. Adjust the cube state (`Cube(n)` + moves), labels, or style (`keep_cubies`, `highlight_cubies`).
4. Run `python3 scripts/generate_diagrams.py`, then `python3 scripts/build_site.py`.
5. Commit both the script change and the regenerated SVG.

The palette lives in `scripts/svg.py` and is tuned for dark surfaces (`#0f172a` diagram background).
Every SVG must keep `role="img"` and an `aria-label` (added automatically from the title/footer).

## Adding a new algorithm

1. Add the move string to `ALGS` in `scripts/diagrams.py`.
2. Add a check in `verify_algorithms()` that proves what it does — solves a known setup state, preserves orientation,
   or touches only the expected pieces.
3. Use the same exact string in a `site_src/` page (the verifier fails if it is missing or mistyped).
4. Regenerate diagrams and pages, then run the checks.

## Accuracy rules

- A 3×3 can never have a single flipped edge or a single pair of swapped pieces.
- A 5×5 has **edge parity only**, never PLL parity.
- 4×4 PLL parity is `Rw2 U2 Rw2 Uw2 Rw2 Uw2` (opposite-pair case).
- Never publish a video ID you have not checked with oEmbed.
- If a metaphor is loose, say so in the Word Decoder. A cute analogy that teaches something false is a bug.

## Licence

By contributing you agree that your text and diagram contributions are licensed under
[CC BY-SA 4.0](LICENSE) and your script contributions under the [MIT licence](scripts/LICENSE).
