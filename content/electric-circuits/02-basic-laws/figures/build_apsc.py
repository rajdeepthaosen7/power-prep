"""Figures of APSC questions written in this chapter (SVG), drawn like the original paper.
Run: python3 build_apsc.py (writes .svg files next to this script)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "gate-papers", "figures"))
from svgkit import svg  # noqa: E402
from handkit import ln, label, zig, dot, odot, battery_v, arrowto  # noqa: E402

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


def aephe2024_3():
    """V (+ at top) feeds 5 ohm (2 A) into a 2 ohm to the bottom wire. From the bottom of the 2 ohm, a 12 ohm runs up to the
    top of a 4 ohm whose foot is on the bottom wire: that 12 ohm-4 ohm loop starts and ends on the bottom wire."""
    yt, yb, xl, x2, x4 = 40, 170, 40, 200, 380
    g = [ln(xl, yt, xl, 85), battery_v(xl, 85, 125, plus_top=True), ln(xl, 125, xl, yb),
         label(xl - 18, 110, "V", size=13, anchor="end", italic=True), label(xl - 8, 82, "+", size=12, anchor="end"),
         ln(xl, yt, 70, yt), zig(70, yt, 150, yt, n=6, amp=5, lead=0.12), label(110, yt + 24, "5 Ω", size=12),
         arrowto(150, yt, 185, yt), label(160, yt - 10, "2 A", size=12), ln(185, yt, x2, yt),
         zig(x2, yt, x2, yb, n=6, amp=5, lead=0.3), label(x2 + 12, 108, "2 Ω", size=12, anchor="start"),
         ln(xl, yb, x4, yb), dot(x2, yb),
         zig(x2, yb, x4, yt, n=6, amp=5, lead=0.25), label(300, 118, "12 Ω", size=12, anchor="start"),
         zig(x4, yt, x4, yb, n=6, amp=5, lead=0.25), label(x4 + 12, 108, "4 Ω", size=12, anchor="start")]
    save("q-aephe2024-3", svg(430, 200, *g))


if __name__ == "__main__":
    jmapgcl2023_6()
    aephe2024_3()
