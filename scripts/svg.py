"""Tiny SVG renderer for cube diagrams (flat faces, nets, isometric views).

Everything is stdlib-only and deterministic so `verify_guide.py` can regenerate
diagrams and diff them.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from html import escape
from pathlib import Path

from cube_engine import Cube

# Dark-theme palette matching the explaining-with-diagrams template.
PALETTE = {
    "W": "#f1f5f9",
    "Y": "#fde047",
    "G": "#22c55e",
    "B": "#3b82f6",
    "R": "#ef4444",
    "O": "#fb923c",
    "?": "#64748b",
}
GREY = "#1e293b"
GREY_STROKE = "#334155"
INK = "#e2e8f0"
MUTED = "#94a3b8"
HIGHLIGHT = "#fbbf24"
STICKER_STROKE = "#0b1220"
FACE_STROKE = "#334155"
DIAGRAM_BG = "#0f172a"
FONT = "system-ui, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"

COS30 = math.cos(math.radians(30))
SIN30 = 0.5

_ISO_FACES = {
    "U": {
        "origin": lambda n: (0, n, 0),
        "u": lambda n: (n, 0, 0),
        "v": lambda n: (0, 0, n),
    },
    "F": {
        "origin": lambda n: (0, n, n),
        "u": lambda n: (n, 0, 0),
        "v": lambda n: (0, -n, 0),
    },
    "R": {
        "origin": lambda n: (n, n, n),
        "u": lambda n: (0, 0, -n),
        "v": lambda n: (0, -n, 0),
    },
    "B": {
        "origin": lambda n: (n, n, 0),
        "u": lambda n: (-n, 0, 0),
        "v": lambda n: (0, -n, 0),
    },
    "L": {
        "origin": lambda n: (0, n, 0),
        "u": lambda n: (0, 0, n),
        "v": lambda n: (0, -n, 0),
    },
    "D": {
        "origin": lambda n: (n, 0, n),
        "u": lambda n: (-n, 0, 0),
        "v": lambda n: (0, 0, -n),
    },
}


def sticker_pos(face: str, r: int, c: int, n: int) -> tuple[int, int, int]:
    """3D cubie position for face-grid cell (r, c) of an NxN cube."""
    if face == "U":
        return (c, n - 1, r)
    if face == "D":
        return (c, 0, n - 1 - r)
    if face == "F":
        return (c, n - 1 - r, n - 1)
    if face == "B":
        return (n - 1 - c, n - 1 - r, 0)
    if face == "R":
        return (n - 1, n - 1 - r, n - 1 - c)
    if face == "L":
        return (0, n - 1 - r, c)
    raise ValueError(face)


def _normal(face: str) -> tuple[int, int, int]:
    return {
        "U": (0, 1, 0),
        "D": (0, -1, 0),
        "F": (0, 0, 1),
        "B": (0, 0, -1),
        "R": (1, 0, 0),
        "L": (-1, 0, 0),
    }[face]


def _fmt(v: float) -> str:
    return f"{v:.2f}".rstrip("0").rstrip(".")


@dataclass
class Panel:
    svg: str
    width: float
    height: float
    label: str = ""
    sublabel: str = ""
    width_with_label: float = 0.0

    def __post_init__(self) -> None:
        if not self.width_with_label:
            text_w = max(_text_width(self.label, 15), _text_width(self.sublabel, 12.5))
            self.width_with_label = max(self.width, text_w + 12)


def _text_width(text: str, size: float) -> float:
    if not text:
        return 0.0
    return len(text) * size * 0.56


def _label_block(panel: Panel, cx: float, y: float) -> str:
    out = []
    if panel.label:
        out.append(
            f'<text x="{_fmt(cx)}" y="{_fmt(y)}" text-anchor="middle" font-family="{FONT}" '
            f'font-size="15" font-weight="600" fill="{INK}">{escape(panel.label)}</text>'
        )
    if panel.sublabel:
        out.append(
            f'<text x="{_fmt(cx)}" y="{_fmt(y + 19)}" text-anchor="middle" font-family="{FONT}" '
            f'font-size="12.5" fill="{MUTED}">{escape(panel.sublabel)}</text>'
        )
    return "".join(out)


def rect(x: float, y: float, w: float, h: float, fill: str, stroke: str = INK,
         stroke_width: float = 1.2, rx: float = 2.5, opacity: float | None = None,
         extra: str = "") -> str:
    op = f' opacity="{opacity}"' if opacity is not None else ""
    return (
        f'<rect x="{_fmt(x)}" y="{_fmt(y)}" width="{_fmt(w)}" height="{_fmt(h)}" rx="{rx}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{stroke_width}"{op} {extra}/>'
    )


def poly(points: list[tuple[float, float]], fill: str, stroke: str = INK,
         stroke_width: float = 1.2, stroke_linejoin: str = "round",
         opacity: float | None = None, extra: str = "") -> str:
    pts = " ".join(f"{_fmt(x)},{_fmt(y)}" for x, y in points)
    op = f' opacity="{opacity}"' if opacity is not None else ""
    return (
        f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" '
        f'stroke-width="{stroke_width}" stroke-linejoin="{stroke_linejoin}"{op} {extra}/>'
    )


# ------------------------------------------------------------------ panels
@dataclass
class Style:
    """How to paint a sticker: keep=False greys it out, highlight=True outlines it."""

    keep: object = None      # callable(pos, normal) -> bool, or None for all
    highlight: object = None  # callable(pos, normal) -> bool, or None for none


def _sticker_style(style: Style | None, pos, normal, colour) -> tuple[str, str, float, str]:
    keep = True
    hl = False
    if style is not None:
        if style.keep is not None:
            keep = bool(style.keep(pos, normal))
        if style.highlight is not None:
            hl = bool(style.highlight(pos, normal))
    if not keep:
        return GREY, GREY_STROKE, 1.0, "0.9"
    fill = PALETTE.get(colour, "#94a3b8")
    if hl:
        return fill, HIGHLIGHT, 3.2, "1"
    return fill, STICKER_STROKE, 1.1, "1"


def iso_panel(
    cube: Cube,
    cube_px: float = 170,
    *,
    faces: str = "UFR",
    style: Style | None = None,
    label: str = "",
    sublabel: str = "",
    pad: float = 8,
) -> Panel:
    """Isometric view showing the given faces (only U, F, R are drawable directly)."""
    n = cube.n
    for ch in faces:
        if ch not in ("U", "F", "R"):
            raise ValueError("iso_panel can draw U, F and R faces; rotate the cube for other views")
    k = cube_px / (2 * n)
    width = 2 * n * COS30 * k
    height = 2 * n * k
    w = width + 2 * pad
    h = height + 2 * pad

    def project(p: tuple[float, float, float]) -> tuple[float, float]:
        x, y, z = p
        px = (x - z) * COS30 * k + w / 2
        py = (x + z) * SIN30 * k - y * k + n * k + pad
        return px, py

    parts: list[str] = []
    for face in faces:
        geo = _ISO_FACES[face]
        origin = geo["origin"](n)
        u = geo["u"](n)
        v = geo["v"](n)
        grad = cube.grid(face)
        normal = _normal(face)
        inset = 0.055
        for r in range(n):
            for c in range(n):
                def point(fr: float, fc: float) -> tuple[float, float, float]:
                    return (
                        origin[0] + fr * u[0] + fc * v[0],
                        origin[1] + fr * u[1] + fc * v[1],
                        origin[2] + fr * u[2] + fc * v[2],
                    )

                base = point(c / n, r / n)
                du = (u[0] / n, u[1] / n, u[2] / n)
                dv = (v[0] / n, v[1] / n, v[2] / n)
                a = (base[0] + inset * du[0] + inset * dv[0],
                     base[1] + inset * du[1] + inset * dv[1],
                     base[2] + inset * du[2] + inset * dv[2])
                b = (a[0] + (1 - 2 * inset) * du[0], a[1] + (1 - 2 * inset) * du[1], a[2] + (1 - 2 * inset) * du[2])
                d = (a[0] + (1 - 2 * inset) * dv[0], a[1] + (1 - 2 * inset) * dv[1], a[2] + (1 - 2 * inset) * dv[2])
                cpt = (b[0] + (1 - 2 * inset) * dv[0], b[1] + (1 - 2 * inset) * dv[1], b[2] + (1 - 2 * inset) * dv[2])
                pos = sticker_pos(face, r, c, n)
                col = grad[r][c]
                fill, stroke, sw, op = _sticker_style(style, pos, normal, col)
                quad = [project(a), project(b), project(cpt), project(d)]
                parts.append(poly(quad, fill, stroke, sw, opacity=None if op == "1" else float(op)))

    # subtle face edge outline for depth
    for face in faces:
        geo = _ISO_FACES[face]
        origin = geo["origin"](n)
        u = geo["u"](n)
        v = geo["v"](n)
        corners = [origin,
                   (origin[0] + u[0], origin[1] + u[1], origin[2] + u[2]),
                   (origin[0] + u[0] + v[0], origin[1] + u[1] + v[1], origin[2] + u[2] + v[2]),
                   (origin[0] + v[0], origin[1] + v[1], origin[2] + v[2])]
        pts = [project(p) for p in corners]
        d = "M " + " L ".join(f"{_fmt(x)} {_fmt(y)}" for x, y in pts) + " Z"
        parts.append(f'<path d="{d}" fill="none" stroke="{FACE_STROKE}" stroke-width="1.8" stroke-linejoin="round"/>')

    svg = f'<g>{"".join(parts)}{_label_block(Panel("", w, h, label, sublabel), w / 2, h + 20)}</g>'
    return Panel(svg, w, h + _label_height(label, sublabel), label, sublabel)


def _label_height(label: str, sublabel: str) -> float:
    if sublabel:
        return 46
    if label:
        return 28
    return 0


def _arrow_defs() -> str:
    return (
        f'<defs><marker id="ah" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" '
        f'markerHeight="6" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" '
        f'fill="{INK}"/></marker></defs>'
    )


def face_panel(
    cube: Cube,
    face: str,
    cell: float = 34,
    *,
    show_label: bool = True,
    style: Style | None = None,
    label: str = "",
    sublabel: str = "",
    arrow: str | None = None,  # "cw" or "ccw"
    pad: float = 8,
) -> Panel:
    n = cube.n
    grid = cube.grid(face)
    normal = _normal(face)
    gap = 3.5
    label_h = 20 if show_label else 0
    w = n * cell + 2 * pad
    h = n * cell + 2 * pad + label_h
    parts: list[str] = []
    if show_label:
        parts.append(
            f'<text x="{_fmt(pad)}" y="{_fmt(pad + 13)}" font-family="{FONT}" font-size="13" '
            f'font-weight="700" fill="{INK}">{escape(face)}</text>'
        )
    top = pad + label_h
    for r in range(n):
        for c in range(n):
            pos = sticker_pos(face, r, c, n)
            col = grid[r][c]
            fill, stroke, sw, op = _sticker_style(style, pos, normal, col)
            x = pad + c * cell + gap / 2
            y = top + r * cell + gap / 2
            parts.append(rect(x, y, cell - gap, cell - gap, fill, stroke, sw,
                              rx=cell * 0.1, opacity=None if op == "1" else float(op)))
    if arrow:
        cx = w / 2
        cy = top + n * cell / 2
        rad = n * cell * 0.29
        if arrow == "cw":
            # arc sweeping clockwise on screen from the left over the top
            x1, y1 = cx - rad * 0.9, cy + rad * 0.35
            x2, y2 = cx + rad * 0.9, cy + rad * 0.35
            d = f"M {_fmt(x1)} {_fmt(y1)} A {_fmt(rad)} {_fmt(rad)} 0 1 1 {_fmt(x2)} {_fmt(y2)}"
        else:
            x1, y1 = cx + rad * 0.9, cy - rad * 0.35
            x2, y2 = cx - rad * 0.9, cy - rad * 0.35
            d = f"M {_fmt(x1)} {_fmt(y1)} A {_fmt(rad)} {_fmt(rad)} 0 1 0 {_fmt(x2)} {_fmt(y2)}"
        parts.append(
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="3.4" '
            f'stroke-linecap="round" marker-end="url(#ah)"/>'
        )
    svg = f'<g>{"".join(parts)}{_label_block(Panel("", w, h, label, sublabel), w / 2, h + 20)}</g>'
    return Panel(svg, w, h + _label_height(label, sublabel), label, sublabel)


def net_panel(
    cube: Cube,
    cell: float = 26,
    *,
    style: Style | None = None,
    label: str = "",
    sublabel: str = "",
    face_labels: bool = True,
    pad: float = 10,
) -> Panel:
    """Unfolded cube net: U above F, with L F R B in a row and D below."""
    n = cube.n
    gap = 3.0
    layout = {
        "U": (1, 0),
        "L": (0, 1),
        "F": (1, 1),
        "R": (2, 1),
        "B": (3, 1),
        "D": (1, 2),
    }
    w = 4 * n * cell + 2 * pad
    h = 3 * n * cell + 2 * pad
    parts: list[str] = []
    for face, (fx, fy) in layout.items():
        grid = cube.grid(face)
        normal = _normal(face)
        ox = pad + fx * n * cell
        oy = pad + fy * n * cell
        if face_labels:
            parts.append(
                f'<text x="{_fmt(ox + 4)}" y="{_fmt(oy + 12)}" font-family="{FONT}" '
                f'font-size="10.5" font-weight="700" fill="{MUTED}">{face}</text>'
            )
        for r in range(n):
            for c in range(n):
                pos = sticker_pos(face, r, c, n)
                col = grid[r][c]
                fill, stroke, sw, op = _sticker_style(style, pos, normal, col)
                x = ox + c * cell + gap / 2
                y = oy + r * cell + gap / 2
                parts.append(rect(x, y, cell - gap, cell - gap, fill, stroke, sw,
                                  rx=cell * 0.1, opacity=None if op == "1" else float(op)))
    svg = f'<g>{"".join(parts)}{_label_block(Panel("", w, h, label, sublabel), w / 2, h + 20)}</g>'
    return Panel(svg, w, h + _label_height(label, sublabel), label, sublabel)


def diagram_panel(
    cube: Cube,
    *,
    view: str = "iso",
    face: str = "U",
    cube_px: float = 170,
    cell: float = 34,
    faces: str = "UFR",
    style: Style | None = None,
    label: str = "",
    sublabel: str = "",
    arrow: str | None = None,
    show_face_label: bool = True,
) -> Panel:
    if view == "iso":
        return iso_panel(cube, cube_px, faces=faces, style=style, label=label, sublabel=sublabel)
    if view == "face":
        return face_panel(cube, face, cell, style=style, label=label, sublabel=sublabel,
                          arrow=arrow, show_label=show_face_label)
    if view == "net":
        return net_panel(cube, cell, style=style, label=label, sublabel=sublabel)
    raise ValueError(view)


def write_strip(
    path: str | Path,
    panels: list[Panel],
    *,
    title: str = "",
    footer: str = "",
    max_width: float = 1400,
    gap: float = 34,
    background: str = DIAGRAM_BG,
    aria_label: str = "",
) -> None:
    """Lay panels out left-to-right, wrapping into rows, with arrows between them."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    margin = 24
    top = margin + (34 if title else 0)

    # greedy wrap
    rows: list[list[Panel]] = [[]]
    row_w = 0.0
    for p in panels:
        pw = p.width_with_label
        add = pw if not rows[-1] else pw + gap
        if rows[-1] and row_w + add > max_width - 2 * margin:
            rows.append([p])
            row_w = pw
        else:
            rows[-1].append(p)
            row_w += add
    row_widths = [sum(p.width_with_label for p in r) + gap * (len(r) - 1) for r in rows]
    content_w = max(row_widths) if row_widths else 0
    text_w = max(_text_width(title, 19), _text_width(footer, 12.5))
    width = max(content_w + 2 * margin, text_w + 2 * margin, 200)

    parts: list[str] = [_arrow_defs()]
    y = top
    for row, rw in zip(rows, row_widths):
        row_h = max(p.height for p in row)
        x = (width - rw) / 2
        for i, p in enumerate(row):
            cx = x + p.width_with_label / 2
            px = cx - p.width / 2
            parts.append(
                f'<g transform="translate({_fmt(px)},{_fmt(y)})">{p.svg}</g>'
            )
            x += p.width_with_label
            if i < len(row) - 1:
                ax1 = x + 6
                ax2 = x + gap - 6
                ay = y + (row_h - _label_height(p.label, p.sublabel)) / 2
                parts.append(
                    f'<line x1="{_fmt(ax1)}" y1="{_fmt(ay)}" x2="{_fmt(ax2)}" y2="{_fmt(ay)}" '
                    f'stroke="{MUTED}" stroke-width="2.4" stroke-linecap="round" marker-end="url(#ah)"/>'
                )
                x += gap
        y += row_h + 30

    if title:
        parts.insert(
            1,
            f'<text x="{_fmt(width / 2)}" y="{margin + 8}" text-anchor="middle" font-family="{FONT}" '
            f'font-size="19" font-weight="700" fill="{INK}">{escape(title)}</text>',
        )
    if footer:
        y += 4
        parts.append(
            f'<text x="{_fmt(width / 2)}" y="{_fmt(y)}" text-anchor="middle" font-family="{FONT}" '
            f'font-size="12.5" fill="{MUTED}">{escape(footer)}</text>'
        )
        y += 20
    height = y + margin - 14

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {_fmt(width)} {_fmt(height)}" '
        f'width="{_fmt(width)}" height="{_fmt(height)}" role="img" '
        f'aria-label="{escape(aria_label or title or footer or "Rubik\'s cube diagram")}">'
        f'<rect width="100%" height="100%" fill="{background}"/>'
        f'{"".join(parts)}</svg>\n'
    )
    path.write_text(svg, encoding="utf-8")
