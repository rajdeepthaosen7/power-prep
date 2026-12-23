"""Figures of APSC questions written in this chapter (SVG), drawn like the original paper.
Run: python3 build_apsc.py (writes .svg files next to this script)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "gate-papers", "figures"))
from svgkit import svg  # noqa: E402
from handkit import ln, label, zig, dot, odot  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d)


def res(x1, x2, y, lab, above=True):
    return zig(x1, y, x2, y, n=6, amp=5, lead=0.12) + label((x1 + x2) / 2, y - 12 if above else y + 22, lab, size=12)


def jmapgcl2023_6():
    """A to P (10), P to Q (10), Q to B (10) along the middle; A to Q over the top (10); P to B along the bottom (10)."""
    ym, yt, yb = 90, 35, 145
    xa, xs, xp, xq, xe, xb = 30, 60, 170, 290, 400, 440
    g = [odot(xa, ym), label(xa - 10, ym + 5, "A", size=13, anchor="end", italic=True),
         ln(xa + 4, ym, xs, ym), dot(xs, ym), res(xs, xp, ym, "10 Ω", above=False), dot(xp, ym),
         res(xp, xq, ym, "10 Ω", above=False), dot(xq, ym), res(xq, xe, ym, "10 Ω", above=False), dot(xe, ym),
         ln(xe, ym, xb - 4, ym), odot(xb, ym), label(xb + 10, ym + 5, "B", size=13, anchor="start", italic=True),
         ln(xs, ym, xs, yt), ln(xs, yt, 120, yt), res(120, 230, yt, "10 Ω"), ln(230, yt, xq, yt), ln(xq, yt, xq, ym),
         ln(xp, ym, xp, yb), ln(xp, yb, 290, yb), res(290, 380, yb, "10 Ω", above=False), ln(380, yb, xe, yb), ln(xe, yb, xe, ym)]
    save("q-jmapgcl2023-6", svg(480, 190, *g))


if __name__ == "__main__":
    jmapgcl2023_6()
