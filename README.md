# Rubik's Cube Guide — 3×3 beginner method + 5×5 reduction & parity

A beginner-friendly, picture-first guide to solving the **3×3** and **5×5** Rubik's Cube:

- **3×3:** the classic layer-by-layer beginner method (white cross → first layer → middle layer → yellow last layer), with only a handful of short algorithms.
- **5×5:** the reduction method (centres → edge pairing → solve like a 3×3), including the move notation that trips everyone up.
- **Parity, finally explained plainly:** what 5×5 **edge (OLL) parity** actually is, why it can happen, how to recognise it in one glance, and a verified algorithm shown step-by-step across before/after pictures.
- **And the honest bit about "PLL parity":** a 5×5 does **not** have PLL parity — [chapter 6](docs/06-pll-parity.md) explains why, covers the 4×4 case, and shows the normal 3×3 cases it is usually confused with.

Every diagram is generated from a real cube simulator (`scripts/`), and every algorithm taught here is machine-verified to produce the pictured result. No prior cubing knowledge is assumed beyond being able to hold a cube.

> **New here?** Read [Cube basics & notation](docs/01-cube-basics.md) first, then work through the chapters in order.

---

## Contents

| # | Chapter | What you'll learn |
|---|---------|-------------------|
| 0 | **This page** | Quick-start, notation table, video credits |
| 1 | [Cube basics & notation](docs/01-cube-basics.md) | Pieces, colours, how to hold the cube, reading moves |
| 2 | [Solve the 3×3](docs/02-3x3-beginner.md) | Layer-by-layer beginner method in 7 steps |
| 3 | [Solve the 5×5: reduction](docs/03-5x5-reduction.md) | Centres, edge pairing, wide-move notation, common traps |
| 4 | [Parity explained](docs/04-parity-explained.md) | Why a 5×5 can have a single flipped edge (and a 3×3 cannot) |
| 5 | [OLL / edge parity](docs/05-oll-parity.md) | Recognise it, fix it: algorithm + 5 checkpoint diagrams |
| 6 | [PLL parity (and why the 5×5 doesn't have it)](docs/06-pll-parity.md) | 4×4 PLL parity vs. 5×5 lookalikes; T perm and U perm |
| 7 | [Cheat sheet & troubleshooting](docs/07-cheatsheet.md) | All algorithms in one place, plus "what went wrong?" fixes |

---

## Notation in 30 seconds

A move is a letter for the face you turn (as you look at that face): **U**p, **D**own, **L**eft, **R**ight, **F**ront, **B**ack.

| Move | Meaning |
|------|---------|
| `R` | Turn the right face **clockwise** 90° |
| `R'` | Turn the right face **counter-clockwise** 90° (the apostrophe means "reverse") |
| `R2` | Turn the right face 180° |
| `Rw` | Turn the **two** rightmost layers together (wide move) |
| `3Rw` | Turn the **three** rightmost layers (5×5: `3Rw` is three of the five layers) |
| `2R` | Turn **only the 2nd layer** from the right (an inner slice, no outer face) |
| `x`, `y`, `z` | Rotate the **whole cube** like `R`, `U`, `F` respectively (`x'` = opposite way) |

Moves are read left to right. An algorithm like `R U R' U'` means: turn R, then U, then the right face back, then the top back.

See [Cube basics](docs/01-cube-basics.md) for the pictured version, and [chapter 3](docs/03-5x5-reduction.md) for the 5×5-wide-move pictures.

---

## Quick-start

**3×3 (≈ 10 min video):** watch J Perm's beginner tutorial below and follow [chapter 2](docs/02-3x3-beginner.md) as your written reference.

[![Watch: J Perm — Learn How to Solve a Rubik's Cube in 10 Minutes (Beginner Tutorial)](https://img.youtube.com/vi/7Ron6MN45LY/hqdefault.jpg)](https://www.youtube.com/watch?v=7Ron6MN45LY&t=20s)

**5×5 (reduction + parity):** watch J Perm's 8-minute 5×5 tutorial below and follow [chapter 3](docs/03-5x5-reduction.md), then keep [chapter 5](docs/05-oll-parity.md) handy for the last edge.

[![Watch: J Perm — Learn How to Solve a 5x5 in 8 Minutes (Beginner Tutorial)](https://img.youtube.com/vi/d1I-jJlVwB4/hqdefault.jpg)](https://www.youtube.com/watch?v=d1I-jJlVwB4&t=0s)

---

## Video credits

All videos below are the work of their creators and are **linked, not rehosted**. Thumbnails are hot-linked from YouTube's image servers. Huge thanks to these cubers — go give them a like and subscribe.

| Creator | Video | Used for |
|---------|-------|----------|
| **J Perm** | [Learn How to Solve a Rubik's Cube in 10 Minutes (Beginner Tutorial)](https://www.youtube.com/watch?v=7Ron6MN45LY) | Chapter 2, every 3×3 step (timestamps below) |
| **J Perm** | [Beginner Method Rubik's Cube Example Solve](https://www.youtube.com/watch?v=DepFQpJ5KqU) | Chapter 2, watching a full beginner solve |
| **J Perm** | [Learn How to Solve a 5x5 in 8 Minutes (Beginner Tutorial)](https://www.youtube.com/watch?v=d1I-jJlVwB4) | Chapter 3, centres, edge pairing, parity |
| **J Perm** | [5x5 Beginner Method — Full Example Solve](https://www.youtube.com/watch?v=XrnMAf5R3oE) | Chapter 3, full 5×5 example |
| **M Cuberzz** | [4X4 and 5X5 Parity Tutorial (Made Easy in 3 mins)](https://www.youtube.com/watch?v=vBaYJ7a-Bb4) | Chapter 5, quick parity walkthrough |
| **Cuber Stu** | [4x4 & 5x5 Rubik's Cube OLL Parity Tutorial](https://www.youtube.com/watch?v=IvW1Ee9g2Nc) | Chapter 5, slow parity demonstration |
| **J Perm** | [Rubik's Cube: Easy 2-Look PLL Tutorial (Beginner CFOP)](https://www.youtube.com/watch?v=f_Yor-ydZjs) | Chapter 6, normal 3×3 PLL cases |

J Perm's 3×3 video chapters: `0:20` white cross · `1:44` first layer · `4:00` second layer · `5:45` top cross · `6:28` top cross side colours · `7:18` move the corners · `8:21` final step.
J Perm's 5×5 video chapters: `0:00` first centre bars · `1:24` last bar · `2:30` restore centres · `4:19` edge pairing · `5:04` lift into top layer · `6:26` parity algorithm.

---

## Repository layout

```
rubiks-cube-guide/
├── README.md                      ← you are here (hub, notation, video credits)
├── CONTRIBUTING.md                ← how to add a step, diagram, or video
├── LICENSE                        ← CC BY-SA 4.0 (text + diagrams)
├── docs/
│   ├── 01-cube-basics.md          ← pieces, colours, notation
│   ├── 02-3x3-beginner.md         ← 3×3 layer-by-layer in 7 steps
│   ├── 03-5x5-reduction.md        ← centres, edge pairing, 3×3 stage
│   ├── 04-parity-explained.md     ← why parity happens + decision flowchart
│   ├── 05-oll-parity.md           ← 5×5 edge parity: recognise + fix
│   ├── 06-pll-parity.md           ← 4×4 PLL parity, 5×5 “no PLL parity”, lookalikes
│   └── 07-cheatsheet.md           ← every algorithm + troubleshooting
├── assets/
│   └── diagrams/                  ← generated SVGs (rendered by GitHub)
├── scripts/
│   ├── cube_engine.py             ← dependency-free N×N cube simulator
│   ├── svg.py                     ← SVG renderer (nets, faces, isometric views)
│   ├── diagrams.py                ← diagram definitions + algorithm checks
│   ├── generate_diagrams.py       ← regenerate all SVGs
│   ├── verify_guide.py            ← check links, images, algorithms, docs
│   └── LICENSE                    ← MIT (scripts only)
└── .github/workflows/verify.yml   ← CI: regenerate + verify on every PR
```

## Editing diagrams or algorithms

```bash
# rebuild every SVG in assets/diagrams/ (verifies algorithms first)
python3 scripts/generate_diagrams.py

# full check: image links, regenerated output, algorithm strings in docs, video links
python3 scripts/verify_guide.py
```

Only the Python standard library is required. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

- Guide text and diagrams: **[Creative Commons Attribution-ShareAlike 4.0](LICENSE)** (CC BY-SA 4.0).
- Code in [`scripts/`](scripts/): **[MIT](scripts/LICENSE)**.
- Linked videos belong to their creators; thumbnail images are served by YouTube.
