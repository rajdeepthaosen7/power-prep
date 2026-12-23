"""Figures of APSC 2023 questions written in this chapter (SVG), drawn like the original paper.
Run: python3 build_apsc.py (writes .svg files next to this script)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "gate-papers", "figures"))
from svgkit import svg  # noqa: E402
from handkit import ln, label, zig, dot, odot, gnd, diode, battery_v, npn, opamp, cap_h, arrowto  # noqa: E402,F401

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d)


def apdcl2023_9():
    """Inverting amplifier: R1 from V_in to the (-) input; R2 and C both from (-) to the output; (+) to ground."""
    oa, p = opamp(170, 120)
    xi, yi = p["inv"]
    xo, yo = p["out"]
    xn, yn = p["non"]
    xf = 140
    g = [oa, label(200, 124, "A", size=13, italic=True), odot(30, yi), label(16, yi + 5, "V_in", size=12, anchor="end"),
         ln(34, yi, 60, yi), zig(60, yi, 120, yi, n=6, amp=5, lead=0.1), ln(120, yi, xi, yi), label(90, yi - 14, "R₁", size=12),
         dot(xf, yi), ln(xf, yi, xf, 30), ln(xf, 30, 175, 30), zig(175, 30, 225, 30, n=6, amp=5, lead=0.1), ln(225, 30, 260, 30),
         label(200, 16, "R₂", size=12), dot(xf, 65), ln(xf, 65, 194, 65), cap_h(194, 206, 65), ln(206, 65, 260, 65), label(200, 47, "C", size=12),
         ln(260, 30, 260, yo), dot(260, 65), dot(260, yo), ln(xo, yo, 300, yo), odot(304, yo), label(312, yo + 5, "V_out", size=12, anchor="start"),
         ln(xn, yn, xf, yn), ln(xf, yn, xf, 175), gnd(xf, 175),
         label(206, 100, "+15 V", size=11, anchor="start"), label(206, 152, "−15 V", size=11, anchor="start")]
    save("q-apdcl2023-9", svg(400, 200, '<g transform="translate(30,0)">', *g, "</g>"))


if __name__ == "__main__":
    apdcl2023_9()
