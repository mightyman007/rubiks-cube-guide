# 3. Solve the 5×5 — the reduction method

[← Previous: Solve the 3×3](02-3x3-beginner.md) · [Hub](../README.md) · [Next: Parity explained →](04-parity-explained.md)

The **reduction method** solves a 5×5 in three phases:

1. **Centres** — turn each face's nine centre pieces into a solid 3×3 block.
2. **Edge pairing** — join each edge's three pieces into one unit (a "tredge").
3. **Solve like a 3×3** — using only outer face turns, the reduced 5×5 moves exactly like a 3×3.

The only new thing is **edge parity** on the very last edge, covered in [chapter 5](05-oll-parity.md). You do **not** need to be able to solve a 4×4 for any of this.

[![Watch: J Perm — Learn How to Solve a 5x5 in 8 Minutes (Beginner Tutorial)](https://img.youtube.com/vi/d1I-jJlVwB4/hqdefault.jpg)](https://www.youtube.com/watch?v=d1I-jJlVwB4&t=0s)

> Video: **J Perm — Learn How to Solve a 5x5 in 8 Minutes (Beginner Tutorial)**. The timestamps below match this video: `0:00` first centre bars · `1:24` last bar · `2:30` restore centres · `4:19` edge pairing · `5:04` lift into the top layer · `6:26` parity.

---

## 3.1 5×5 notation: wide moves and slices

The 3×3 notation from [chapter 1](01-cube-basics.md) still applies, but on a 5×5 you can also turn **several layers at once** or **just an inner layer**. This is the number-one source of confusion, so look at the pictures:

![Diagram: R, Rw, 3Rw and 2R highlighted on a 5x5 cube](../assets/diagrams/03-wide-moves.svg)

| Written | Layers that turn | Example use |
|---------|------------------|-------------|
| `R` | outer right layer only | the 3×3 stage |
| `Rw` (or `r`) | the **two** rightmost layers together | building centres, slicing edges |
| `3Rw` | the **three** rightmost layers together | edge parity algorithm |
| `2R` | **only the 2nd layer** from the right — no outer face | edge parity algorithm |

The same pattern works for all faces: `Lw`, `3Rw`, `2L`, `Uw`, `2U`, `Fw`, `2F`, … An apostrophe (`2R'`) reverses the turn and `2` (`2R2`) means 180°.

> **Tip:** in a wide move like `Rw`, the outer right face turns too. In a slice move like `2R`, the outer right face does **not** move. If your centres get scrambled, check which kind of move you used.

---

## 3.2 Phase 1 — Build the six centres

**Goal:** each face's nine centre pieces are all the same colour (a solid 3×3 block around the fixed centre piece).

![Diagram: 5x5 cube with the centres solved and edges and corners greyed out](../assets/diagrams/03-centers-goal.svg)

A 5×5 has 9 centre pieces per face: the very middle one is fixed like a 3×3 centre, and the other eight move around. Unlike a 3×3, centre pieces can be swapped between faces — so there is real work here.

A 5×5 has **three kinds of edge piece**, and the centres are just as modular:

![Diagram: centres, wings and midge highlighted on a 5x5 cube](../assets/diagrams/03-piece-types.svg)

**Beginner approach** (no algorithms — all intuitive):

1. Pick **white** and build a 2×2 or 3-piece bar of white centre pieces around the white fixed centre.
2. Build the **opposite centre (yellow)** next, keeping white safe on one side of the cube.
3. Build the remaining four centres — a common order is any two adjacent ones, then the last two.
4. The standard building block is a **bar of three** centre pieces: line three matching pieces up in an inner slice, then slide the bar onto its face with a wide move.
5. **For the last centre(s):** insert the final bars with a couple of short wide-move sequences, then **restore any centres you disturbed** with the matching wide moves before moving on.

[![Watch: centres (0:00–2:30)](https://img.youtube.com/vi/d1I-jJlVwB4/hqdefault.jpg)](https://www.youtube.com/watch?v=d1I-jJlVwB4&t=0s)

**If it didn't work:**
- *A solved centre gets broken every time you move a bar* — that's normal while building the last centres; restore it with the inverse wide move after the insertion.
- *Two centre pieces of the same colour are swapped on the last face* — you missed restoring a slice turn; undo and redo the last insertion.
- *You mixed up which colour goes where* — the **fixed centre pieces** tell you which colour belongs on each face (the centres cannot lie). Keep using them as your reference.

---

## 3.3 Phase 2 — Edge pairing ("tredges")

**Goal:** on every edge, the left wing, midge and right wing travel together as a single edge — a **tredge**.

![Diagram: one tredge on the front-top edge of a 5x5, with left wing, midge and right wing highlighted](../assets/diagrams/03-tredge.svg)

Once all 12 edges are paired, treat each tredge as one 3×3 edge.

**Beginner approach** (details in the video at 4:19–6:26):

1. Pick an edge whose three pieces (left wing, midge, right wing) show the same two colours.
2. Bring two matching pieces together using wide moves — the standard slice-flip-slice technique.
3. If the two pieces are joined but **one is upside down / flipped**, flip the edge with:

   ```
   R U R' F R' F' R
   ```

   Hold the mismatched edge at the **front-right**, with the part you want to flip in the top layer, then do the algorithm.
4. Join the third piece to complete the tredge.
5. **Lift it out of the way:** move the completed tredge into the top layer with a wide move, replace it there with an **unsolved** edge, and move that one back down.
6. Restore any centres you disturbed, and repeat. For the **last few edges**, use the *slice-flip-slice* technique shown in the video (`5:35`–`6:26`).

> **Rule of thumb:** never replace a solved tredge with another solved tredge. Swap it with an unsolved one.

[![Watch: edge pairing (4:19–6:26)](https://img.youtube.com/vi/d1I-jJlVwB4/hqdefault.jpg)](https://www.youtube.com/watch?v=d1I-jJlVwB4&t=259s)

**If it didn't work:**
- *Centres are messed up after pairing* — you finished with a wide move and didn't undo it. Pair edges by doing wide move → swap → inverse wide move; the centres should come back every time.
- *You paired two wings of the wrong edge together* — remember each edge is defined by **two colours**. A wing piece showing white + green belongs to the white-green edge only.
- *Everything is paired except one edge whose two outer pieces look flipped* — that is the normal **edge parity** case. Do nothing about it here; go to [chapter 5](05-oll-parity.md).

---

## 3.4 Phase 3 — Solve like a 3×3

With centres solved and all 12 tredges paired, **turn only outer faces** (`U D L R F B`, plus `x`/`y`/`z` regrips). The 5×5 now behaves **exactly** like a 3×3:

- Its centres act like the 3×3's fixed centres.
- Each tredge acts like one 3×3 edge.
- The 8 corners are ordinary corners.

Complete it with the [3×3 beginner method](02-3x3-beginner.md), starting from **Step 4** (yellow cross) or even Step 1 if you prefer to solve the white cross directly:

| 3×3 stage | Algorithm (5×5 outer layers only) |
|-----------|-----------------------------------|
| White cross | intuitive |
| First layer corners | `R U R' U'` (repeat) |
| Second layer | `U R U' R' U' F' U F` / `U' L' U L U F U' F'` |
| Yellow cross | `F R U R' U' F'` / `F U R U' R' F'` |
| Line up cross | unmatched adjacent: `R U R' U R U2 R' U` · opposite: `R U R' U' R' F R2 U' R' U' R U R' F'` (see [step 5](02-3x3-beginner.md#step-5--line-up-the-yellow-cross-side-colours)) |
| Place corners | `U R' F R' B2 R F' R' B2 R2 U'` |
| Twist corners | `R' D' R D` (repeat) |

**The one difference from a 3×3:** if at the yellow-cross stage (step 4) you find **exactly one edge is flipped** — a single tredge with its wings swapped and nothing else wrong — that is **5×5 edge parity**, not a mistake. Fix it first with [chapter 5](05-oll-parity.md), then continue with the normal yellow-cross step.

There is **no PLL parity** on a 5×5 (only on even cubes like a 4×4). See [chapter 6](06-pll-parity.md) for why.

[![Watch: J Perm — 5x5 Beginner Method, Full Example Solve](https://img.youtube.com/vi/XrnMAf5R3oE/hqdefault.jpg)](https://www.youtube.com/watch?v=XrnMAf5R3oE)

---

## 5×5 quick troubleshooting

| Symptom | Cause / fix |
|---------|-------------|
| Centres keep breaking during edge pairing | You are using slice moves (`2R`) instead of wide moves (`Rw`), or not undoing the wide move afterwards. |
| One flipped edge on the last layer | Normal 5×5 **edge (OLL) parity** → [chapter 5](05-oll-parity.md). |
| A single wing piece looks swapped after pairing | You paired the wrong wing; take the tredge apart with a wide move and re-pair it. |
| Last layer looks like two edges are swapped | That is a normal 3×3 PLL case (T perm or U perm) — **not** parity → [chapter 6](06-pll-parity.md). |
| Fixed centre colours seem "wrong" | The fixed centres are the truth: white is always opposite yellow, green opposite blue, red opposite orange. |

**Next:** [Why parity happens →](04-parity-explained.md)
