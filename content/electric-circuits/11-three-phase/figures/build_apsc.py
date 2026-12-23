"""Figures of APSC 2023 questions written in this chapter (SVG), drawn like the original paper.
Run: python3 build_apsc.py (writes .svg files next to this script)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import svg  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "gate-papers", "figures"))
from handkit import ln, odot, label, zig, arrowto, dot  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d)


def apgcl2023_1():
    """Lines R, B, Y: R joins the top of resistor R, B joins the point between the two resistors,
    Y joins the bottom of the second resistor."""
    xr, yr, yb, yy, x0 = 260, 30, 120, 210, 50
    g = [odot(x0, yr), odot(x0, yb), odot(x0, yy), label(x0 - 12, yr + 5, "R", size=13, anchor="end"),
         label(x0 - 12, yb + 5, "B", size=13, anchor="end"), label(x0 - 12, yy + 5, "Y", size=13, anchor="end"),
         ln(x0 + 4, yr, xr, yr), ln(x0 + 4, yb, xr, yb), ln(x0 + 4, yy, xr, yy),
         arrowto(110, yr, 140, yr, size=6), arrowto(110, yb, 140, yb, size=6), arrowto(110, yy, 140, yy, size=6),
         label(130, yr - 10, "I(R)", size=12, italic=True), label(130, yb - 10, "I(B)", size=12, italic=True),
         label(130, yy - 10, "I(Y)", size=12, italic=True),
         zig(xr, yr, xr, yb, n=6, amp=6, lead=0.2), zig(xr, yb, xr, yy, n=6, amp=6, lead=0.2), dot(xr, yb),
         label(xr + 14, 80, "R", size=13, anchor="start", italic=True), label(xr + 14, 170, "R", size=13, anchor="start", italic=True)]
    save("q-apgcl2023-1", svg(310, 235, *g))


if __name__ == "__main__":
    apgcl2023_1()
