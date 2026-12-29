# 6. PLL parity — and why the 5×5 doesn't have it

[← Previous: OLL / edge parity](05-oll-parity.md) · [Hub](../README.md) · [Next: Cheat sheet →](07-cheatsheet.md)

**Short answer:** a 5×5 has **no PLL parity**. Once you have fixed [edge (OLL) parity](05-oll-parity.md), everything left on the last layer is an ordinary 3×3 case. This chapter explains why, covers the *real* PLL parity on the 4×4 so you recognise the difference, and shows how to fix the two 3×3 cases that beginners mistake for parity.

---

## 6.1 Why the 5×5 can't have PLL parity

PLL parity is the situation where **two edge pairs are swapped** (or two corners are swapped) while everything else is solved. It cannot happen on a 3×3 — and on a 5×5, after reduction, the cube *is* effectively a 3×3:

- The 5×5 has **fixed centre pieces** (the middle centre on each face never moves), so face colours are anchored just like a 3×3.
- Each tredge has a **midge** in the middle — a piece that behaves exactly like a 3×3 edge.
- Corners are ordinary corners.

That means the corners, midges and fixed centres obey the same restrictions as a 3×3: you can never swap just two of them. The only extra freedom on a 5×5 comes from the **wings**, and that is exactly what [edge parity](05-oll-parity.md) is. There is no second, independent "swap" problem.

| Cube | Edge parity (one flipped edge) | PLL parity (two edges/corners swapped) |
|------|-------------------------------|----------------------------------------|
| 3×3 | impossible | impossible |
| **5×5** | **yes** — two wings swapped on one tredge | **no** — fixed centres + midges |
| 4×4 | yes | **yes** — no fixed centres, no midges |

---

## 6.2 What PLL parity looks like on a 4×4 (so you know it when you see it)

PLL parity is a genuine **4×4** (and other even-cube) problem. The 4×4 has no fixed centres and no middle edge piece, so after pairing its edges, two paired edges can end up swapped while everything else is solved:

![Diagram: a 4x4 with two paired edges swapped (PLL parity), then fixed with Rw2 U2 Rw2 Uw2 Rw2 Uw2](../assets/diagrams/06-4x4-pll-parity.svg)

One common fix for the opposite-pair case (shown above) is:

```
Rw2 U2 Rw2 Uw2 Rw2 Uw2
```

Adjacent swapped pairs need one extra setup turn before this algorithm — the linked video below covers the aligned case. Remember: **none of this applies to a 5×5**. If you own both cubes, this is the clearest way to tell them apart.

---

## 6.3 The two 5×5 "looks like parity" cases (they're normal 3×3 cases)

On a 5×5, after OLL parity is fixed and the last layer is oriented (all yellow on top), the edges and corners may be out of position. Beginners often call this "PLL parity", but these are ordinary 3×3 permutations with standard beginner algorithms.

### Case A — two edges look swapped **and the corners are out of place too**

This is a **T perm**. Hold the cube so the two **correctly placed corners** are on the left (the "headlights"), then do:

```
R U R' U' R' F R2 U' R' U' R U R' F'
```

![Diagram: T perm before and after — two edges and two corners swapped, then solved](../assets/diagrams/06-t-perm.svg)

The T perm swaps two corners and two opposite edges at once — that is why *both* look wrong. It keeps every piece yellow-up.

### Case B — two edges look swapped **and all four corners are correct**

This is a **3-edge cycle** (a "U perm"). Hold the single **already-solved edge at the back**, then do:

```
R U' R U R U R U' R' U' R2
```

![Diagram: U perm before and after — three edges cycled with one edge held at the back, then solved](../assets/diagrams/06-u-perm.svg)

If applying it once doesn't solve the last layer, repeat the **same** algorithm with the **same grip** (keep the solved edge at the back): the cycle has three positions, so at most two more repetitions finish it.

### Case C — corners are swapped/twisted but the edges are fine

That's not parity either — go back to [step 6](02-3x3-beginner.md#step-6--put-the-corners-in-their-correct-positions) (place corners) and [step 7](02-3x3-beginner.md#step-7--twist-the-corners-to-finish) (twist corners) of the 3×3 beginner method.

[![Watch: J Perm — Rubik's Cube: Easy 2-Look PLL Tutorial (Beginner CFOP)](https://img.youtube.com/vi/f_Yor-ydZjs/hqdefault.jpg)](https://www.youtube.com/watch?v=f_Yor-ydZjs)

> Video: **J Perm — Rubik's Cube: Easy 2-Look PLL Tutorial (Beginner CFOP)**. Shows the full set of normal 3×3 last-layer permutations, including the T perm and U perm above.

---

## 6.4 Summary

| What you see on the 5×5 last layer | What it actually is | Where to go |
|-------------------------------------|---------------------|-------------|
| Exactly **one** edge flipped, everything else solved | 5×5 edge parity (real parity) | [Chapter 5](05-oll-parity.md) |
| Two edges + two corners out of place, everything yellow-up | Normal T perm | Case A above |
| Two edges out of place, corners correct, everything yellow-up | Normal 3-edge cycle (U perm) | Case B above |
| Corners twisted / out of place, edges fine | Normal 3×3 corner steps | [3×3 steps 6–7](02-3x3-beginner.md) |
| On a **4×4**: two paired edges swapped, rest solved | 4×4 PLL parity | §6.2 above |

**Next:** [Cheat sheet & troubleshooting →](07-cheatsheet.md)
