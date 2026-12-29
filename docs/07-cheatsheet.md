# 7. Cheat sheet & troubleshooting

[← Previous: PLL parity & lookalikes](06-pll-parity.md) · [Hub](../README.md)

Everything on one page. All algorithms are verified by the simulator in [`scripts/diagrams.py`](../scripts/diagrams.py).

---

## Notation

![Diagram: clockwise turns for every face](../assets/diagrams/01-face-turns.svg)

| Symbol | Meaning |
|--------|---------|
| `U D L R F B` | turn that face clockwise 90°, looking straight at it |
| `'` (prime) | reverse the turn: `R'` is counter-clockwise |
| `2` | turn 180°: `R2`, `U2` |
| `Rw` | turn the **two** rightmost layers (wide move) |
| `3Rw` | turn the **three** rightmost layers |
| `2R` | turn **only the 2nd layer** from the right (inner slice; outer face stays put) |
| `x y z` | tilt the whole cube like `R`, `U`, `F` |

![Diagram: which layers Rw, 3Rw and 2R turn on a 5x5](../assets/diagrams/03-wide-moves.svg)

---

## 3×3 beginner method

| Step | Goal | Algorithm |
|------|------|-----------|
| 1 | White cross on top | intuitive — match side colour to centre first |
| 2 | First layer corners (white on bottom) | `R U R' U'` repeated until the corner drops in |
| 3 | Middle layer — edge goes right | `U R U' R' U' F' U F` |
| 3 | Middle layer — edge goes left | `U' L' U L U F U' F'` |
| 4 | Yellow cross — dot or horizontal line | `F R U R' U' F'` |
| 4 | Yellow cross — L-shape held top-left | `F U R U' R' F'` |
| 5 | Yellow cross side colours — unmatched edges adjacent (hold them front + left) | `R U R' U R U2 R' U` |
| 5 | Yellow cross side colours — unmatched edges opposite (hold them left + right) | `R U R' U' R' F R2 U' R' U' R U R' F'` |
| 6 | Corner positions — hold the correct corner front-right | `U R' F R' B2 R F' R' B2 R2 U'` |
| 7 | Twist the corners — yellow on bottom, repeat until each corner is solved | `R' D' R D` |

**Step 4 cases:**

![Diagram: yellow cross cases — dot, L-shape, line, cross](../assets/diagrams/02-yellow-cross.svg)

**Step 5 cases:** ✓ `R U R' U R U2 R' U` swaps the front and left edges · ✓ T perm `R U R' U' R' F R2 U' R' U' R U R' F'` swaps the left and right edges.

---

## 5×5 reduction

| Phase | Goal | How / algorithm |
|-------|------|-----------------|
| 1 | Centres | build 3-piece bars, then wide-move them into place; restore disturbed centres |
| 2 | Edge pairing | join wings + midge into a tredge; flip a bad edge with `R U R' F R' F' R`; swap solved edges with **unsolved** ones only |
| 3 | Solve like a 3×3 | use only outer faces (`U D L R F B`, plus `x`/`y`/`z`) and the 3×3 steps above |

**5×5 edge (OLL) parity** — one edge looks flipped on the last layer. Hold it **front-top**:

```
2R2 B2 U2 2L U2 2R' U2 2R U2 F2 2R F2 2L' B2 2R2
```

Chunks to memorise:

```
2R2 B2 U2  |  2L U2 2R'  |  U2 2R U2 F2  |  2R F2 2L'  |  B2 2R2
```

It swaps only the two wings of the front-top edge — nothing else moves. See [chapter 5](05-oll-parity.md) for the step-by-step pictures.

**5×5 has no PLL parity.** After OLL parity is fixed, use normal 3×3 PLL cases:

| 5×5 last-layer lookalike | Actually | Algorithm |
|--------------------------|----------|-----------|
| two edges + two corners out of place | T perm | `R U R' U' R' F R2 U' R' U' R U R' F'` |
| two edges look swapped, corners correct | 3-edge cycle (U perm), solved edge at back | `R U' R U R U R U' R' U' R2` |

**4×4 PLL parity** (even cubes only): `Rw2 U2 Rw2 Uw2 Rw2 Uw2` — see [chapter 6](06-pll-parity.md).

---

## Troubleshooting

### 3×3

| Symptom | Cause / fix |
|---------|-------------|
| Corner stuck in the bottom layer, wrong slot or twisted | Hold that slot front-right and do `R U R' U'` once to pop it to the top layer, then re-solve it. |
| Middle-layer edge stuck in a slot | Hold that slot front-right and do `U R U' R' U' F' U F` to eject it to the top layer. |
| Yellow cross looks stuck | Check the hold: L-shape at **top-left**, line **horizontal**. |
| Step 5 edges won't line up | Regrip so the **unmatched** edges are front+left (adjacent case) or left+right (opposite case) — not the matched ones. |
| Only 2 corners are in the right position | Physically impossible on a 3×3 — take the cube apart and reassemble it. |
| One corner twisted or one edge flipped, rest solved | Physically impossible — reassemble the piece correctly. |
| Cube seems unsolvable after step 6 or 7 | You may have turned the whole cube instead of only `D` in step 7 — reset to a known state and redo steps 6–7. |

### 5×5

| Symptom | Cause / fix |
|---------|-------------|
| Centres scramble during edge pairing | Use wide moves (`Rw`), and undo them after the swap; don't substitute `2R` for `Rw`. |
| One edge flipped on the last layer | Edge parity → apply the [chapter 5](05-oll-parity.md) algorithm with the edge front-top. |
| Centres scrambled *after* the parity algorithm | You used wide moves (`Rw`/`Lw`) where the algorithm needs **inner slices** (`2R`/`2L`). |
| Last layer has two edges "swapped" | Normal 3×3 case (T perm or U perm) — **not** parity → [chapter 6](06-pll-parity.md). |
| A single wing looks swapped after pairing | That edge was paired with the wrong wing; unpair it with a wide move and redo it. |

---

## Credits & licence

Tutorial videos are by **J Perm**, **M Cuberzz** and **Cuber Stu** — see the [video credits table](../README.md#video-credits). Guide text and diagrams are licensed [CC BY-SA 4.0](../LICENSE); scripts are [MIT](../scripts/LICENSE).
