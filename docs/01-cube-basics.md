# 1. Cube basics & notation

[← Back to the hub](../README.md) · [Next: Solve the 3×3 →](02-3x3-beginner.md)

Before learning any algorithm, you need three things: to know what the pieces are, which way is "clockwise", and how to read a move. This chapter covers all three.

---

## 1.1 The cube is not 54 stickers — it is 26 pieces

A 3×3 cube has three kinds of pieces. Only the centres are fixed in place; edges and corners move around them.

![Diagram: the three kinds of pieces — centre, edge and corner, each highlighted on a solved face](../assets/diagrams/01-pieces.svg)

| Piece | How many | How to spot it | Can it be twisted in place? |
|-------|----------|----------------|-----------------------------|
| **Centre** | 6 (1 per face) | one sticker | no — it never moves |
| **Edge** | 12 | two stickers, two colours | no — only flipped or swapped |
| **Corner** | 8 | three stickers, three colours | yes — it can be twisted |

Because the centres never move on a 3×3, **each face's colour is defined by its centre**. On the 5×5 the centres come in nine moveable pieces per face, so there the finished "centre" is simply the matching 3×3 block (see [chapter 3](03-5x5-reduction.md)).

A solved cube looks like this (white on top, yellow underneath, green facing you):

![Diagram: unfolded cube net of a solved 3x3](../assets/diagrams/01-cube-net.svg)

> **Colour scheme:** this guide uses the standard *Western* scheme — white opposite yellow, green opposite blue, red opposite orange, with white on top and green in front. Other cubes may use different colours; the method is identical, just substitute your own colours. When solving, hold the cube with the **white centre on top** for the white-cross step, then turn it so **white is on the bottom** for the rest of the solve.

---

## 1.2 Clockwise always means "as you look straight at that face"

Every move is written from the perspective of a person looking directly at the face being turned:

![Diagram: clockwise turns for U, F, R, B, L and D faces](../assets/diagrams/01-face-turns.svg)

So `U` is clockwise looking at the top, `F` is clockwise looking at the front, and `D` is clockwise looking at the bottom (which from above looks counter-clockwise). The apostrophe in `U'` means **counter-clockwise**: exactly undo the move `U`.

---

## 1.3 Reading the notation

| Written | Say it | What to do |
|---------|--------|------------|
| `U` `D` `L` `R` `F` `B` | "U", "R", … | Turn that face **clockwise** 90° |
| `U'` `R'` `F'` … | "U prime", "R prime" | Turn that face **counter-clockwise** 90° |
| `U2` `R2` … | "U two" | Turn that face **180°** (direction doesn't matter) |
| `Rw` `Uw` `Fw` … | "R wide" | Turn the **two** layers nearest that face together |
| `3Rw` | "three R wide" | Turn the **three** layers nearest that face (used on 5×5) |
| `2R` `2L` | "two R", "two L" | Turn **only the 2nd layer** from that side — an inner slice, outer face stays put |
| `x` `y` `z` | — | Tilt the **whole cube** as if turning `R`, `U`, `F` (used to re-grip) |
| `x'` `y2` … | — | The same, in reverse / twice |

**Reading order:** moves are executed left to right. An algorithm is just a list of moves separated by spaces:

```
R U R' U'
```

means: right face clockwise → top face clockwise → right face counter-clockwise → top face counter-clockwise. That four-move sequence (`R U R' U'`) is the single most-used algorithm in the beginner method — it is worth doing it slowly 20 times before you start solving.

Wide and slice moves are covered with pictures in [chapter 3 §3.1](03-5x5-reduction.md#31-5×5-notation-wide-moves-and-slices).

---

## 1.4 How to hold the cube

- **Always hold the cube still and turn faces** — never rotate the whole cube unless an algorithm says `x`, `y`, or `z`. Most beginner mistakes come from regripping without noticing.
- Prefer turning faces with your **fingers**, not your whole wrist: for `R U R' U'`, flick `R`/`R'` with the right index/middle finger and `U`/`U'` with the left index finger. This is optional, but it makes the trigger feel natural.
- When the instructions say "hold the white cross on the bottom", white should be facing the floor and you should still see one full face pointing at you.

Ready? Continue to [Solve the 3×3 →](02-3x3-beginner.md)
