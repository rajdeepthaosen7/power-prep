"""Figures of APSC questions written in this chapter (SVG), drawn like the original paper.
Run: python3 build_apsc.py (writes .svg files next to this script)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "gate-papers", "figures"))
from svgkit import svg  # noqa: E402

from handkit import ln, label, dot, arrowto, path  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d)


def aephe2024_40():
    """Forward path R -1- n1 -1- n2 -G1- n3 -G2- n4 -G3- n5 -1- C. Feedback: -H1 from n4 to n2, -H2 from n5 to n3,
    -1 from n5 to n1."""
    y = 110
    xs = [40, 100, 160, 240, 320, 400, 460]  # R, n1, n2, n3, n4, n5, C
    g = []
    for x in xs:
        g.append(dot(x, y))
    labs = ["1", "1", "G1", "G2", "G3", "1"]
    for i in range(6):
        a, b = xs[i], xs[i + 1]
        g.append(ln(a, y, b, y))
        g.append(arrowto((a + b) / 2 - 4, y, (a + b) / 2 + 6, y))
        g.append(label((a + b) / 2, y - 10 if i in (0, 1, 5) else y + 22, labs[i].replace("G", "G"), size=12, italic=labs[i] != "1"))
    g += [label(xs[0] - 8, y + 5, "R(s)", size=12, anchor="end", italic=True), label(xs[6] + 8, y + 5, "C(s)", size=12, anchor="start", italic=True)]
    # -H1: n4 -> n2, below
    g += [path(f"M {xs[4]} {y} C {xs[4] - 10} {y + 55}, {xs[2] + 10} {y + 55}, {xs[2]} {y}", w=1.4),
          arrowto(244, y + 41, 236, y + 41), label(240, y + 58, "−H1", size=12, italic=True)]
    # -H2: n5 -> n3, above
    g += [path(f"M {xs[5]} {y} C {xs[5] - 10} {y - 60}, {xs[3] + 10} {y - 60}, {xs[3]} {y}", w=1.4),
          arrowto(324, y - 45, 316, y - 45), label(320, y - 60, "−H2", size=12, italic=True)]
    # -1: n5 -> n1, big arc below
    g += [path(f"M {xs[5]} {y} C {xs[5] - 20} {y + 110}, {xs[1] + 20} {y + 110}, {xs[1]} {y}", w=1.4),
          arrowto(254, y + 82, 246, y + 82), label(250, y + 100, "−1", size=12)]
    save("q-aephe2024-40", svg(520, 230, *g))


if __name__ == "__main__":
    aephe2024_40()
