"""Figures of GATE EE 2002 (hand-drawn SVG paths). Run: python3 build_2002.py (writes .svg files next to this script).
Each figure follows the original paper's drawing (GATE Forum / gatehelp copy of the paper)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from svgkit import arrow_head, svg, text  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, body):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(body)


def path(d, lw=2.0):
    return f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="{lw}" stroke-linecap="round" stroke-linejoin="round"/>'


def line(x1, y1, x2, y2, lw=1.3):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="currentColor" stroke-width="{lw}"/>'


def q1_7():
    """Fig. 1.7: torque-speed curves A-D of a dc motor, all from one common point P.
    A rises (curving up), B falls slightly in a straight line, C falls along a curve, D is vertical down to the torque axis."""
    ox, oy = 60, 160          # origin of the axes
    px, py = 135, 92          # common starting point of the four curves
    g = [
        line(ox, oy, 262, oy), arrow_head(266, oy, "right"),          # torque axis
        line(ox, oy, ox, 22), arrow_head(ox, 18, "up"),               # speed axis
        text(ox - 6, 26, "Speed", anchor="end"),
        text(266, oy + 18, "Torque", anchor="end"),
        # A: speed rises with torque, bending upward
        path(f"M {px} {py} Q 170 84 192 46"), text(199, 38, "A"),
        # B: straight line, speed falls slightly
        path(f"M {px} {py} L 205 104"), text(214, 105, "B", anchor="start"),
        # C: speed falls along a curve (steep at first, then flattening)
        path(f"M {px} {py} Q 158 128 205 130"), text(214, 131, "C", anchor="start"),
        # D: vertical line, torque fixed while speed falls to zero
        path(f"M {px} {py} L {px} {oy}"), text(px - 10, 118, "D", anchor="end"),
    ]
    save("q-gate2002-1-7", svg(290, 190, *g))


if __name__ == "__main__":
    q1_7()
