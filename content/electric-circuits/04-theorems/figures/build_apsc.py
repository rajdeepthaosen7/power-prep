"""Figures of APSC 2023 questions written in this chapter (SVG), drawn like the original paper.
Run: python3 build_apsc.py (writes .svg files next to this script)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "gate-papers", "figures"))
from svgkit import svg  # noqa: E402
from handkit import ln, label, zig, dot, csrc  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d)


def dcsrc(x, y, r=13):
    """DC voltage source: circle with + on top and - below."""
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.5"/>' +
            label(x, y - 2, "+", size=11) + label(x, y + 8, "−", size=11))


def aegcl2023_80():
    """5 V source on the left; 10 ohm to node M; from M, 10 ohm in series with a 2 V source to the bottom;
    10 ohm from M to node N; 1 A source (downwards) from N to the bottom; R_L on the right."""
    yt, yb, xl, xm, xn, xr = 40, 200, 40, 150, 260, 340
    g = [ln(xl, yt, 60, yt), zig(60, yt, 130, yt, n=6, amp=5, lead=0.15), ln(130, yt, xm, yt), dot(xm, yt),
         ln(xm, yt, 170, yt), zig(170, yt, 240, yt, n=6, amp=5, lead=0.15), ln(240, yt, xr, yt), dot(xn, yt),
         label(95, yt - 14, "10 Ω", size=12), label(205, yt - 14, "10 Ω", size=12),
         ln(xl, yt, xl, 107), dcsrc(xl, 120), ln(xl, 133, xl, yb), label(xl + 20, 125, "5 V", size=12, anchor="start"),
         zig(xm, yt, xm, 120, n=6, amp=5, lead=0.2), label(xm + 12, 84, "10 Ω", size=12, anchor="start"),
         ln(xm, 120, xm, 142), dcsrc(xm, 155), ln(xm, 168, xm, yb), label(xm + 20, 160, "2 V", size=12, anchor="start"),
         ln(xn, yt, xn, 106), csrc(xn, 120, up=False), ln(xn, 134, xn, yb), label(xn + 20, 125, "1 A", size=12, anchor="start"),
         zig(xr, yt, xr, yb, n=7, amp=6, lead=0.3), label(xr + 12, 125, "R_L", size=12, anchor="start"),
         ln(xl, yb, xr, yb), dot(xm, yb), dot(xn, yb)]
    save("q-aegcl2023-80", svg(390, 225, *g))


if __name__ == "__main__":
    aegcl2023_80()
