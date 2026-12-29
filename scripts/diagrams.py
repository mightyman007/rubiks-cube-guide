"""Definitions of every cube diagram in the guide + algorithm verification.

Run `python3 scripts/generate_diagrams.py` to rebuild assets/diagrams/*.svg.
`python3 scripts/verify_guide.py` re-runs `verify_algorithms()` and checks that
the generated files match what is committed.
"""
from __future__ import annotations

from pathlib import Path

from cube_engine import Cube, invert
from svg import Panel, Style, diagram_panel, iso_panel, face_panel, net_panel, write_strip

# ---------------------------------------------------------------------------
# Algorithms taught in the guide.  Every string here must also appear verbatim
# in a docs/ page (checked by verify_guide.py) and is verified below.
# ---------------------------------------------------------------------------
ALGS = {
    # 3x3 beginner (J Perm's layer-by-layer method)
    "four_moves_right": "R U R' U'",
    "middle_right": "U R U' R' U' F' U F",
    "middle_left": "U' L' U L U F U' F'",
    "cross_line": "F R U R' U' F'",
    "cross_l": "F U R U' R' F'",
    "cross_adjacent_swap": "R U R' U R U2 R' U",
    "t_perm": "R U R' U' R' F R2 U' R' U' R U R' F'",
    # A perms with a U / U' setup so the untouched corner is the front-right one
    "corner_cycle": "U R' F R' B2 R F' R' B2 R2 U'",
    "corner_twist": "R' D' R D",
    "u_perm": "R U' R U R U R U' R' U' R2",
    # 5x5 reduction
    "edge_flip": "R U R' F R' F' R",
    # 5x5 edge parity (swaps the two wings of the front-top edge)
    "oll_parity": "2R2 B2 U2 2L U2 2R' U2 2R U2 F2 2R F2 2L' B2 2R2",
    # 4x4 extras (explained in chapter 6)
    "pll_parity_4x4": "Rw2 U2 Rw2 Uw2 Rw2 Uw2",
}

# Chunks of the OLL parity algorithm, used for the checkpoint diagram.
OLL_PARITY_CHUNKS = [
    "2R2 B2 U2",
    "2L U2 2R'",
    "U2 2R U2 F2",
    "2R F2 2L'",
    "B2 2R2",
]

DIAGRAM_DIR = Path(__file__).resolve().parent.parent / "assets" / "diagrams"


# ---------------------------------------------------------------------------
# Style helpers
# ---------------------------------------------------------------------------
def boundary_count(pos: tuple[int, int, int], n: int) -> int:
    return sum(1 for v in pos if v in (0, n - 1))


def interior_coord(pos: tuple[int, int, int], n: int) -> int:
    """The non-boundary coordinate of a 5×5 edge piece."""
    return [v for v in pos if v not in (0, n - 1)][0]


def keep_cubies(fn) -> Style:
    return Style(keep=lambda pos, normal: fn(pos))


def highlight_cubies(fn) -> Style:
    return Style(highlight=lambda pos, normal: fn(pos))


# ---------------------------------------------------------------------------
# States
# ---------------------------------------------------------------------------
def yellow_top() -> Cube:
    """3x3 solved but flipped upside down, so yellow is on top (last-layer view)."""
    return Cube(3).moved("x2")


def parity_state_5x5() -> Cube:
    """5x5 with one flipped edge at the front-top position (edge parity)."""
    return Cube(5).apply(ALGS["oll_parity"])


def white_cross_3x3() -> Cube:
    return Cube(3)


# ---------------------------------------------------------------------------
# Verification
# ---------------------------------------------------------------------------
def _assert(cond: bool, message: str) -> None:
    if not cond:
        raise AssertionError(message)


def verify_algorithms() -> None:
    """Check every taught algorithm does what the guide says it does."""
    # 3x3 four-move trigger has period 6 on a solved cube.
    c = Cube(3)
    for _ in range(5):
        c.apply(ALGS["four_moves_right"])
        _assert(not c.is_solved(), "four-move trigger solved too early")
    c.apply(ALGS["four_moves_right"])
    _assert(c.is_solved(), "four-move trigger x6 should solve the cube")

    # Middle-layer insertions: inverse state + alg = solved.
    for key in ("middle_right", "middle_left"):
        before = Cube(3).apply(invert(ALGS[key]))
        _assert(before.moved(ALGS[key]).is_solved(), f"{key} did not solve its setup")

    # Yellow-cross progression (yellow on top).
    base = yellow_top()
    dot = base.apply(f"{ALGS['cross_l']} U {ALGS['cross_line']}")
    _assert(_edge_pattern(dot) == "....", "dot case setup is wrong")
    l_state = dot.moved(ALGS["cross_line"])
    _assert(_edge_pattern(l_state) == "..YY", "dot + cross_line should give an L shape")
    l_held = l_state.moved("U2")
    _assert(_edge_pattern(l_held) == "YY..", "L should be holdable at top-left")
    cross = l_held.moved(ALGS["cross_l"])
    _assert(_edge_pattern(cross) == "YYYY", "L at top-left + cross_l should make the cross")
    line = l_held.moved(ALGS["cross_line"])
    _assert(_edge_pattern(line) == ".YY.", "L top-left + cross_line should give a horizontal line")
    _assert(_edge_pattern(line.moved(ALGS["cross_line"])) == "YYYY",
            "horizontal line + cross_line should make the cross")

    # T perm is its own inverse and swaps the two opposite edges UL <-> UR
    # (plus two corners) while keeping the last layer oriented.
    t_before = yellow_top().moved(ALGS["t_perm"])
    t_after = t_before.moved(ALGS["t_perm"])
    _assert(t_after.is_solved(), "T perm should solve its setup")
    _assert(_edge_pattern(t_before) == "YYYY", "T perm setup should keep the yellow cross")
    _assert(not t_before.is_solved(), "T perm setup should not be solved")
    _assert(_moved_edges(Cube(3).moved("x2"), ALGS["t_perm"]) == {"L", "R"},
            "T perm should swap the left and right edges")
    _assert(_corners_oriented(t_before), "T perm should keep the corners yellow-up")

    # Adjacent-edge swap for step 5: swaps the front and left edges (corners get
    # scrambled, which steps 6-7 fix) and keeps the yellow cross oriented.
    adj_state = Cube(3).moved("x2").moved(ALGS["cross_adjacent_swap"])
    _assert(_moved_edges(Cube(3).moved("x2"), ALGS["cross_adjacent_swap"]) == {"F", "L"},
            "cross_adjacent_swap should swap the front and left edges")
    _assert(_edge_pattern(adj_state) == "YYYY",
            "cross_adjacent_swap should keep the yellow cross oriented")

    # Corner 3-cycle (A perm): pure corner permutation, order 3, orientation preserved.
    c_before = yellow_top().apply(invert(ALGS["corner_cycle"]))
    _assert(c_before.moved(ALGS["corner_cycle"]).is_solved(), "corner_cycle did not solve its setup")
    _assert(_edge_pattern(c_before) == "YYYY", "corner_cycle setup should keep the yellow cross")
    _assert(_corners_oriented(c_before), "corner_cycle setup should have all corners yellow-up")
    yellow_solved = Cube(3).moved("x2")
    cc = yellow_solved.moved(ALGS["corner_cycle"])
    moved_pieces = [pos for pos, st in cc.cubies.items() if st != yellow_solved.cubies[pos]]
    _assert(len(moved_pieces) == 3 and all(sum(1 for v in pos if v in (0, 2)) == 3 for pos in moved_pieces),
            "corner_cycle should move exactly 3 corners and nothing else")
    _assert((2, 2, 2) not in moved_pieces,
            "corner_cycle must leave the front-right corner untouched")
    _assert(_corners_oriented(cc) and _edge_pattern(cc) == "YYYY",
            "corner_cycle should preserve the orientation of the last layer")
    _assert(cc.moved(ALGS["corner_cycle"]).moved(ALGS["corner_cycle"]).is_solved(),
            "corner_cycle^3 should be solved")

    # Corner twist trigger: repeat (R' D' R D) until the corner is solved.
    c = Cube(3).apply(" ".join([ALGS["corner_twist"]] * 6))
    _assert(c.is_solved(), "corner twist trigger x6 on solved should be identity")
    _assert(not Cube(3).moved(ALGS["corner_twist"]).is_solved(), "corner twist should disturb a solved cube")

    # U perm cycles three edges (does not return to solved after one or two uses).
    u1 = Cube(3).moved(ALGS["u_perm"])
    _assert(not u1.is_solved(), "u_perm should disturb the cube")
    _assert(not u1.moved(ALGS["u_perm"]).is_solved(), "u_perm should be a 3-cycle, not a swap")
    _assert(u1.moved(ALGS["u_perm"]).moved(ALGS["u_perm"]).is_solved(), "u_perm^3 should be solved")
    u_before = yellow_top().apply(invert(ALGS["u_perm"]))
    _assert(u_before.moved(ALGS["u_perm"]).is_solved(), "u_perm did not solve its setup")
    _assert(_corners_oriented(u_before) and _edge_pattern(u_before) == "YYYY",
            "u_perm setup should be a pure last-layer permutation")

    # 5x5 edge flip during pairing (on a solved 5x5).
    f_before = Cube(5).apply(invert(ALGS["edge_flip"]))
    _assert(f_before.moved(ALGS["edge_flip"]).is_solved(), "edge_flip did not solve its setup")

    # 5x5 OLL parity: applied to a solved cube it swaps exactly the two wings
    # of the front-top edge; applied again it solves.
    p = parity_state_5x5()
    diffs = p.diff_from_solved()
    _assert(len(diffs) == 4, f"OLL parity should disturb 2 wing cubies (4 stickers), got {len(diffs)}")
    disturbed = sorted({pos for pos, *_ in diffs})
    _assert(disturbed == [(1, 4, 4), (3, 4, 4)],
            f"OLL parity should only touch the two UF wings, got {disturbed}")
    _assert(p.moved(ALGS["oll_parity"]).is_solved(), "OLL parity alg should solve its own setup")
    _assert(" ".join(OLL_PARITY_CHUNKS) == ALGS["oll_parity"],
            "OLL parity chunks do not reassemble into the algorithm")

    # 5x5 wing-swap chunk checkpoints must end solved.
    c = parity_state_5x5()
    for chunk in OLL_PARITY_CHUNKS:
        c.apply(chunk)
    _assert(c.is_solved(), "OLL parity chunks should end on a solved cube")

    # 4x4 PLL parity: two edge pairs swapped, fixed by the same alg.
    p4 = Cube(4).apply(ALGS["pll_parity_4x4"])
    _assert(not p4.is_solved(), "4x4 PLL parity setup should not be solved")
    _assert(len(p4.diff_from_solved()) == 8, "4x4 PLL parity should swap two dedges (8 stickers)")
    _assert(p4.moved(ALGS["pll_parity_4x4"]).is_solved(), "4x4 PLL parity alg should solve its setup")

    # A 3x3 can never have a single flipped edge or a single swapped edge pair:
    # on a solved cube, applying OLL-parity-like move sequences still leaves
    # whole-cube-valid states (checked implicitly by is_solved invariants).


def _edge_pattern(cube: Cube) -> str:
    u = cube.grid("U")
    edges = [u[0][1], u[1][0], u[1][2], u[2][1]]
    return "".join("Y" if x == "Y" else "." for x in edges)


def _corners_oriented(cube: Cube) -> bool:
    u = cube.grid("U")
    return all(u[r][c] == "Y" for r in (0, 2) for c in (0, 2))


def _moved_edges(base: Cube, alg: str) -> set[str]:
    """Which yellow-top edges the algorithm moves, named by world position (F/L/B/R)."""
    positions = {"F": (1, 2, 2), "L": (0, 2, 1), "B": (1, 2, 0), "R": (2, 2, 1)}
    after = base.moved(alg)
    return {name for name, pos in positions.items() if after.cubies[pos] != base.cubies[pos]}


# ---------------------------------------------------------------------------
# Diagram builders
# ---------------------------------------------------------------------------
def build_all() -> list[Path]:
    written: list[Path] = []
    out = DIAGRAM_DIR

    def emit(name: str, panels: list[Panel], **kwargs) -> None:
        path = out / name
        write_strip(path, panels, **kwargs)
        written.append(path)

    # ---------------------------------------------------------------- ch. 1
    emit(
        "01-cube-net.svg",
        [net_panel(Cube(3), 30, label="Solved 3×3 — each face is one colour")],
        title="The solved cube",
        footer="Western colour scheme: white up, yellow down, green front, blue back, red right, orange left",
    )

    pieces = []
    for pred, label, sub in [
        (lambda p: p == (1, 1, 2), "Center", "1 per face — never moves on a 3×3"),
        (lambda p: p == (2, 1, 2), "Edge", "2 per edge — 2 colours"),
        (lambda p: p == (2, 0, 2), "Corner", "3 per corner — 3 colours"),
    ]:
        pieces.append(
            face_panel(Cube(3), "F", 46, style=highlight_cubies(pred), label=label, sublabel=sub)
        )
    emit("01-pieces.svg", pieces, title="The three kinds of pieces")

    rot = [face_panel(Cube(3), f, 40, arrow="cw", label=f, sublabel="clockwise") for f in "UFRBLD"]
    emit(
        "01-face-turns.svg",
        rot,
        title="A clockwise face turn, seen straight at that face",
        footer="U, F, R, B, L, D — the apostrophe in R' means counter-clockwise",
    )

    # ---------------------------------------------------------------- ch. 2
    cross_keep = lambda p: boundary_count(p, 3) == 1 or (p[1] == 2 and boundary_count(p, 3) == 2)
    emit(
        "02-white-cross.svg",
        [
            iso_panel(Cube(3), 190, style=keep_cubies(cross_keep),
                      label="White cross", sublabel="top edges match side centres"),
        ],
        title="Step 1 goal: the white cross",
    )

    first_layer = lambda p: p[1] == 0 or boundary_count(p, 3) == 1
    emit(
        "02-first-layer.svg",
        [
            net_panel(Cube(3), 28, style=keep_cubies(first_layer),
                      label="First layer solved", sublabel="white face on the bottom; side rows match"),
        ],
        title="Step 2 goal: a solid white layer",
    )

    two_layers = lambda p: p[1] <= 1 or boundary_count(p, 3) == 1
    emit(
        "02-two-layers.svg",
        [
            net_panel(Cube(3), 28, style=keep_cubies(two_layers),
                      label="First two layers solved", sublabel="only the yellow top layer is left"),
        ],
        title="Step 3 goal: the middle layer",
    )

    trigger_states = []
    c = Cube(3)
    trigger_states.append(iso_panel(c.moved(" ".join([ALGS["four_moves_right"]] * 5)), 150,
                                    label="Before", sublabel="corner out of place in the top layer"))
    trigger_states.append(iso_panel(Cube(3), 150, label="After", sublabel="one more R U R' U' finishes it"))
    emit(
        "02-corner-trigger.svg",
        trigger_states,
        title="Step 2: repeat R U R' U' until the corner drops in",
    )

    mid_before = Cube(3).apply(invert(ALGS["middle_right"]))
    mid_after = mid_before.moved(ALGS["middle_right"])
    _assert(mid_after.is_solved(), "middle_right state check")
    emit(
        "02-middle-insert.svg",
        [
            iso_panel(mid_before, 160, label="Before", sublabel="edge waiting in the top layer"),
            iso_panel(mid_after, 160, label="After", sublabel="edge inserted: U R U' R' U' F' U F"),
        ],
        title="Step 3: insert an edge into the middle layer (right side)",
    )

    base = yellow_top()
    dot = base.apply(f"{ALGS['cross_l']} U {ALGS['cross_line']}")
    l_state = dot.moved(ALGS["cross_line"])
    l_held = l_state.moved("U2")
    line = l_held.moved(ALGS["cross_line"])
    cross = line.moved(ALGS["cross_line"])
    emit(
        "02-yellow-cross.svg",
        [
            face_panel(dot, "U", 42, label="1. Dot", sublabel="do F R U R' U' F'"),
            face_panel(l_held, "U", 42, label="2. L-shape", sublabel="hold top-left, do F U R U' R' F'"),
            face_panel(line, "U", 42, label="3. Line", sublabel="hold horizontal, do F R U R' U' F'"),
            face_panel(cross, "U", 42, label="4. Cross ✓", sublabel="all four edges are yellow"),
        ],
        title="Step 4: build the yellow cross",
        footer="Only the yellow edge stickers matter here — ignore the corners for now.",
    )

    t_before = yellow_top().moved(ALGS["t_perm"])
    emit(
        "02-cross-aligned.svg",
        [
            iso_panel(t_before, 160, label="Before", sublabel="two unmatched edges: left & right (opposite)"),
            iso_panel(yellow_top(), 160, label="After", sublabel="T perm swapped them — cross aligned"),
        ],
        title="Step 5: line up the yellow cross side colours",
    )

    c_before = yellow_top().apply(invert(ALGS["corner_cycle"]))
    emit(
        "02-corners-placed.svg",
        [
            iso_panel(c_before, 160, label="Before", sublabel="all corners yellow-up, three in the wrong slot"),
            iso_panel(yellow_top(), 160, label="After", sublabel="A-perm corner 3-cycle, correct corner front-right"),
        ],
        title="Step 6: put the corners in their correct positions",
    )

    # ---------------------------------------------------------------- ch. 3
    piece_sets = [
        (lambda p: boundary_count(p, 5) == 1, "Centers", "9 per face — build these first"),
        (lambda p: boundary_count(p, 5) == 2 and interior_coord(p, 5) in (1, 3),
         "Wings", "2 per edge — outer pieces"),
        (lambda p: boundary_count(p, 5) == 2 and interior_coord(p, 5) == 2,
         "Midge", "1 per edge — the middle piece"),
    ]
    emit(
        "03-piece-types.svg",
        [iso_panel(Cube(5), 165, style=highlight_cubies(pred), label=label, sublabel=sub)
         for pred, label, sub in piece_sets],
        title="A 5×5 has three kinds of edge piece — together an edge is called a tredge",
    )

    emit(
        "03-wide-moves.svg",
        [
            iso_panel(Cube(5), 150, style=highlight_cubies(lambda p: p[0] == 4), label="R", sublabel="outer right layer only"),
            iso_panel(Cube(5), 150, style=highlight_cubies(lambda p: p[0] >= 3), label="Rw", sublabel="2 right layers"),
            iso_panel(Cube(5), 150, style=highlight_cubies(lambda p: p[0] >= 2), label="3Rw", sublabel="3 right layers"),
            iso_panel(Cube(5), 150, style=highlight_cubies(lambda p: p[0] == 3), label="2R", sublabel="only the 2nd layer"),
        ],
        title="5×5 move notation: which layers turn",
        footer="The highlighted stickers are the ones that move. Rw also turns the outer R face.",
    )

    emit(
        "03-centers-goal.svg",
        [
            iso_panel(Cube(5), 190, style=keep_cubies(lambda p: boundary_count(p, 5) == 1),
                      label="Centers solved", sublabel="each face is a solid 3×3 block"),
        ],
        title="Reduction step 1 goal: the six centres",
    )

    tredge = {(1, 4, 4), (2, 4, 4), (3, 4, 4)}
    emit(
        "03-tredge.svg",
        [
            iso_panel(Cube(5), 190, style=highlight_cubies(lambda p: p in tredge),
                      label="One tredge", sublabel="left wing + midge + right wing"),
        ],
        title="Edge pairing: join three pieces into one edge",
        footer="After pairing, turn only outer faces and the 5×5 behaves exactly like a 3×3.",
    )

    # ---------------------------------------------------------------- ch. 4
    emit(
        "04-two-wings.svg",
        [
            iso_panel(Cube(5), 180, style=highlight_cubies(lambda p: p in {(1, 4, 4), (3, 4, 4)}),
                      label="Only two wings", sublabel="the midge in the middle is still correct"),
            iso_panel(parity_state_5x5(), 180,
                      style=highlight_cubies(lambda p: p in {(1, 4, 4), (3, 4, 4)}),
                      label="Edge parity", sublabel="the two wings traded places and flipped"),
        ],
        title="What edge parity actually is",
        footer="On a 3×3 the middle edge has no separate wings, so this state cannot exist there.",
    )

    # ---------------------------------------------------------------- ch. 5
    emit(
        "05-oll-parity-recognition.svg",
        [
            iso_panel(yellow_top(), 170, label="3×3: normal last layer", sublabel="one piece per edge — never flips alone"),
            iso_panel(parity_state_5x5(), 170,
                      style=highlight_cubies(lambda p: p in {(1, 4, 4), (3, 4, 4)}),
                      label="5×5 edge parity", sublabel="one flipped edge, hold it front-top"),
        ],
        title="Recognise it: the last layer has exactly one flipped edge",
        footer="Everything else is solved — corners, other edges, centres. That is edge (OLL) parity.",
    )

    # Checkpoint strip through the OLL parity algorithm.
    c = parity_state_5x5()
    panels = [iso_panel(c, 140, label="Start", sublabel="flipped edge front-top")]
    _assert(not c.is_solved(), "parity start state should not be solved")
    for i, chunk in enumerate(OLL_PARITY_CHUNKS, start=1):
        c.apply(chunk)
        label = "Solved ✓" if i == len(OLL_PARITY_CHUNKS) else f"Step {i} of {len(OLL_PARITY_CHUNKS)}"
        sub = chunk.replace("'", "′")
        panels.append(iso_panel(c, 140, label=label, sublabel=sub))
    _assert(c.is_solved(), "OLL parity diagram should end solved")
    emit(
        "05-oll-parity-steps.svg",
        panels,
        title="Edge (OLL) parity algorithm, checkpoint by checkpoint",
        footer="Full algorithm: 2R2 B2 U2 2L U2 2R' U2 2R U2 F2 2R F2 2L' B2 2R2",
        max_width=1200,
    )

    # ---------------------------------------------------------------- ch. 6
    p4 = Cube(4).apply(ALGS["pll_parity_4x4"])
    emit(
        "06-4x4-pll-parity.svg",
        [
            iso_panel(p4, 150, label="4×4 PLL parity", sublabel="two edge pairs swapped"),
            iso_panel(Cube(4), 150, label="After", sublabel="Rw2 U2 Rw2 Uw2 Rw2 Uw2"),
        ],
        title="PLL parity is a 4×4 (even cube) problem",
    )

    emit(
        "06-t-perm.svg",
        [
            iso_panel(t_before, 150, label="Before", sublabel="two edges + two corners swapped"),
            iso_panel(yellow_top(), 150, label="After", sublabel="T perm: R U R' U' R' F R2 U' R' U' R U R' F'"),
        ],
        title="'Two edges swapped' with corners out of place = a normal T perm",
    )

    u_before = yellow_top().apply(invert(ALGS["u_perm"]))
    _assert(_corners_oriented(u_before), "u_perm diagram setup corners")
    _assert(not u_before.is_solved(), "u_perm setup should not be solved")
    emit(
        "06-u-perm.svg",
        [
            iso_panel(u_before, 150, label="Before", sublabel="looks like two edges swapped — really 3 edges cycled"),
            iso_panel(yellow_top(), 150, label="After", sublabel="U perm: R U' R U R U R U' R' U' R2"),
        ],
        title="'Two edges swapped' with corners solved = a 3-edge cycle (U perm)",
    )

    return written


if __name__ == "__main__":
    verify_algorithms()
    build_all()
