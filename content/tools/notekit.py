"""Shared shapes for the concept figures of the notes (one place, so that a chapter's build_figures.py holds only its drawings).

Lines and text use currentColor; a few fixed colours keep their meaning in every figure:
BLUE = surfaces, paths, first quantity; RED = fields and forces, second quantity; GREEN = result; ORANGE = what to look at; PURPLE = extra.
Usage in a chapter: `from notekit import *`, then `save(OUT, "name", width, height, parts)`.
"""
import math
import os
import re

from svgkit import arrow_head, plot, svg, text  # noqa: F401

BLUE, RED, GREEN, PURPLE, ORANGE = "#2f6bff", "#e5484d", "#1f9d55", "#8e4ec6", "#d9822b"
INK = "currentColor"


def _d(dash):
    return f' stroke-dasharray="{dash if isinstance(dash, str) else "5 4"}"' if dash else ""


def line(x1, y1, x2, y2, color=INK, w=1.6, dash=False):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{w}"{_d(dash)}/>'


def circle(cx, cy, r, color=INK, w=1.6, dash=False, fill="none", op=1):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" stroke="{color}" fill="{fill}" fill-opacity="{op}" stroke-width="{w}"{_d(dash)}/>'


def ellipse(cx, cy, rx, ry, color=INK, w=1.6, dash=False, fill="none", op=1):
    return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" stroke="{color}" fill="{fill}" fill-opacity="{op}" stroke-width="{w}"{_d(dash)}/>'


def dot(x, y, color=INK, r=3.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


def rect(x, y, w, h, color=INK, sw=1.6, dash=False, fill="none", op=1, rx=0):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" stroke="{color}" fill="{fill}" fill-opacity="{op}" stroke-width="{sw}"{_d(dash)}/>'


def poly(pts, color=INK, w=1.6, dash=False, fill="none", op=1, close=False):
    tag = "polygon" if close else "polyline"
    return f'<{tag} points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" stroke="{color}" fill="{fill}" fill-opacity="{op}" stroke-width="{w}" stroke-linejoin="round"{_d(dash)}/>'


def curve(f, a, b, n=80, **k):
    return poly([f(a + (b - a) * i / n) for i in range(n + 1)], **k)


def arrow(x1, y1, x2, y2, color=INK, w=1.8, dash=False, head=8):
    ang = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - head * math.cos(ang), y2 - head * math.sin(ang)
    px, py = -math.sin(ang) * head * 0.45, math.cos(ang) * head * 0.45
    return (line(x1, y1, bx, by, color, w, dash) +
            f'<polygon points="{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{color}"/>')


def head(x, y, deg, color=INK, size=8):
    """An arrow head at (x, y) pointing to `deg` (0 = right, 90 = up)."""
    a = math.radians(deg)
    bx, by = x - size * math.cos(a), y + size * math.sin(a)
    px, py = math.sin(a) * size * 0.45, math.cos(a) * size * 0.45
    return f'<polygon points="{x:.1f},{y:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{color}"/>'


def both(x1, y1, x2, y2, color=INK, w=1.2):
    """A measure line with a head at both ends."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    return arrow(mx, my, x1, y1, color, w, head=6) + arrow(mx, my, x2, y2, color, w, head=6)


def _sub(s):
    """V_c or V_{ce} -> a real subscript."""
    parts = re.split(r"_(?:\{([^}]*)\}|(\w+))", s)
    out = parts[0]
    for a, b, rest in zip(parts[1::3], parts[2::3], parts[3::3]):
        out += f'<tspan dy="4" font-size="78%">{a or b}</tspan>' + (f'<tspan dy="-4">{rest}</tspan>' if rest else "")
    return out


def t(x, y, s, color=INK, size=13, anchor="middle", italic=False, bold=False):
    """A label. `_x` and `_{xy}` become subscripts."""
    s = _sub(str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" dominant-baseline="middle" fill="{color}"'
            f'{" font-style=" + chr(34) + "italic" + chr(34) if italic else ""}{" font-weight=" + chr(34) + "700" + chr(34) if bold else ""}>{s}</text>')


def lines(x, y, rows, color=INK, size=13, anchor="start", gap=19):
    return "".join(t(x, y + i * gap, r, color, size, anchor) for i, r in enumerate(rows))


def pol(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)


def arc(cx, cy, r, a1, a2, color=INK, w=1.4, dash=False, end=False, size=7):
    """An arc from a1 to a2 degrees (anticlockwise if a2 > a1); end=True puts an arrow head on it."""
    o = curve(lambda a: pol(cx, cy, r, a), a1, a2, 40, color=color, w=w, dash=dash)
    if end:
        x, y = pol(cx, cy, r, a2)
        o += head(x, y, a2 + (90 if a2 > a1 else -90), color, size)
    return o


def charge(x, y, sign, color=None, r=10):
    color = color or (RED if sign == "+" else BLUE)
    return dot(x, y, color, r) + t(x, y + 0.5, "+" if sign == "+" else "−", "white", r * 1.6, bold=True)


def box(x, y, w, h, label, color=INK, size=13, fill="none", op=0.12):
    rows = label if isinstance(label, (list, tuple)) else [label]
    y0 = y + h / 2 - (len(rows) - 1) * 8.5
    return rect(x, y, w, h, color, fill=fill if fill != "none" else color, op=op if fill == "none" else 1, rx=7) + "".join(t(x + w / 2, y0 + i * 17, r, INK, size) for i, r in enumerate(rows))


def zigzag(x1, y1, x2, y2, n=6, amp=6, color=INK, w=1.6):
    """A resistor drawn as a zig-zag, or a winding."""
    ln = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / ln, (y2 - y1) / ln
    pts = [(x1, y1)]
    for i in range(1, 2 * n):
        s = amp if i % 2 else -amp
        pts.append((x1 + (x2 - x1) * i / (2 * n) - uy * s, y1 + (y2 - y1) * i / (2 * n) + ux * s))
    return poly(pts + [(x2, y2)], color, w)


def into(x, y, color=INK, r=9):
    """Current or field going into the page."""
    k = r * 0.65
    return circle(x, y, r, color) + line(x - k, y - k, x + k, y + k, color) + line(x - k, y + k, x + k, y - k, color)


def outof(x, y, color=INK, r=9):
    """Current or field coming out of the page."""
    return circle(x, y, r, color) + dot(x, y, color, 3)


def axes(x0, y0, w, h, xl="", yl="", down=0):
    """Graph axes with the origin at (x0, y0); w to the right, h up, `down` below."""
    return (arrow(x0, y0, x0 + w, y0, w=1.3, head=7) + arrow(x0, y0 + down, x0, y0 - h, w=1.3, head=7) +
            t(x0 + w + 6, y0, xl, anchor="start", italic=True) + t(x0 + 8, y0 - h + 2, yl, anchor="start", italic=True))


def save(out, name, w, h, parts):
    with open(os.path.join(out, name + ".svg"), "w") as f:
        f.write(svg(w, h, "\n".join(parts)))


# ---- logic gates (body about 44 wide, 36 high; (x, y) = left middle of the body) ----

def path(d, color=INK, w=1.8, fill="none", op=1):
    return f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="{fill}" fill-opacity="{op}" stroke-linejoin="round"/>'


def gate(kind, x, y, n=2, color=INK, lead=16, label=None, inv=()):
    """AND OR NOT NAND NOR XOR XNOR BUF at (x, y). Returns (svg, [input points], output point). inv = inputs with a bubble."""
    h, o = 18, []
    bub = kind in ("NAND", "NOR", "XNOR", "NOT")
    base = {"NAND": "AND", "NOR": "OR", "XNOR": "XOR"}.get(kind, kind)
    if base == "AND":
        o.append(path(f"M{x} {y - h} h22 a{h} {h} 0 0 1 0 {2 * h} h-22 z", color))
        tip, dx = x + 40, 0
    elif base in ("OR", "XOR"):
        o.append(path(f"M{x} {y - h} q26 0 44 {h} q-18 {h} -44 {h} q10 {-h} 0 {-2 * h} z", color))
        if base == "XOR":
            o.append(path(f"M{x - 6} {y - h} q10 {h} 0 {2 * h}", color))
        tip, dx = x + 44, 4
    else:
        o.append(path(f"M{x} {y - 13} L{x + 24} {y} L{x} {y + 13} z", color))
        tip, dx, n = x + 24, 0, 1
    if bub:
        o.append(circle(tip + 4, y, 4, color, 1.8))
        tip += 8
    ins = []
    ys = [y] if n == 1 else [y - 10 + 20 * i / (n - 1) for i in range(n)]
    for i, yy in enumerate(ys):
        a = x + dx - (6 if base == "XOR" else 0) + (1 if n == 3 and i == 1 and dx else 0)
        if i in inv:
            o.append(circle(a - 4, yy, 4, color, 1.8))
            a -= 8
        o.append(line(x - lead, yy, a, yy))
        ins.append((x - lead, yy))
    o.append(line(tip, y, tip + lead, y))
    if label:
        o.append(t(x + 19, y + 0.5, label, size=11))
    return "".join(o), ins, (tip + lead, y)


def wire(*pts, color=INK, w=1.6, dots=()):
    """A wire through the points; between two points that differ in both x and y it goes horizontal, vertical, horizontal."""
    p = [pts[0]]
    for a, b in zip(pts, pts[1:]):
        if a[0] != b[0] and a[1] != b[1]:
            m = (a[0] + b[0]) / 2
            p += [(m, a[1]), (m, b[1])]
        p.append(b)
    return poly(p, color, w) + "".join(dot(*d, color, 3) for d in dots)


def pulse(x0, y0, h, steps, x1, color=INK, w=2):
    """A digital wave: steps = [(x, level), ...] from x0 to x1; level 1 is h above y0."""
    pts, lev = [], None
    for x, v in steps:
        if lev is not None:
            pts.append((x, y0 - h * lev))
        pts.append((x, y0 - h * v))
        lev = v
    return poly(pts + [(x1, y0 - h * lev)], color, w)


def kmap(x0, y0, cells, rows=("00", "01", "11", "10"), cols=("00", "01", "11", "10"), name="AB \\ CD", c=44, size=15, colors=None):
    """A K-map; cells = list of rows of labels. Returns svg; a cell's middle is at x0 + (k + .5)c, y0 + (r + .5)c."""
    o = [line(x0, y0 + r * c, x0 + len(cols) * c, y0 + r * c, w=1.3) for r in range(len(rows) + 1)]
    o += [line(x0 + k * c, y0, x0 + k * c, y0 + len(rows) * c, w=1.3) for k in range(len(cols) + 1)]
    o += [t(x0 + (k + .5) * c, y0 - 11, g) for k, g in enumerate(cols)] + [t(x0 - 16, y0 + (r + .5) * c, g) for r, g in enumerate(rows)]
    o.append(t(x0 - 20, y0 - 26, name, size=12))
    for r, row in enumerate(cells):
        for k, v in enumerate(row):
            o.append(t(x0 + (k + .5) * c, y0 + (r + .5) * c, v, (colors or {}).get((r, k), "#8b8b99" if str(v) == "0" else INK), size, bold=str(v) == "1"))
    return "".join(o)


def group(x0, y0, r, k, nr, nk, color, c=44, pad=5):
    """A ring round nr x nk boxes of a K-map, from row r and column k."""
    return rect(x0 + k * c + pad, y0 + r * c + pad, nk * c - 2 * pad, nr * c - 2 * pad, color, 2.4, rx=12)
