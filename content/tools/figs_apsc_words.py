"""Figures of APSC questions that had their circuit only in words (drawn from those words, nothing added).
Run: python3 content/tools/figs_apsc_words.py (writes each SVG into the figures folder of the question's chapter)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "gate-papers", "figures")]
from svgkit import svg  # noqa: E402
from handkit import (arrowto, box, cap_h, cap_v, bumps, csrc, dot, gnd, label, ln, odot, opamp, or_right,  # noqa: E402
                     switch, zig)

AD, EC = "analog-digital", "electric-circuits"


def save(chapter, name, w, h, *g):
    with open(os.path.join(HERE, "..", chapter, "figures", name + ".svg"), "w") as f:
        f.write(svg(w, h, *g))


def bub(x, y):
    return f'<circle cx="{x}" cy="{y}" r="4" fill="none" stroke="currentColor" stroke-width="1.6"/>'


def hres(x1, x2, y, s, dy=-15):
    """A resistor between x1 and x2 with its value above."""
    return zig(x1, y, x2, y, n=6, amp=5, lead=0.2) + label((x1 + x2) / 2, y + dy, s, size=12)


def vres(x, y1, y2, s, left=False):
    return zig(x, y1, x, y2, n=6, amp=5, lead=0.25) + label(x + (-13 if left else 13), (y1 + y2) / 2 + 4, s, size=12, anchor="end" if left else "start")


def dcsrc(x, y, r=14):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.5"/>' +
            label(x, y - 3, "+", size=12) + label(x, y + 9, "−", size=12))


def forest74():
    def inv(x, cy):   # NOR with both inputs tied together
        return or_right(x, cy, bubble=True) + ln(x + 5, cy - 9, x - 14, cy - 9) + ln(x + 5, cy + 9, x - 14, cy + 9) + ln(x - 14, cy - 9, x - 14, cy + 9) + dot(x - 14, cy)
    g = [label(16, 44, "A", italic=True), label(16, 134, "B", italic=True), ln(28, 40, 66, 40), ln(28, 130, 66, 130), inv(80, 40), inv(80, 130)]
    g += [ln(128, 40, 160, 40), ln(160, 40, 160, 76), ln(160, 76, 185, 76), ln(128, 130, 160, 130), ln(160, 130, 160, 94), ln(160, 94, 185, 94)]
    g += [or_right(180, 85, bubble=True), ln(228, 85, 266, 85), inv(280, 85), ln(328, 85, 356, 85), label(368, 89, "Q", italic=True)]
    save(f"{AD}/01-digital-basics", "q-forest2025-74", 385, 165, *g)


def eiped82():
    g = [label(16, 46, "X", italic=True), ln(28, 42, 175, 42), dot(56, 42), ln(56, 42, 56, 78), ln(56, 78, 80, 78),
         ln(80, 64, 80, 92), ln(80, 64, 106, 78), ln(80, 92, 106, 78), bub(110, 78), ln(114, 78, 140, 78), ln(140, 78, 140, 60), ln(140, 60, 175, 60),
         or_right(172, 51, xor=True), ln(212, 51, 246, 51), label(258, 55, "Y", italic=True)]
    save(f"{AD}/01-digital-basics", "q-eiped2024-82", 275, 110, *g)


def forest91():
    oa, p = opamp(190, 110)
    (xi, yi), (xn, yn), (xo, yo) = p["inv"], p["non"], p["out"]
    g = [oa, ln(40, yi, 40, 126), csrc(40, 140, up=True), ln(40, 154, 40, 190), gnd(40, 190), label(62, 144, "2 mA", size=12, anchor="start"),
         ln(40, yi, 60, yi), hres(60, 130, yi, "1 kΩ"), ln(130, yi, xi, yi), dot(155, yi), ln(xn, yn, 165, yn), ln(165, yn, 165, 190), gnd(165, 190),
         ln(155, yi, 155, 40), ln(155, 40, 220, 40), hres(220, 290, 40, "1 kΩ"), ln(290, 40, 370, 40), ln(370, 40, 370, yo),
         ln(xo, yo, 275, yo), hres(275, 345, yo, "1 kΩ"), ln(345, yo, 370, yo), dot(370, yo), label(384, yo + 4, "X", italic=True, anchor="start"),
         arrowto(285, yo + 20, 330, yo + 20), label(307, yo + 36, "I", italic=True), vres(370, yo, 180, "2 kΩ"), ln(370, 180, 370, 190), gnd(370, 190)]
    save(f"{AD}/07-op-amps", "q-forest2025-91", 430, 215, *g)


def eiped68():
    oa, p = opamp(250, 110, plus_top=True)
    (xi, yi), (xn, yn), (xo, yo) = p["inv"], p["non"], p["out"]
    yb = 165
    g = [oa, odot(44, yn), label(34, yn + 4, "V_in", anchor="end", italic=True), ln(48, yn, 60, yn), hres(60, 125, yn, "R"), dot(135, yn), ln(125, yn, 145, yn),
         hres(145, 210, yn, "R"), ln(210, yn, xn, yn), dot(222, yn), ln(222, yn, 222, 128), cap_v(222, 128, 140), ln(222, 140, 222, 186), gnd(222, 186), label(208, 138, "C", anchor="end", italic=True),
         ln(135, yn, 135, 38), ln(135, 38, 226, 38), cap_h(226, 238, 38), ln(238, 38, 350, 38), ln(350, 38, 350, yo), label(232, 14, "C", italic=True),
         ln(xo, yo, 380, yo), dot(350, yo), odot(384, yo), label(394, yo + 4, "V_o", anchor="start", italic=True),
         ln(xi, yi, 240, yi), ln(240, yi, 240, yb), ln(240, yb, 334, yb), ln(334, yb, 334, yo), dot(334, yo)]
    save(f"{AD}/07-op-amps", "q-eiped2024-68", 430, 210, *g)


def eiped34():
    yt, yb = 45, 165
    g = [ln(45, yt, 45, 91), csrc(45, 105, up=True), ln(45, 119, 45, yb), label(67, 109, "20 A", size=12, anchor="start"),
         ln(45, yt, 160, yt), dot(150, yt), label(150, yt - 14, "a", italic=True), vres(150, yt, yb, "2 Ω"), hres(160, 260, yt, "2 Ω"), ln(260, yt, 370, yt),
         dot(270, yt), label(270, yt - 14, "b", italic=True), vres(270, yt, yb, "1 Ω"), ln(370, yt, 370, 91), csrc(370, 105, up=False), ln(370, 119, 370, yb),
         label(392, 109, "10 A", size=12, anchor="start"), ln(45, yb, 370, yb), dot(150, yb), dot(270, yb), label(150, yb + 18, "o", italic=True)]
    save(f"{EC}/03-node-mesh", "q-eiped2024-34", 430, 195, *g)


def forest4():
    yt, yb = 50, 150
    g = [ln(50, yt, 50, 86), dcsrc(50, 100), ln(50, 114, 50, yb), label(30, 104, "V", italic=True, anchor="end"), ln(50, yt, 120, yt), ln(50, yb, 120, yb),
         box(180, 100, 120, 130), label(180, 97, "Linear"), label(180, 115, "Network"), ln(240, yt, 320, yt), ln(240, yb, 320, yb), vres(320, yt, yb, "R"),
         arrowto(262, yt - 12, 300, yt - 12), label(281, yt - 24, "I", italic=True)]
    save(f"{EC}/04-theorems", "q-forest2025-4", 360, 185, *g)


def eiped33():
    yt, yb = 45, 155
    g = [ln(50, yt, 50, 86), dcsrc(50, 100), ln(50, 114, 50, yb), label(30, 104, "2 V", size=12, anchor="end"), ln(50, yt, 70, yt), hres(70, 140, yt, "3 Ω"), ln(140, yt, 180, yt),
         dot(165, yt), vres(165, yt, yb, "2 Ω"), hres(180, 260, yt, "0.8 Ω"), ln(260, yt, 296, yt), odot(300, yt), label(312, yt + 4, "A", italic=True, anchor="start"),
         ln(50, yb, 296, yb), dot(165, yb), odot(300, yb), label(312, yb + 4, "B", italic=True, anchor="start")]
    save(f"{EC}/04-theorems", "q-eiped2024-33", 340, 180, *g)


def forest6():
    yt, yb = 40, 180
    g = [odot(34, yt), odot(34, yb), label(22, yt + 4, "+", anchor="end"), label(22, yb + 4, "−", anchor="end"), ln(38, yt, 240, yt), ln(38, yb, 240, yb), dot(140, yt), dot(140, yb)]
    for x in (140, 240):
        g += [vres(x, yt, 115, "R"), ln(x, 115, x, 132), cap_v(x, 132, 144), ln(x, 144, x, yb), label(x + 18, 143, "C", size=12, anchor="start")]
    save(f"{EC}/05-transients", "q-forest2025-6", 285, 205, *g)


def eiped37():
    yt, yb = 45, 155
    g = [ln(50, yt, 50, 86), dcsrc(50, 100), ln(50, 114, 50, yb), label(30, 104, "100 V", size=12, anchor="end"), ln(50, yt, 75, yt), switch(110, yt, 75, yt), label(94, yt - 26, "t = 0", size=12, italic=True),
         ln(110, yt, 156, yt), cap_h(156, 168, yt), ln(168, yt, 210, yt), label(162, yt - 22, "4 F", size=12), bumps(210, yt, 266), label(238, yt - 22, "1 H", size=12), ln(266, yt, 320, yt),
         vres(320, yt, yb, "R"), ln(50, yb, 320, yb)]
    save(f"{EC}/05-transients", "q-eiped2024-37", 360, 180, '<g transform="translate(14,0)">', *g, "</g>")


def uto12():
    c = (160, 105)
    g = [dot(*c, r=4), ln(30, 105, 160, 105), arrowto(60, 105, 100, 105), label(80, 90, "2 + j5 A", size=12), ln(160, 105, 290, 105), arrowto(200, 105, 246, 105), label(232, 90, "3 + j4 A", size=12),
         ln(160, 20, 160, 105), arrowto(160, 34, 160, 66), label(172, 54, "2 A", size=12, anchor="start"), ln(160, 105, 160, 190), arrowto(160, 125, 160, 168), label(172, 154, "i(t)", italic=True, anchor="start")]
    save(f"{EC}/06-sinusoidal-steady-state", "q-uto2025-12", 320, 205, *g)


for fig in (forest74, eiped82, forest91, eiped68, eiped34, forest4, eiped33, forest6, eiped37, uto12):
    fig()
