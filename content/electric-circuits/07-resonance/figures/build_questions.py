"""Figures of past questions of this chapter, redrawn from the paper. Run: python3 build_questions.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "gate-papers", "figures"))
from svgkit import svg  # noqa: E402
from handkit import ln, label, path, bumps, cap_h, arrowto, box  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def axes(x, y, letter, zero):
    """Z against f, 190 wide and 130 high with its corner at (x, y); zero: height of the f axis."""
    return [label(x - 14, y - 6, letter, size=14), arrowto(x, y + 130, x, y), ln(x, y + zero, x + 176, y + zero), arrowto(x + 176, y + zero, x + 190, y + zero),
            label(x - 12, y + 24, "Z", size=13, italic=True), label(x + 186, y + zero + 14, "f", size=13, italic=True)]


def gate2015_s1_30():
    """GATE 2015 S1-Q30: L and C in parallel, and the four curves offered."""
    g = [arrowto(130, 60, 158, 60), ln(156, 60, 180, 60), label(150, 46, "i", size=14, italic=True), box(240, 60, 144, 96, dash=True), label(324, 78, "Z", size=14, italic=True),
         ln(180, 32, 180, 86), ln(180, 32, 212, 32), bumps(212, 32, 268, n=5), ln(268, 32, 300, 32), label(240, 48, "L", size=13),
         ln(180, 86, 234, 86), cap_h(234, 246, 86), ln(246, 86, 300, 86), label(262, 74, "C", size=13), ln(300, 32, 300, 86), ln(300, 60, 350, 60)]
    ax, bx, r1, r2, res = 40, 280, 146, 306, 84
    sm = lambda x, y, s: label(x, y, s, size=12)
    g += axes(ax, r1, "(A)", 65) + [ln(ax + res, r1, ax + res, r1 + 130, w=1, dash=True), path(f"M {ax + 8} {r1 + 72} Q {ax + 62} {r1 + 76} {ax + res - 8} {r1 + 126}"),
         path(f"M {ax + res + 8} {r1 + 4} Q {ax + res + 24} {r1 + 52} {ax + 164} {r1 + 57}"), sm(ax + 36, r1 + 112, "capacitive"), sm(ax + 148, r1 + 26, "inductive")]
    g += axes(bx, r1, "(B)", 65) + [ln(bx + res, r1, bx + res, r1 + 130, w=1, dash=True), path(f"M {bx + 8} {r1 + 57} Q {bx + 62} {r1 + 52} {bx + res - 8} {r1 + 4}"),
         path(f"M {bx + res + 8} {r1 + 126} Q {bx + res + 24} {r1 + 76} {bx + 164} {r1 + 72}"), sm(bx + 36, r1 + 26, "inductive"), sm(bx + 152, r1 + 106, "capacitive")]
    g += axes(ax, r2, "(C)", 112) + [path(f"M {ax + 8} {r2 + 104} C {ax + 50} {r2 + 98} {ax + 56} {r2 + 22} {ax + res} {r2 + 22} S {ax + 118} {r2 + 98} {ax + 164} {r2 + 104}"),
         sm(ax + 29, r2 + 52, "inductive"), sm(ax + 150, r2 + 52, "capacitive")]
    g += axes(bx, r2, "(D)", 65) + [path(f"M {bx + 8} {r2 + 22} C {bx + 50} {r2 + 24} {bx + 66} {r2 + 44} {bx + res} {r2 + 65} S {bx + 118} {r2 + 106} {bx + 164} {r2 + 108}"),
         sm(bx + 36, r2 + 46, "inductive"), sm(bx + 146, r2 + 86, "capacitive")]
    with open(os.path.join(OUT, "q-gate2015-s1-30.svg"), "w") as f:
        f.write(svg(484, 446, *g))


if __name__ == "__main__":
    gate2015_s1_30()
