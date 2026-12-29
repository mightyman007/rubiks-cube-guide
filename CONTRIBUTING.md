# Contributing

Thanks for helping improve the guide! Issues and pull requests are welcome — whether it's a typo, a clearer explanation, a better diagram, or a broken video link.

## Ways to help

- **Typos, unclear wording, or a step that tripped you up** — open an issue or a small PR.
- **Diagram improvements** — edit the scenario in [`scripts/diagrams.py`](scripts/diagrams.py) and regenerate; never hand-edit the SVGs in `assets/diagrams/` (they are overwritten).
- **Algorithm improvements** — every algorithm must be verified by the simulator before it goes in. Add it to `ALGS` in `scripts/diagrams.py`, add an assertion in `verify_algorithms()`, and make sure the algorithm string appears verbatim in the docs.
- **Video suggestions** — prefer well-known, stable tutorial videos; keep the creator credit in `README.md` and the per-chapter video cards, and check the link works.

## Local checks

Everything uses only the Python standard library (Python 3.10+).

```bash
# Regenerate every SVG in assets/diagrams/ (runs the algorithm checks first)
python3 scripts/generate_diagrams.py

# Full offline check: algorithms, regenerated SVGs match committed files,
# local image/file links exist, no orphan diagrams, algorithm strings in docs
python3 scripts/verify_guide.py

# Also check that every YouTube video + thumbnail link is live (needs internet)
python3 scripts/verify_guide.py --online
```

Please run the checks before opening a PR. CI runs them automatically via
[`.github/workflows/verify.yml`](.github/workflows/verify.yml).

## Editing diagrams

1. Open [`scripts/diagrams.py`](scripts/diagrams.py).
2. Find the `emit("...")` call for the diagram you want to change.
3. Adjust the cube state (a `Cube(n)` plus moves), the panel labels, or the style (`keep_cubies`, `highlight_cubies`).
4. Run `python3 scripts/generate_diagrams.py`.
5. Preview the changed `.svg` in a browser or GitHub, then commit both the script change and the regenerated SVG.

## Adding a new algorithm

1. Add the move string to `ALGS` in `scripts/diagrams.py`.
2. Add a check in `verify_algorithms()` that proves what the algorithm does — e.g. that it solves a known setup state, preserves orientation, or touches only the expected pieces.
3. Use the same exact string in the chapter `docs/` page (the verifier fails if it is missing or mistyped).
4. Regenerate diagrams and run the checks.

## Style

- Chapters in `docs/` are numbered `NN-topic.md` and follow the same shape: **goal → pictured state → video card (credited) → algorithm table → "if it didn't work"**.
- Keep language beginner-friendly: explain notation on first use, avoid unexplained cubing slang, and prefer "what you see → what to do" tables.
- British spellings are fine (`centre`, `colour`) — stay consistent within a file.
- **Do not rehost videos** or claim ownership of them; link to the creator's platform and credit them.

## Licence

By contributing you agree that your text and diagram contributions are licensed under [CC BY-SA 4.0](LICENSE) and your script contributions under the [MIT licence](scripts/LICENSE).
