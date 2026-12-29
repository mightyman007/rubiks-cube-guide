# 4. Parity explained (without the maths)

[← Previous: Solve the 5×5](03-5x5-reduction.md) · [Hub](../README.md) · [Next: OLL / edge parity →](05-oll-parity.md)

"Parity" sounds scary, but the idea is simple:

> **Parity is a cube state that is impossible on a 3×3 but perfectly legal on a bigger cube.**

On a 5×5 there is exactly **one** kind of parity you will meet in the reduction method: **edge parity** (also called **OLL parity**) — a single edge on the last layer that appears flipped. This chapter explains *what it actually is* and how to recognise it. [Chapter 5](05-oll-parity.md) gives you the fix.

---

## 4.1 On a 3×3, an edge is one solid piece

On a 3×3, every edge is a single plastic piece with two stickers. That piece can move to a different slot or be flipped, but the cube's mechanics restrict it:

- You can never flip **exactly one edge** while everything else is solved.
- You can never swap **exactly two edges** while everything else is solved.

If you see either of those on a 3×3, a piece has been popped out and put back wrong.

A 3×3's last layer can therefore be solved with a small set of legal cases, and the beginner method in [chapter 2](02-3x3-beginner.md) handles all of them.

---

## 4.2 On a 5×5, an edge is THREE pieces

On a 5×5, what looks like one edge is really three separate pieces — a **left wing**, a **midge**, and a **right wing**:

![Diagram: the two outer wings of a 5x5 edge highlighted, with the middle piece untouched](../assets/diagrams/04-two-wings.svg)

When you pair edges (phase 2), you are locking these three pieces together. Most of the time they line up correctly. But on the **very last edge**, the two wings can end up **swapped relative to the midge**: the wings trade places and flip, while the midge stays correct.

That state is exactly what **5×5 edge parity** looks like:

![Diagram: 3x3 normal last layer vs 5x5 edge parity with one flipped edge](../assets/diagrams/05-oll-parity-recognition.svg)

Look carefully at the 5×5 on the right:

- The **midge** in the middle of the front-top edge is still correct.
- The **two wings** on either side of it are flipped, so the whole edge *looks* like one flipped 3×3 edge.
- Corners, all other edges and all centres are solved.

On a 3×3 that would be impossible because there is no separate wing piece to flip. On a 5×5 the wings are independent pieces, so this odd arrangement is legal. **That is all parity is.**

---

## 4.3 Which cubes have which parity?

| Cube | Edge parity (OLL) | PLL parity (two edges/corners swapped) | Why |
|------|-------------------|----------------------------------------|-----|
| 3×3 | impossible | impossible | one piece per edge; fixed centres |
| **5×5** | **yes** — two wings swapped on one edge | **no** | fixed centres and midges keep it a true 3×3 after reduction |
| 4×4 | yes | **yes** | no fixed centres, so two edge pairs can swap |

- **5×5 only has edge parity.** After pairing, its fixed centres and midges make it behave like a genuine 3×3, so every last-layer case after edge parity is fixed is an ordinary 3×3 case.
- **4×4 has both.** The 4×4 has no fixed centres and no midges, so it has an extra degree of freedom that allows two paired edges (or two corners) to be swapped. That second one is "PLL parity". It does not exist on a 5×5 — but the 3×3 cases that *look* like it are covered in [chapter 6](06-pll-parity.md).

---

## 4.4 Which parity am I looking at?

Use this flowchart when the cube is almost finished:

```mermaid
flowchart TD
    A["Centres solved and all 12 edges paired?"] -->|No| B["Finish edge pairing (chapter 3)"]
    A -->|Yes| C["Turn only outer faces and solve the 3×3 stage"]
    C --> D{"Last layer: does exactly ONE edge look flipped?"}
    D -->|Yes| E["5×5 edge (OLL) parity → chapter 5"]
    D -->|No| F["Do the normal 3×3 yellow cross and last layer"]
    F --> G{"Is the last layer solved?"}
    G -->|No| H["Two edges look swapped or corners are off: a normal 3×3 PLL case → chapter 6"]
    G -->|Yes| I["Solved"]
```

**In words:**

1. **One edge flipped on the last layer** → edge parity (`OLL parity`). Fix with [chapter 5](05-oll-parity.md).
2. **Two edges look swapped, corners also out of place** → a normal T perm → [chapter 6](06-pll-parity.md).
3. **Two edges look swapped, corners all correct** → a normal 3-edge cycle (U perm) → [chapter 6](06-pll-parity.md).
4. Anything else on the last layer → another ordinary 3×3 case; the beginner method covers all of them.

> **Remember:** parity does **not** mean your cube is broken or magnetised. It is a perfectly valid state of a 5×5. The algorithm in the next chapter returns it to a normal 3×3 state in about 20 moves.

**Next:** [Fix OLL / edge parity →](05-oll-parity.md)
