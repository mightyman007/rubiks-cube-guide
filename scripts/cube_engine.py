"""Minimal, dependency-free NxN cube simulator used to draw and verify diagrams.

Coordinate system (right-handed, integer cell coordinates 0..N-1):
    x -> right (R face at x = N-1)
    y -> up    (U face at y = N-1)
    z -> front (F face at z = N-1)

A cube is a dict of cubie positions to {normal: colour}.  Colours are single
letters with the standard Western scheme: W=up, Y=down, G=front, B=back,
R=right, O=left.

Move notation supported:
    Face moves:        U D L R F B       with ' (counter-clockwise) or 2
    Wide moves:        Rw Lw Uw Dw Fw Bw  (two layers), and kRw / kLw / ...
    Slice moves:       kR, kL, kU, kD, kF, kB  (only the k-th layer)
    Lowercase wide:    r l u d f b        (alias for Rw / Lw / ...)
    Whole-cube turns:  x y z              with ' or 2
"""
from __future__ import annotations

from collections import namedtuple

FACE_NORMALS = {
    "R": (1, 0, 0),
    "L": (-1, 0, 0),
    "U": (0, 1, 0),
    "D": (0, -1, 0),
    "F": (0, 0, 1),
    "B": (0, 0, -1),
}

SOLVED_COLOURS = {
    (1, 0, 0): "R",
    (-1, 0, 0): "O",
    (0, 1, 0): "W",
    (0, -1, 0): "Y",
    (0, 0, 1): "G",
    (0, 0, -1): "B",
}

# Clockwise quarter-turn maps, acting on the two coordinates that change.
# Each map is its own inverse when applied three times (i.e. for ' moves).
_ROTATIONS = {
    "R": lambda a, b: (b, -a),   # (y, z) -> (z, -y)
    "L": lambda a, b: (-b, a),   # (y, z) -> (-z, y)
    "U": lambda a, b: (-b, a),   # (x, z) -> (-z, x)
    "D": lambda a, b: (b, -a),   # (x, z) -> (z, -x)
    "F": lambda a, b: (b, -a),   # (x, y) -> (y, -x)
    "B": lambda a, b: (-b, a),   # (x, y) -> (-y, x)
}

# Which coordinate pair and order (a, b) each face's rotation map consumes.
_AXES = {
    "R": (1, 2),  # (y, z)
    "L": (1, 2),
    "U": (0, 2),  # (x, z)
    "D": (0, 2),
    "F": (0, 1),  # (x, y)
    "B": (0, 1),
}

# Whole-cube rotations behave like the matching face move on every layer.
_WHOLE = {"x": "R", "y": "U", "z": "F"}


class MoveError(ValueError):
    pass


class Cube:
    def __init__(self, n: int):
        if n < 2:
            raise ValueError("cube size must be >= 2")
        self.n = n
        self.cubies: dict[tuple[int, int, int], dict[tuple[int, int, int], str]] = {}
        hi = n - 1
        for x in range(n):
            for y in range(n):
                for z in range(n):
                    stickers = {}
                    if x == hi:
                        stickers[(1, 0, 0)] = "R"
                    if x == 0:
                        stickers[(-1, 0, 0)] = "O"
                    if y == hi:
                        stickers[(0, 1, 0)] = "W"
                    if y == 0:
                        stickers[(0, -1, 0)] = "Y"
                    if z == hi:
                        stickers[(0, 0, 1)] = "G"
                    if z == 0:
                        stickers[(0, 0, -1)] = "B"
                    self.cubies[(x, y, z)] = stickers

    # ---------------------------------------------------------------- helpers
    def copy(self) -> "Cube":
        c = Cube.__new__(Cube)
        c.n = self.n
        c.cubies = {pos: dict(st) for pos, st in self.cubies.items()}
        return c

    def apply(self, moves: str) -> "Cube":
        """Apply a space-separated move sequence in place and return self."""
        for token in moves.split():
            self._apply_token(token)
        return self

    def moved(self, moves: str) -> "Cube":
        return self.copy().apply(moves)

    def is_solved(self) -> bool:
        """True if every face is a single colour (ignoring whole-cube rotation)."""
        return all(len(set(row)) == 1 for face in "UDLRFB" for row in self.grid(face))

    def solved_stickers_ok(self) -> bool:
        return self.is_solved()

    # --------------------------------------------------------------- moves
    def _apply_token(self, token: str) -> None:
        if token in _WHOLE or (len(token) > 1 and token[0] in _WHOLE and token[1:] in ("'", "2")):
            face = _WHOLE[token[0]]
            turns = _suffix_turns(token[1:])
            self._rotate(face, None, wide=True, times=turns)
            return
        parsed = _parse_face_token(token)
        face, depth, wide, suffix = parsed
        self._rotate(face, depth, wide=wide, times=_suffix_turns(suffix))

    def _layers(self, face: str, depth: int, wide: bool) -> set[int]:
        n = self.n
        if face == "R":
            return set(range(n - depth, n)) if wide else {n - depth}
        if face == "L":
            return set(range(0, depth)) if wide else {depth - 1}
        if face == "U":
            return set(range(n - depth, n)) if wide else {n - depth}
        if face == "D":
            return set(range(0, depth)) if wide else {depth - 1}
        if face == "F":
            return set(range(n - depth, n)) if wide else {n - depth}
        if face == "B":
            return set(range(0, depth)) if wide else {depth - 1}
        raise MoveError(f"unknown face {face}")

    def _rotate(self, face: str, depth: int | None, wide: bool, times: int) -> None:
        times %= 4
        if times == 0:
            return
        n = self.n
        axis = "xyz".index({"R": "x", "L": "x", "U": "y", "D": "y", "F": "z", "B": "z"}[face])
        other = _AXES[face]
        rot = _ROTATIONS[face]

        if depth is None:  # whole-cube rotation
            layers = set(range(n))
            coord_index = axis
        else:
            layers = self._layers(face, depth, wide)
            coord_index = axis

        c = n - 1
        rotating = [(pos, self.cubies.pop(pos)) for pos in list(self.cubies) if pos[coord_index] in layers]
        for pos, stickers in rotating:
            p = pos
            for _ in range(times):
                a2 = 2 * p[other[0]] - c
                b2 = 2 * p[other[1]] - c
                na, nb = rot(a2, b2)
                q = list(p)
                q[other[0]] = (na + c) // 2
                q[other[1]] = (nb + c) // 2
                p = tuple(q)
            new_stickers = {}
            for normal, colour in stickers.items():
                nrm = normal
                for _ in range(times):
                    a2 = 2 * nrm[other[0]]
                    b2 = 2 * nrm[other[1]]
                    na, nb = rot(a2, b2)
                    q = list(nrm)
                    q[other[0]] = na // 2
                    q[other[1]] = nb // 2
                    nrm = tuple(q)
                new_stickers[nrm] = colour
            self.cubies[p] = new_stickers

    # --------------------------------------------------------------- reading
    def grid(self, face: str) -> list[list[str]]:
        """Return an NxN grid of colours as seen looking straight at `face`.

        Row 0 is the top of the face, column 0 is the left, for a viewer
        looking at that face with the standard solved orientation.
        """
        n = self.n
        out = [["?" for _ in range(n)] for _ in range(n)]
        for (x, y, z), stickers in self.cubies.items():
            if face == "U" and (0, 1, 0) in stickers:
                out[z][x] = stickers[(0, 1, 0)]
            elif face == "D" and (0, -1, 0) in stickers:
                out[n - 1 - z][x] = stickers[(0, -1, 0)]
            elif face == "F" and (0, 0, 1) in stickers:
                out[n - 1 - y][x] = stickers[(0, 0, 1)]
            elif face == "B" and (0, 0, -1) in stickers:
                out[n - 1 - y][n - 1 - x] = stickers[(0, 0, -1)]
            elif face == "R" and (1, 0, 0) in stickers:
                out[n - 1 - y][n - 1 - z] = stickers[(1, 0, 0)]
            elif face == "L" and (-1, 0, 0) in stickers:
                out[n - 1 - y][z] = stickers[(-1, 0, 0)]
        return out

    def diff_from_solved(self) -> list[tuple[tuple[int, int, int], tuple[int, int, int], str, str]]:
        """List of (position, normal, actual, expected) stickers off the solved cube."""
        solved = Cube(self.n)
        diffs = []
        for pos, stickers in self.cubies.items():
            for normal, colour in stickers.items():
                expected = solved.cubies[pos].get(normal)
                if expected != colour:
                    diffs.append((pos, normal, colour, expected))
        return diffs


# ---------------------------------------------------------------- parsing
def _suffix_turns(suffix: str) -> int:
    if suffix == "":
        return 1
    if suffix == "'":
        return 3
    if suffix == "2":
        return 2
    raise MoveError(f"bad move suffix {suffix!r}")


def _parse_face_token(token: str):
    """Return (face, depth, wide, suffix) for a face / wide / slice token."""
    if not token:
        raise MoveError("empty move")
    suffix = ""
    if token[-1] in ("'", "2"):
        suffix = token[-1]
        token = token[:-1]
    wide = False
    if token.endswith("w"):
        wide = True
        token = token[:-1]
    if not token:
        raise MoveError("bad move")
    face_letters = "UDLRFB"
    # Lowercase face letter -> wide move (r = Rw)
    if len(token) == 1 and token in "udlrfb":
        return token.upper(), 2, True, suffix
    if token[0] in face_letters and len(token) == 1:
        return token, 1, False, suffix
    depth_str, face = token[:-1], token[-1]
    if face not in face_letters or not depth_str.isdigit():
        raise MoveError(f"cannot parse move {token!r}")
    depth = int(depth_str)
    if depth < 1:
        raise MoveError("depth must be >= 1")
    if not wide and depth == 1:
        wide = False
    return face, depth, wide, suffix


def apply_alg(cube: Cube, alg: str) -> Cube:
    return cube.copy().apply(alg)


def invert(alg: str) -> str:
    """Return the move sequence that undoes `alg`."""
    out = []
    for token in reversed(alg.split()):
        if token.endswith("'"):
            out.append(token[:-1])
        elif token.endswith("2"):
            out.append(token)
        else:
            out.append(token + "'")
    return " ".join(out)
