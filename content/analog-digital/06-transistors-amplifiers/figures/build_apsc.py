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

import base64  # noqa: E402


def apdcl2023_8():
    """npn: base to +2 V cell, emitter through 1 kohm to ground, collector through 10 kohm to +10 V; cells share ground."""
    t, p = npn(130, 90)
    bx, by = p["b"]
    cx, cy = p["c"]
    ex, ey = p["e"]
    xl, xr, yb = 50, 300, 230
    g = [t, ln(bx, by, xl, by), ln(xl, by, xl, 130), battery_v(xl, 130, 170), ln(xl, 170, xl, yb),
         label(xl - 14, 140, "+", size=12), label(xl - 14, 172, "−", size=12), label(xl - 22, 156, "2 V", size=12, anchor="end"),
         ln(cx, cy, cx, 30), ln(cx, 30, 190, 30), zig(190, 30, 250, 30, n=6, amp=5, lead=0.1), ln(250, 30, xr, 30),
         label(220, 14, "10 kΩ", size=12), ln(xr, 30, xr, 110), battery_v(xr, 110, 150), ln(xr, 150, xr, yb),
         label(xr + 14, 116, "+", size=12, anchor="start"), label(xr + 14, 154, "−", size=12, anchor="start"),
         label(xr + 24, 135, "10 V", size=12, anchor="start"),
         ln(ex, ey, ex, 150), zig(ex, 150, ex, 205, n=6, amp=5, lead=0.15), ln(ex, 205, ex, yb),
         label(ex + 14, 180, "1 kΩ", size=12, anchor="start"), ln(xl, yb, xr, yb), dot(ex, yb), gnd(ex, yb)]
    save("q-apdcl2023-8", svg(360, 260, *g))


def apdcl2023_11():
    """Common-emitter amplifier, cropped from our scan of the paper (the drawing is busy and has a stray arrow)."""
    with open(os.path.join(OUT, "_scan-apdcl2023-11.png"), "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    w, h = 370, 250
    save("q-apdcl2023-11", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" class="scan">'
         f'<image width="{w}" height="{h}" href="data:image/png;base64,{b64}"/></svg>\n')


if __name__ == "__main__":
    apdcl2023_8()
    if os.path.exists(os.path.join(OUT, "_scan-apdcl2023-11.png")):
        apdcl2023_11()
