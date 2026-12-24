"""Figures of APSC 2023 questions written in this chapter (SVG), drawn like the original paper.
Run: python3 build_apsc.py (writes .svg files next to this script)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "gate-papers", "figures"))
from svgkit import svg  # noqa: E402
from handkit import ln, label, zig, dot, odot, csrc, battery_v as battery_h_v  # noqa: E402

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


def apdcl2023_40():
    """All resistors 2 ohm. Top: corner L - R - node M - R - terminal A. Left: L - R - 2 V cell (+ up) - bottom-left.
    Bottom: bottom-left - R - node N - terminal B. Middle: M - R - 1 A source (pointing up) - N."""
    xl, xm, xa, yt, yb = 40, 170, 290, 30, 230
    g = [ln(xl, yt, 70, yt), zig(70, yt, 130, yt, n=6, amp=5, lead=0.1), ln(130, yt, xm, yt), dot(xm, yt),
         ln(xm, yt, 200, yt), zig(200, yt, 260, yt, n=6, amp=5, lead=0.1), ln(260, yt, xa - 4, yt), odot(xa, yt),
         label(xa + 10, yt + 5, "A", size=13, anchor="start", italic=True),
         zig(xl, yt, xl, 100, n=6, amp=5, lead=0.15), ln(xl, 100, xl, 130), battery_h_v(xl, 130, 160), ln(xl, 160, xl, yb),
         label(xl - 14, 136, "+", size=12, anchor="end"), label(xl - 14, 164, "−", size=12, anchor="end"),
         label(xl - 24, 150, "2 V", size=12, anchor="end"),
         zig(xm, yt, xm, 100, n=6, amp=5, lead=0.15), ln(xm, 100, xm, 136), csrc(xm, 150, up=True), ln(xm, 164, xm, yb),
         label(xm + 20, 155, "1 A", size=12, anchor="start"),
         ln(xl, yb, 70, yb), zig(70, yb, 130, yb, n=6, amp=5, lead=0.1), ln(130, yb, xa - 4, yb), dot(xm, yb), odot(xa, yb),
         label(xa + 10, yb + 5, "B", size=13, anchor="start", italic=True)]
    save("q-apdcl2023-40", svg(370, 255, '<g transform="translate(40,0)">', *g, "</g>"))


def aephe2024_2():
    """2 V cell (+ at top) on the left; 2 ohm along the top; 1 A source (arrow up) and 2 ohm down to the bottom wire; terminals a, b."""
    yt, yb, xl = 40, 150, 40
    g = [battery_h_v(xl, yt + 25, yb - 25, plus_top=True), ln(xl, yt, xl, yt + 25), ln(xl, yb - 25, xl, yb),
         label(xl - 18, 100, "2 V", size=12, anchor="end"), label(xl - 10, 76, "+", size=12, anchor="end"),
         ln(xl, yt, 70, yt), zig(70, yt, 150, yt, n=6, amp=5, lead=0.12), label(110, yt - 12, "2 Ω", size=12),
         ln(150, yt, 330, yt), dot(180, yt), dot(260, yt), dot(180, yb), dot(260, yb),
         ln(180, yt, 180, 81), csrc(180, 95), ln(180, 109, 180, yb), label(200, 100, "1 A", size=12, anchor="start"),
         zig(260, yt, 260, yb, n=6, amp=5, lead=0.25), label(274, 100, "2 Ω", size=12, anchor="start"),
         ln(xl, yb, 330, yb), odot(334, yt), odot(334, yb),
         label(346, yt + 5, "a", size=13, anchor="start", italic=True), label(346, yb + 5, "b", size=13, anchor="start", italic=True)]
    save("q-aephe2024-2", svg(380, 180, *g))


def uto2025_8():
    """18 V source on the left; 1 kohm along the top to node A; 6 mA source (arrow up) from the bottom to A;
    1 kohm to node B; 2 kohm from B down; 1 kohm to the output terminals across R_L."""
    yt, yb, xl, xa, xb, xo = 40, 190, 40, 140, 240, 340
    g = [ln(xl, yt, 60, yt), zig(60, yt, 120, yt, n=6, amp=5, lead=0.12), ln(120, yt, 160, yt), zig(160, yt, 220, yt, n=6, amp=5, lead=0.12),
         ln(220, yt, 260, yt), zig(260, yt, 320, yt, n=6, amp=5, lead=0.12), ln(320, yt, xo, yt),
         label(90, yt - 14, "1 kΩ", size=12), label(190, yt - 14, "1 kΩ", size=12), label(290, yt - 14, "1 kΩ", size=12),
         ln(xl, yt, xl, 102), dcsrc(xl, 115), ln(xl, 128, xl, yb), label(xl - 18, 120, "18 V", size=12, anchor="end"),
         dot(xa, yt), ln(xa, yt, xa, 101), csrc(xa, 115, up=True), ln(xa, 129, xa, yb), label(xa + 20, 120, "6 mA", size=12, anchor="start"),
         dot(xb, yt), zig(xb, yt, xb, yb, n=6, amp=5, lead=0.3), label(xb + 12, 120, "2 kΩ", size=12, anchor="start"),
         odot(xo, yt), odot(xo, yb), ln(xo, yt, 390, yt), zig(390, yt, 390, yb, n=6, amp=5, lead=0.3), ln(xo, yb, 390, yb),
         label(402, 120, "R_L", size=12, anchor="start", italic=True),
         ln(xl, yb, xo, yb), dot(xa, yb), dot(xb, yb)]
    save("q-uto2025-8", svg(470, 215, '<g transform="translate(30,0)">', *g, "</g>"))


def uto2025_9():
    """24 V source on the left; 6 ohm along the top to node A; R_L from A down; 2 ohm along the top to node B;
    4 ohm from B down; 6 A source (arrow up) on the right from the bottom to B."""
    yt, yb, xl, xa, xb, xr = 40, 190, 40, 150, 250, 330
    g = [ln(xl, yt, 60, yt), zig(60, yt, 130, yt, n=6, amp=5, lead=0.12), ln(130, yt, 170, yt), zig(170, yt, 230, yt, n=6, amp=5, lead=0.12),
         ln(230, yt, xr, yt), label(95, yt - 14, "6 Ω", size=12), label(200, yt - 14, "2 Ω", size=12),
         ln(xl, yt, xl, 102), dcsrc(xl, 115), ln(xl, 128, xl, yb), label(xl - 18, 120, "24 V", size=12, anchor="end"),
         dot(xa, yt), zig(xa, yt, xa, yb, n=6, amp=5, lead=0.3), label(xa + 12, 120, "R_L", size=12, anchor="start", italic=True),
         dot(xb, yt), zig(xb, yt, xb, yb, n=6, amp=5, lead=0.3), label(xb + 12, 120, "4 Ω", size=12, anchor="start"),
         ln(xr, yt, xr, 101), csrc(xr, 115, up=True), ln(xr, 129, xr, yb), label(xr + 20, 120, "6 A", size=12, anchor="start"),
         ln(xl, yb, xr, yb), dot(xa, yb), dot(xb, yb)]
    save("q-uto2025-9", svg(420, 215, '<g transform="translate(30,0)">', *g, "</g>"))


if __name__ == "__main__":
    aegcl2023_80()
    apdcl2023_40()
    aephe2024_2()
    uto2025_8()
    uto2025_9()
