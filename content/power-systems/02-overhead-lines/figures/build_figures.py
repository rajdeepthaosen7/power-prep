"""Figures for Power Systems, Chapter 2 (overhead lines, insulators and corona).
Run: python3 build_figures.py   (writes the .svg files next to this script)
Hand-made SVG with svgkit helpers.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import arrow_head, svg, text  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))
W = 'stroke="currentColor" stroke-width="1.4"'


def save(name, content):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(content)


def line(x1, y1, x2, y2, dashed=False):
    da = ' stroke-dasharray="5 3"' if dashed else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {W}{da}/>'


def dim_v(x, y1, y2, label, side=1):
    """vertical dimension arrow between y1 and y2 at x, label to the right (side=1) or left."""
    return "\n".join([line(x, y1, x, y2), arrow_head(x, y1, "up"), arrow_head(x, y2, "down"),
                      text(x + 8 * side, (y1 + y2) / 2, label, size=13, anchor="start" if side > 0 else "end",
                           italic=True)])


def dim_h(x1, x2, y, label):
    return "\n".join([line(x1, y, x2, y), arrow_head(x1, y, "left"), arrow_head(x2, y, "right"),
                      text((x1 + x2) / 2, y + 13, label, size=13, italic=True)])


def cap_v(x, y, gap=6, plate=22):
    """vertical capacitor: plates horizontal, centred at (x, y)."""
    return "\n".join([f'<line x1="{x - plate / 2}" y1="{y - gap / 2}" x2="{x + plate / 2}" y2="{y - gap / 2}" stroke="currentColor" stroke-width="2.2"/>',
                      f'<line x1="{x - plate / 2}" y1="{y + gap / 2}" x2="{x + plate / 2}" y2="{y + gap / 2}" stroke="currentColor" stroke-width="2.2"/>'])


def cap_h(x, y, gap=6, plate=20):
    """horizontal capacitor: plates vertical, centred at (x, y)."""
    return "\n".join([f'<line x1="{x - gap / 2}" y1="{y - plate / 2}" x2="{x - gap / 2}" y2="{y + plate / 2}" stroke="currentColor" stroke-width="2.2"/>',
                      f'<line x1="{x + gap / 2}" y1="{y - plate / 2}" x2="{x + gap / 2}" y2="{y + plate / 2}" stroke="currentColor" stroke-width="2.2"/>'])


# ---------- sag between two supports at the same level ----------
g = []
xa, xb, ytop, S = 50, 330, 40, 70
g.append(line(xa, ytop - 10, xa, 200))
g.append(line(xb, ytop - 10, xb, 200))
g.append(line(30, 200, 350, 200))
pts = []
for k in range(41):
    x = xa + (xb - xa) * k / 40
    u = (x - (xa + xb) / 2) / ((xb - xa) / 2)
    pts.append(f"{x:.1f},{ytop + S * (1 - u * u):.1f}")
g.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="currentColor" stroke-width="2"/>')
g.append(line(xa, ytop, xb, ytop, dashed=True))
xm = (xa + xb) / 2
g.append(dim_v(xm + 30, ytop, ytop + S, "S (sag)"))
g.append(f'<circle cx="{xm}" cy="{ytop + S}" r="3" fill="currentColor"/>')
g.append(text(xm, ytop + S + 14, "O (lowest point)", size=12))
g.append(dim_h(xa, xb, 222, "l (span)"))
g.append(text(xa - 6, ytop - 18, "A", size=13, anchor="end"))
g.append(text(xb + 6, ytop - 18, "B", size=13, anchor="start"))
g.append(line(xm, ytop + S, xb + 14, ytop + S, dashed=True))
g.append(dim_v(xb + 14, ytop + S, 200, "ground clearance"))
save("c-ps2-sag", svg(470, 240, *g))

# ---------- equivalent circuit of a 3-disc string ----------
g = []
tower_x, sx = 40, 200
y0 = 30                      # cross-arm
ys = [30, 110, 190, 270]     # top of unit 1, link 1, link 2, conductor
g.append(line(20, y0, sx, y0))
g.append(line(tower_x, y0, tower_x, 300))
g.append(text(tower_x + 6, 296, "tower", size=12, anchor="start", italic=True))
g.append(text((20 + sx) / 2, y0 - 12, "cross-arm (earthed)", size=12))
for k in range(3):
    ya, yb = ys[k], ys[k + 1]
    ym = (ya + yb) / 2
    g.append(line(sx, ya, sx, ym - 3))
    g.append(line(sx, ym + 3, sx, yb))
    g.append(cap_v(sx, ym))
    g.append(text(sx + 18, ym, "C", size=13, anchor="start", italic=True))
    g.append(dim_v(sx + 70, ya + 4, yb - 4, f"V{k + 1}"))
for k in (1, 2):
    y = ys[k]
    g.append(f'<circle cx="{sx}" cy="{y}" r="3" fill="currentColor"/>')
    g.append(line(tower_x, y, sx - 60 - 3, y))
    g.append(line(sx - 60 + 3, y, sx, y))
    g.append(cap_h(sx - 60, y))
    g.append(text(sx - 60, y - 16, "mC", size=13, italic=True))
g.append(f'<circle cx="{sx}" cy="{ys[3]}" r="5" fill="none" {W}/>')
g.append(text(sx, ys[3] + 18, "line conductor", size=12))
g.append(text(sx + 110, 140, "V = V1 + V2 + V3", size=13, anchor="start"))
g.append(text(sx + 110, 162, "V3, next to the line,", size=12, anchor="start"))
g.append(text(sx + 110, 180, "is the largest", size=12, anchor="start"))
save("c-ps2-string", svg(470, 310, *g))
