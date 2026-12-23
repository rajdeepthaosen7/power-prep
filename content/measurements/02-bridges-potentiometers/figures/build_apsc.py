"""Figures of APSC questions written in this chapter (SVG), drawn like the original paper.
Run: python3 build_apsc.py (writes .svg files next to this script)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "gate-papers", "figures"))
from svgkit import svg  # noqa: E402

from handkit import ln, label, zig, dot, battery_h, arrowto  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d)


def jmaegcl2023_26():
    """Diamond bridge: 20 ohm (left to top), X (top to right), 15 ohm (left to bottom), 0.5 ohm (bottom to right);
    galvanometer from top to bottom; 10 V cell across left and right."""
    xl, xc, xr, yt, ym, yb = 60, 180, 300, 30, 110, 190
    g = [zig(xl, ym, xc, yt, n=6, amp=5, lead=0.15), label(100, 58, "20 Ω", size=12, anchor="end"),
         zig(xc, yt, xr, ym, n=6, amp=5, lead=0.15), label(258, 58, "X", size=13, anchor="start", italic=True),
         zig(xl, ym, xc, yb, n=6, amp=5, lead=0.15), label(102, 170, "15 Ω", size=12, anchor="end"),
         zig(xc, yb, xr, ym, n=6, amp=5, lead=0.15), label(256, 170, "0.5 Ω", size=12, anchor="start"),
         dot(xl, ym), dot(xr, ym), dot(xc, yt), dot(xc, yb),
         ln(xc, yt, xc, ym - 14), '<circle cx="%d" cy="%d" r="14" fill="none" stroke="currentColor" stroke-width="1.5"/>' % (xc, ym),
         label(xc, ym + 5, "G", size=13), ln(xc, ym + 14, xc, yb), label(xc + 20, ym - 20, "Ig = 0", size=11, anchor="start"),
         ln(xl, ym, 30, ym), ln(30, ym, 30, 240), ln(30, 240, 165, 240), battery_h(165, 195, 240, plus_left=False),
         ln(195, 240, 330, 240), ln(330, 240, 330, ym), ln(330, ym, xr, ym), label(180, 268, "10 V", size=12)]
    save("q-jmaegcl2023-26", svg(360, 285, *g))


if __name__ == "__main__":
    jmaegcl2023_26()
