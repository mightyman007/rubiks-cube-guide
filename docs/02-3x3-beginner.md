# 2. Solve the 3×3 — beginner method

[← Previous: Cube basics](01-cube-basics.md) · [Hub](../README.md) · [Next: Solve the 5×5 →](03-5x5-reduction.md)

This is the **layer-by-layer (LBL) beginner method**: you solve the cube one layer at a time, from the bottom up. It uses only a handful of short algorithms, and most of them are built from the four-move trigger `R U R' U'`.

With a little practice this method solves a cube in about 2–4 minutes. Speed comes later — first get *reliable*.

[![Watch: J Perm — Learn How to Solve a Rubik's Cube in 10 Minutes (Beginner Tutorial)](https://img.youtube.com/vi/7Ron6MN45LY/hqdefault.jpg)](https://www.youtube.com/watch?v=7Ron6MN45LY&t=20s)

> Video: **J Perm — Learn How to Solve a Rubik's Cube in 10 Minutes (Beginner Tutorial)**. Each step below links to the exact chapter in that video. The written steps and diagrams here are self-contained, so use whichever you prefer.

## The seven steps at a glance

| Step | What you solve | Algorithm(s) used |
|------|----------------|-------------------|
| 1 | White cross (on top) | intuitive — no fixed algorithm |
| 2 | First layer / white corners | `R U R' U'` (repeat) |
| 3 | Middle layer edges | `U R U' R' U' F' U F` or `U' L' U L U F U' F'` |
| 4 | Yellow cross | `F R U R' U' F'` and `F U R U' R' F'` |
| 5 | Yellow cross side colours | `R U R' U R U2 R' U` (adjacent swap) or `R U R' U' R' F R2 U' R' U' R U R' F'` (T perm) |
| 6 | Put the corners in place | `U R' F R' B2 R F' R' B2 R2 U'` (corner 3-cycle) |
| 7 | Twist the corners | `R' D' R D` (repeat) |

**The golden rule:** all of steps 4–6 are done with **yellow on top**. In step 7 you turn the cube over so yellow is on the bottom.

---

## Step 1 — The white cross

**Goal:** four white edges form a plus sign around the white centre, and each edge's side colour matches the centre next to it.

![Diagram: the white cross solved on top, side stickers matching the side centres](../assets/diagrams/02-white-cross.svg)

Hold the cube with the **white centre on top**.

1. Find a white **edge** piece (two colours, one of them white).
2. If the white edge is in the bottom layer: turn the bottom layer (`D`) until its **other colour matches the centre of the same colour** on a side face. Turn that side face 180° to bring the white edge up beside the white centre.
3. If the white edge is already in the top layer but **flipped** (white is not on top): turn its side face 180° to send it down to the bottom layer, move the bottom layer to bring the edge clear of that face, then insert it again using the rule above.
4. If a white edge is stuck in the middle layer: turn that side face to move it up to the top layer (it may disturb a solved edge — just put that one back afterwards).

Do this for all four white edges. **Check the side colours**, not just the white plus sign: a white edge sitting above the wrong centre is not solved.

[![Watch step 1: white cross (0:20)](https://img.youtube.com/vi/7Ron6MN45LY/hqdefault.jpg)](https://www.youtube.com/watch?v=7Ron6MN45LY&t=20s)

**If it didn't work:**
- *White cross is there, but two side stickers are swapped* — that edge was placed above the wrong centre. Take it back down and place it over the correct centre.
- *You keep breaking edges you already solved* — turn only `D` to reposition edges still in the bottom; bring new pieces into the top through the side faces you haven't finished yet.

Now turn the whole cube so **white is on the bottom** for the rest of the solve.

---

## Step 2 — The first layer (white corners)

**Goal:** the white cross now has its four corners filled in, so the whole white face is solid and the bottom row of every side face matches.

![Diagram: unfolded cube with the first (white) layer solved and the rest greyed out](../assets/diagrams/02-first-layer.svg)

The only algorithm you need here is the four-move trigger:

```
R U R' U'
```

1. Find a corner piece in the top layer with **white** on it.
2. Turn the top layer (`U`) until the corner sits directly **above the slot where it belongs** (check all three colours against the three centres around that slot).
3. Hold the corner at the **front-right** and repeat `R U R' U'` until the corner drops into place. It takes 1, 3, or 5 repetitions — never stop in the middle of a repetition.
4. Repeat for all four white corners.

![Diagram: repeating R U R' U' drives the corner into the bottom layer](../assets/diagrams/02-corner-trigger.svg)

*Left-handed mirror:* if the corner is at the front-left, you can use `L' U' L U` instead.

[![Watch step 2: first layer corners (1:44)](https://img.youtube.com/vi/7Ron6MN45LY/hqdefault.jpg)](https://www.youtube.com/watch?v=7Ron6MN45LY&t=104s)

**If it didn't work:**
- *The corner is stuck in the bottom layer, in the wrong slot or twisted* — hold that slot at the front-right and do `R U R' U'` once to pop the corner up to the top layer. Then solve it properly.
- *Everything gets scrambled* — you probably rotated the whole cube instead of turning `U`. Keep the white cross on the bottom and turn only the top layer to line up the next corner.

---

## Step 3 — The middle layer

**Goal:** the bottom two layers are solved — only the yellow top layer is scrambled.

![Diagram: unfolded cube with the first two layers solved and the yellow layer greyed out](../assets/diagrams/02-two-layers.svg)

Look at the **top layer** for an edge piece that has **no yellow** on it. Turn the top (`U`) until its front colour matches the front centre. Now look at its other colour:

| Top colour matches… | Do this algorithm | Reminder |
|---------------------|-------------------|----------|
| the **right** centre | `U R U' R' U' F' U F` | top half of the edge goes right |
| the **left** centre | `U' L' U L U F U' F'` | top half of the edge goes left |

![Diagram: before and after inserting a middle-layer edge with U R U' R' U' F' U F](../assets/diagrams/02-middle-insert.svg)

**If an edge is stuck in the middle layer** (wrong slot or flipped): hold the cube so that slot is at the front-right and do `U R U' R' U' F' U F`. That pops the stuck edge into the top layer so you can place it properly. (No need to undo anything — the algorithm automatically restores the rest of the first two layers.)

[![Watch step 3: second layer (4:00)](https://img.youtube.com/vi/7Ron6MN45LY/hqdefault.jpg)](https://www.youtube.com/watch?v=7Ron6MN45LY&t=240s)

**If it didn't work:**
- *The edge gets inserted but flipped* — you used the algorithm for the wrong side. Pop it back out and use the algorithm matching the direction of its top colour.
- *A first-layer corner got knocked out* — you turned `R` or `F` without finishing the full sequence; redo the full four-move trigger to restore the corner.

---

## Step 4 — The yellow cross

**Goal:** the four yellow edges form a plus sign on the top face. **Ignore the corners** for now.

Hold the cube with **yellow on top** and look only at the four yellow edge stickers on the top face. There are four possible patterns:

![Diagram: yellow cross cases — dot, L-shape held top-left, horizontal line, cross solved](../assets/diagrams/02-yellow-cross.svg)

| What you see | Hold it like this | Algorithm |
|--------------|-------------------|-----------|
| **Dot** (no yellow edges on top) | anything | `F R U R' U' F'` — this creates an L-shape |
| **L-shape** (two adjacent yellow edges) | yellow edges at **top + left** | `F U R U' R' F'` |
| **Line** (two opposite yellow edges) | line **horizontal** (left + right) | `F R U R' U' F'` |
| **Cross** (all four yellow edges) | — | done — go to step 5 |

If you are unsure which case you have, the algorithm still makes progress: dot → L → line → cross, rotating the top as needed.

> **Sanity check:** on a 3×3 you can only have 0, 2, or 4 yellow edges facing up. If you ever count 1 or 3, a piece has been twisted or flipped physically — the cube needs to be taken apart and reassembled.

[![Watch step 4: top cross (5:45)](https://img.youtube.com/vi/7Ron6MN45LY/hqdefault.jpg)](https://www.youtube.com/watch?v=7Ron6MN45LY&t=345s)

**If it didn't work:**
- *You keep getting the same non-cross case* — check that you are holding the L-shape at the top-left (not top-right), and the line horizontally (not vertically).
- *The first two layers got disturbed* — you missed a move at the start or end of the algorithm; `F` and `F'` must balance.

---

## Step 5 — Line up the yellow cross side colours

**Goal:** the yellow cross is correct on top **and** its four edge stickers match the side centres. That means the four top edge pieces are in their final positions.

![Diagram: before and after the T perm aligns the yellow cross side colours](../assets/diagrams/02-cross-aligned.svg)

Turn the **top layer** (`U`) until **two** yellow cross edges match their side centres. (If all four already match, skip to step 6.) With the yellow cross oriented, it is always possible to find such a rotation.

Exactly two edges match, so the other two are swapped. Look at the two **unmatched** edges:

| The two unmatched edges are… | Rotate the **whole cube** (`y`) so they sit at… | Do this algorithm |
|-----------------------------|--------------------------------------------------|-------------------|
| **adjacent** (side by side) | **front and left** | `R U R' U R U2 R' U` — swaps the front and left edges |
| **opposite** (across from each other) | **left and right** | `R U R' U' R' F R2 U' R' U' R U R' F'` (T perm) — swaps the left and right edges |

The whole-cube rotation is just a regrip so the algorithm's swap lines up with the two wrong edges — it does not change which edges match. After the algorithm all four cross side colours match.

![Diagram: before and after the T perm for the opposite-edge case](../assets/diagrams/02-cross-aligned.svg)

**Don't worry about the corners** — they may get shuffled (and the adjacent-edge algorithm also twists some of them). Step 6 puts them in the right *positions* and step 7 fixes their twist.

[![Watch step 5: top cross side colours (6:28)](https://img.youtube.com/vi/7Ron6MN45LY/hqdefault.jpg)](https://www.youtube.com/watch?v=7Ron6MN45LY&t=388s)

**If it didn't work:**
- *The two unmatched edges are adjacent, but the algorithm doesn't fix them* — make sure they are at **front and left** (not front-right) after the regrip. To check: the two edges showing the wrong side colour should be the two on the left/front corner of the top view.
- *The two unmatched edges are opposite, but they're left & right and nothing changed* — you may have applied the algorithm with the mismatched edges at front and back instead. Regrip so the two wrong edges are on the **left and right** faces.
- *The yellow cross itself got broken* — a face move was missed; redo step 4 to restore the cross, then repeat this step.

---

## Step 6 — Put the corners in their correct positions

**Goal:** every yellow corner is in its correct slot (the colours around it match the adjacent centres), even if it is twisted. Yellow is still on top.

![Diagram: before and after the corner 3-cycle](../assets/diagrams/02-corners-placed.svg)

A corner is in the **correct position** if its three colours are the three colours of the centres around its slot — you don't care yet whether yellow is facing up or the piece is twisted. (After step 5, corners may be shuffled *and* twisted; that is fine — this step fixes positions and step 7 fixes the yellow twist.)

- If **exactly one** corner is in the correct position, hold it at the **front-right**.
- If **none** are correct, hold any corner at the front-right (doing the algorithm once will put one corner in the right place).

Do the corner 3-cycle:

```
U R' F R' B2 R F' R' B2 R2 U'
```

This cycles the other three corners without twisting them, leaving the front-right corner untouched. Check again: if the three misplaced corners are cycled the wrong way, apply the same algorithm once more (with the correct corner still at front-right).

> If you ever find **exactly two** corners correct and two that need swapping, the cube is physically unsolvable in that state — a piece has been popped out. Take it apart and reassemble it solved.

[![Watch step 6: move the corners (7:18)](https://img.youtube.com/vi/7Ron6MN45LY/hqdefault.jpg)](https://www.youtube.com/watch?v=7Ron6MN45LY&t=438s)

**If it didn't work:**
- *A corner you already placed gets moved* — make sure the one correct corner is held at **front-right**, not front-left.
- *After the algorithm two corners are correct and two are wrong* — this can't come from a legal cube state; check for a popped piece.

---

## Step 7 — Twist the corners to finish

**Goal:** solve the cube.

1. Turn the **whole cube over** so that **yellow is on the bottom** and the unsolved corners are in the bottom layer (the cube is now upside-down from how you held it in step 6).
2. Hold an unsolved corner at the **front-right** and repeat the trigger `R' D' R D` until that corner is solved (yellow sticker facing down). It takes **2 or 4 repetitions** — always finish the full repetition, even if the corner looks solved halfway through.
3. **Without rotating the cube**, turn only the **bottom layer** (`D`) to bring the next unsolved corner to the front-right.
4. Repeat `R' D' R D` for that corner. The rest of the cube will look scrambled while you do this — don't panic, it sorts itself out once all four corners are done.
5. When the last corner is solved, turn the bottom layer to line it up. **Done!**

[![Watch step 7: final step (8:21)](https://img.youtube.com/vi/7Ron6MN45LY/hqdefault.jpg)](https://www.youtube.com/watch?v=7Ron6MN45LY&t=501s)

**The two classic mistakes:**
- **Rotating the whole cube** to bring the next corner to the front-right instead of turning the bottom layer `D`. Only the bottom layer moves.
- **Stopping halfway through `R' D' R D`** because the corner looks solved after 1 or 3 moves. Always complete the 4-move sequence.

---

## Watch a full example solve

Seeing the whole method start-to-finish is the fastest way to connect the steps:

[![Watch: J Perm — Beginner Method Rubik's Cube Example Solve](https://img.youtube.com/vi/DepFQpJ5KqU/hqdefault.jpg)](https://www.youtube.com/watch?v=DepFQpJ5KqU)

---

## Common "my cube is broken" moments

| Symptom | What it means |
|---------|---------------|
| One corner is twisted in place, everything else solved | Physically reassembled wrong — twist it back (or take the cube apart). |
| One edge is flipped in place, everything else solved | Physically impossible on a 3×3 — pop the edge out and flip it. |
| Exactly two corners need swapping | Physically impossible — a piece has been popped out. |
| One white edge can't be placed without breaking the cross | You're trying to place it above the wrong centre — match its side colour first. |

A 3×3 can **never** have a single flipped edge. A 5×5 *can* — that is [edge parity](05-oll-parity.md), and the next chapters explain it.

**All algorithms on one page:** [Cheat sheet →](07-cheatsheet.md) · **Now solve the 5×5:** [Chapter 3 →](03-5x5-reduction.md)
