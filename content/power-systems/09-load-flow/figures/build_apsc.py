"""Figures of APSC 2023 questions written in this chapter (SVG), drawn like the original paper.
Run: python3 build_apsc.py (writes .svg files next to this script)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "gate-papers", "figures"))
from svgkit import svg  # noqa: E402
from handkit import ln, label, gnd  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d)


def bus_no(x, y, n):
    return (f'<circle cx="{x}" cy="{y}" r="10" fill="none" stroke="currentColor" stroke-width="1.3"/>' +
            label(x, y + 1, str(n), size=11))


def aegcl2023_34():
    """Bus 1 tied to ground through 0.2 p.u.; bus 1 to bus 2 through 0.2 p.u."""
    y = 60
    g = [ln(40, y, 130, y), ln(40, y, 40, 110), gnd(40, 110), label(85, y - 10, "0.2", size=13),
         ln(130, y - 14, 130, y + 14, w=3), ln(130, y, 260, y), ln(260, y - 14, 260, y + 14, w=3),
         label(195, y + 24, "0.2", size=13), bus_no(130, y - 30, 1), bus_no(260, y - 30, 2)]
    save("q-aegcl2023-34", svg(300, 140, *g))


if __name__ == "__main__":
    aegcl2023_34()
