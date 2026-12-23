"""Figures of APSC questions written in this chapter (SVG), drawn like the original paper.
Run: python3 build_apsc.py (writes .svg files next to this script)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "gate-papers", "figures"))
from svgkit import svg  # noqa: E402

from handkit import ln, label, arrowto  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d)


def jmaegcl2023_35():
    """Speed (%) against load current (%): four straight lines through (100, 100); curve 1 falls steeply,
    2 falls less, 3 falls a little, 4 rises."""
    x0, y0, x100, y100 = 70, 210, 270, 130
    g = [arrowto(x0, y0, x0, 20), arrowto(x0, y0, 340, y0),
         ln(x0, y100, 330, y100, w=1, dash=True), ln(x100, y0, x100, 60, w=1, dash=True),
         label(x0 - 6, y100 + 5, "100", size=12, anchor="end"), label(x100, y0 + 18, "100", size=12),
         label(200, y0 + 38, "Load current (%)", size=12),
         '<text x="24" y="130" font-size="12" text-anchor="middle" transform="rotate(-90 24 130)" fill="currentColor">Speed (%)</text>']
    for (ax, ay, n) in [(x0 + 20, 30, "1"), (x0 + 10, 60, "2"), (x0 + 10, 95, "3"), (x0 + 10, 165, "4")]:
        k = (y100 - ay) / (x100 - ax)
        g.append(ln(ax, ay, 320, y100 + k * (320 - x100), w=1.6))
        cx, cy = ax + 14, ay - 13 if n != "4" else ay + 16
        g.append('<circle cx="%d" cy="%d" r="8" fill="none" stroke="currentColor" stroke-width="1.2"/>' % (cx, cy))
        g.append(label(cx, cy + 4, n, size=11))
    save("q-jmaegcl2023-35", svg(360, 260, *g))


if __name__ == "__main__":
    jmaegcl2023_35()
