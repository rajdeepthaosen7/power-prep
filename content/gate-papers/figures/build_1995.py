"""Figures of GATE EE 1995 (SVG). Run: python3 build_1995.py (writes .svg files next to this script).
Each figure follows the original paper's drawing (GATE Forum copy)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from svgkit import svg  # noqa: E402
from handkit import ln, path, label, zig, bumps, arrowto, cap_v, vsrc, coil  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d)


def q2_5():
    """Series L then R from input e1(t); C across the output e0(t)."""
    g = [ln(30, 30, 70, 30), bumps(70, 30, 130, n=4), label(100, 12, "L", size=13, italic=True), ln(130, 30, 170, 30),
         zig(170, 30, 230, 30, n=6, amp=6, lead=0.15), label(200, 12, "R", size=13, italic=True), ln(230, 30, 300, 30),
         ln(30, 140, 300, 140), ln(270, 30, 270, 70), cap_v(270, 70, 100), ln(270, 100, 270, 140),
         label(252, 85, "C", size=13, italic=True),
         arrowto(30, 130, 30, 40, size=6), label(44, 85, "e_1(t)", size=12, anchor="start"),
         label(312, 36, "+", size=13), label(312, 134, "−", size=13), label(318, 85, "e_0(t)", size=12, anchor="start")]
    save("q-gate1995-2-5", svg(380, 160, *g))


def meter(x, y, name):
    return [f'<circle cx="{x}" cy="{y}" r="11" fill="none" stroke="currentColor" stroke-width="1.5"/>', label(x, y + 1, "A", size=11),
            label(x + 14, y + 16, name, size=11, anchor="start")]


def q2_16():
    """AC source feeding, through ammeter A1, a resistor branch (ammeter A2) in parallel with an inductor branch (A3)."""
    g = [vsrc(40, 90, r=15), ln(40, 75, 40, 30), ln(40, 105, 40, 160), ln(40, 160, 260, 160),
         ln(40, 30, 89, 30)] + meter(100, 30, "A_1") + [ln(111, 30, 260, 30),
         ln(170, 30, 170, 50), zig(170, 50, 170, 100, n=6, amp=5, lead=0.1), ln(170, 100, 170, 119)] + meter(170, 130, "A_2") + [
         ln(170, 141, 170, 160),
         ln(260, 30, 260, 50), coil(260, 50, 100, turns=4, side=1), ln(260, 100, 260, 119)] + meter(260, 130, "A_3") + [
         ln(260, 141, 260, 160)]
    save("q-gate1995-2-16", svg(320, 180, *g))


def _splane(x, y, poles, name):
    g = [arrowto(x - 55, y, x + 55, y, size=5), arrowto(x, y + 45, x, y - 45, size=5), label(x + 6, y - 44, "jω", size=11, anchor="start"),
         label(x - 60, y - 40, name, size=13, anchor="start")]
    for px, py in poles:
        cx, cy = x + px, y - py
        g += [ln(cx - 5, cy - 5, cx + 5, cy + 5, w=1.8), ln(cx - 5, cy + 5, cx + 5, cy - 5, w=1.8)]
    return g


def _resp(x, y, d, name):
    """Step-response box: origin (x, y), unit level 30 px above it; d is a path drawn from the origin (relative)."""
    return [arrowto(x, y, x + 150, y, size=5), arrowto(x, y, x, y - 70, size=5), ln(x, y - 35, x + 140, y - 35, w=1, dash=True),
            label(x - 4, y - 35, "1", size=10, anchor="end"), label(x - 22, y - 60, name, size=13, anchor="start"),
            path(f"M {x} {y} " + d, w=1.6)]


def q3_1():
    """Left: pole plots A-E. Right: step responses P-T, as in the paper (conjugate poles shown in pairs)."""
    g = []
    rows = [60, 160, 260, 360, 460]
    poles = [("A", [(-35, 0), (-18, 0)]), ("B", [(-22, 22), (-22, -22)]), ("C", [(0, 25), (0, -25)]),
             ("D", [(22, 22), (22, -22)]), ("E", [(18, 0), (35, 0)])]
    for (n, p), y in zip(poles, rows):
        g += _splane(80, y, p, n)
    resp = [("P", "c 8 0, 12 -65, 20 -65 s 12 65, 20 65 s 12 -65, 20 -65 s 12 65, 20 65 s 12 -65, 20 -65 s 12 65, 20 65 s 12 -65, 20 -65"),
            ("Q", "c 40 0, 60 -20, 70 -65"),
            ("R", "c 8 -30, 12 -40, 20 -10 s 10 50, 20 10 s 14 -70, 24 -20"),
            ("S", "c 8 -45, 14 -45, 22 -35 s 12 12, 20 0 s 10 -8, 20 0 s 10 4, 20 0 s 10 -2, 20 0 s 10 1, 30 0"),
            ("T", "c 6 -28, 30 -35, 130 -35")]
    for (n, d), y in zip(resp, rows):
        g += _resp(260, y + 30, d, n)
    save("q-gate1995-3-1", svg(440, 510, *g))


if __name__ == "__main__":
    q2_5()
    q2_16()
    q3_1()
