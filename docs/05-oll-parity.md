# 5. OLL / edge parity — recognise it and fix it

[← Previous: Parity explained](04-parity-explained.md) · [Hub](../README.md) · [Next: PLL parity & lookalikes →](06-pll-parity.md)

If you have [reduced](03-5x5-reduction.md) your 5×5 and the last layer has **exactly one flipped edge** — one tredge whose wings are the wrong way round, with everything else solved — you have **5×5 edge parity** (also called **OLL parity**). This chapter shows how to recognise it and gives you a single algorithm that fixes it while leaving every other piece untouched.

---

## 5.1 Recognise it

![Diagram: a normal 3x3 last layer next to the 5x5 edge parity state, with the two wrong wings highlighted](../assets/diagrams/05-oll-parity-recognition.svg)

Hold the cube with **yellow on top** and the **bad edge at the front-top** (between the `U` and `F` faces). Check:

- All **centres** are solved.
- All other **edges** are paired and correct.
- **Exactly one edge** looks flipped — you can see its two wings showing the wrong colour on top.
- The corners may be solved or not; that doesn't matter for recognition.

If yes, this is edge parity. If *two or more* edges are flipped, it is not parity — redo the yellow cross step from the [3×3 method](02-3x3-beginner.md#step-4--the-yellow-cross).

> The corners do **not** need to be solved before you do this. The algorithm below only touches the two wings of the front-top edge.

---

## 5.2 The edge-parity algorithm

With the flipped edge at **front-top**, do:

```
2R2 B2 U2 2L U2 2R' U2 2R U2 F2 2R F2 2L' B2 2R2
```

Reminder on the notation (pictures in [§3.1](03-5x5-reduction.md#31-5×5-notation-wide-moves-and-slices)):

- **`2R` / `2L`** — turn **only the second layer** from the right / left. The outer faces do **not** move.
- `2R2` — turn that slice 180°.
- Apostrophes reverse direction: `2R'`, `2L'`.

**What it does:** it swaps just the **two wing pieces** of the front-top edge. The midge between them, the centres, the corners and the other edges are all left exactly where they were. That is why one algorithm is enough — the state is literally "these two wings are swapped".

### Memory aid

The algorithm is symmetric around three chunks — start and end with the same bookend:

```
2R2 B2 U2   |   2L U2 2R'   |   U2 2R U2 F2   |   2R F2 2L'   |   B2 2R2
└─ bookend ─┘    └──────────────── alternating 2R / 2L slices ─────────────┘   └─ bookend ─┘
```

Notice every slice turn sits between `U2` or `F2`/`B2` moves, and the outer faces never turn at all. Say it out loud a few times: *"two-R-two, B-two, U-two…"*

---

## 5.3 Follow it step by step

The picture below starts from the pure parity state and shows the cube after each chunk of the algorithm. **The middle steps look badly scrambled — that is completely normal.** Do not stop and do not try to fix anything until the last chunk, when the cube snaps back to solved.

![Diagram: 5x5 edge parity algorithm checkpoint by checkpoint from flipped edge to solved](../assets/diagrams/05-oll-parity-steps.svg)

| Step | Moves | What you'll see |
|------|-------|-----------------|
| Start | — | one flipped edge at front-top |
| 1 | `2R2 B2 U2` | the right slice has moved; the cube looks messy |
| 2 | `2L U2 2R'` | still messy — keep going |
| 3 | `U2 2R U2 F2` | more slice turns, centres temporarily shuffled |
| 4 | `2R F2 2L'` | almost back |
| 5 | `B2 2R2` | **solved** — the flipped edge is fixed |

After the final `2R2`, if you were mid-way through the 3×3 stage, continue where you left off (for example, finish the yellow cross step from [chapter 2](02-3x3-beginner.md#step-4--the-yellow-cross)).

---

## 5.4 Watch it demonstrated

[![Watch: M Cuberzz — 4X4 and 5X5 Parity Tutorial (Made Easy in 3 mins)](https://img.youtube.com/vi/vBaYJ7a-Bb4/hqdefault.jpg)](https://www.youtube.com/watch?v=vBaYJ7a-Bb4)

> **M Cuberzz — 4X4 and 5X5 Parity Tutorial (Made Easy in 3 mins).** A quick walkthrough of both cubes' parity cases.

[![Watch: Cuber Stu — 4x4 & 5x5 Rubik's Cube OLL Parity Tutorial](https://img.youtube.com/vi/IvW1Ee9g2Nc/hqdefault.jpg)](https://www.youtube.com/watch?v=IvW1Ee9g2Nc)

> **Cuber Stu — 4x4 & 5x5 Rubik's Cube OLL Parity Tutorial.** A slower, step-by-step demonstration of the OLL parity algorithm.

J Perm's 5×5 tutorial demonstrates parity at **6:26** in [his video](https://www.youtube.com/watch?v=d1I-jJlVwB4&t=386s). Different tutorials teach different edge-parity algorithms — they all fix the same two wings. The algorithm above is chosen here because it touches **only** those two pieces (easy to verify, and it never disturbs centres or corners).

---

## 5.5 If it didn't work

| Symptom | Likely cause |
|---------|--------------|
| The centres are scrambled after the algorithm | You turned **wide moves** (`Rw`, `Lw`, `3Rw`) instead of **inner slices** (`2R`, `2L`). Only the second layer turns. |
| The edge is still flipped | A move was missed or reversed — try again from the start with the bad edge at front-top. |
| Two edges now look wrong / more of the cube is messed up | You rotated the cube mid-algorithm or lost the front-top position. Start over from the pure parity state; the algorithm's inverse is itself (doing it twice returns to the start). |
| Everything is solved except one corner is twisted | That is not parity — on a real 5×5 a corner can be twisted only by taking the cube apart. Reassemble it. |
| Last layer fixed, but now two edges seem swapped | That is a normal 3×3 case (or 4×4 PLL parity if you're on a 4×4) → [chapter 6](06-pll-parity.md). |

**Next:** [PLL parity — and why the 5×5 doesn't have it →](06-pll-parity.md)
