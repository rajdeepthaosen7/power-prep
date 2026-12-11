"""Concept figures for Electrical Machines Ch 4 (three-phase transformers, autotransformer).
Run: python3 build_figures.py [keys]. Lines and text use currentColor (day and night mode).
(The q-*.svg files in this folder are question figures and are not made here.)"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import arrow_head, drawing_svg, svg, text  # noqa: E402

import schemdraw  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))
L = 'stroke="currentColor" fill="none" stroke-width="1.6"'
DASH = 'stroke="currentColor" fill="none" stroke-width="1.2" stroke-dasharray="5 4"'
BLUE = "#2f6bff"
RED = "#e5484d"
GREEN = "#1f9d55"
PURPLE = "#8e4ec6"
ORANGE = "#d9822b"


def write(name, content):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(content)


def line(x1, y1, x2, y2, attrs=L):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {attrs}/>'


def circle(cx, cy, r, attrs=L):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" {attrs}/>'


def vec(x1, y1, x2, y2, color="currentColor", width=2.2, dash=False, head=9):
    d = ' stroke-dasharray="6 4"' if dash else ""
    ang = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - head * math.cos(ang), y2 - head * math.sin(ang)
    px, py = -math.sin(ang) * head * 0.45, math.cos(ang) * head * 0.45
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{color}" stroke-width="{width}"{d}/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{color}"/>')


def ctext(x, y, s, color, size=13, anchor="middle", italic=True, weight=None):
    st = ' font-style="italic"' if italic else ""
    wt = f' font-weight="{weight}"' if weight else ""
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" dominant-baseline="middle" '
            f'fill="{color}"{st}{wt}>{s}</text>')


def pol(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)


def coil_zig(x1, y1, x2, y2, n=5, amp=6):
    """A winding drawn as a small zig-zag along a straight line."""
    pts = [(x1, y1)]
    dx, dy = x2 - x1, y2 - y1
    ln = math.hypot(dx, dy)
    ux, uy = dx / ln, dy / ln
    px, py = -uy, ux
    m = 2 * n
    for i in range(1, m):
        t = i / m
        s = amp if i % 2 else -amp
        pts.append((x1 + dx * t + px * s, y1 + dy * t + py * s))
    pts.append((x2, y2))
    return '<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '" stroke="currentColor" fill="none" stroke-width="1.6"/>'


# ---------------- 1. star and delta: windings and line/phase relations ----------------
def fig_star_delta():
    g = []
    # star
    cx, cy, r = 150, 150, 95
    labels = ["A", "B", "C"]
    angs = [90, 210, 330]
    for a, lab in zip(angs, labels):
        x, y = pol(cx, cy, r, a)
        g.append(coil_zig(cx + (x - cx) * 0.18, cy + (y - cy) * 0.18, x, y))
        g.append(line(cx, cy, cx + (x - cx) * 0.18, cy + (y - cy) * 0.18))
        ex, ey = pol(cx, cy, r + 22, a)
        g.append(circle(x, y, 3, 'fill="currentColor"'))
        g.append(text(ex, ey, lab, size=14, weight="600"))
    g.append(circle(cx, cy, 3.5, 'fill="currentColor"'))
    g.append(text(cx + 18, cy + 4, "N", size=13, anchor="start"))
    g.append(text(cx, 290, "Star (Y): one end of each winding joined", size=13, weight="600"))
    g.append(text(cx, 310, "line V = √3 × phase V;  line I = phase I", size=13))
    g.append(text(cx, 328, "gives a neutral; needs fewer turns (less insulation)", size=12))
    # delta
    cx, cy, r = 470, 160, 105
    pts = [pol(cx, cy, r, a) for a in angs]
    for i in range(3):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % 3]
        g.append(coil_zig(x1 + (x2 - x1) * 0.12, y1 + (y2 - y1) * 0.12, x2 - (x2 - x1) * 0.12, y2 - (y2 - y1) * 0.12, n=6))
        g.append(line(x1, y1, x1 + (x2 - x1) * 0.12, y1 + (y2 - y1) * 0.12))
        g.append(line(x2 - (x2 - x1) * 0.12, y2 - (y2 - y1) * 0.12, x2, y2))
    for (x, y), lab, a in zip(pts, labels, angs):
        g.append(circle(x, y, 3, 'fill="currentColor"'))
        ex, ey = pol(cx, cy, r + 22, a)
        g.append(text(ex, ey, lab, size=14, weight="600"))
    g.append(text(cx, 290, "Delta (Δ): windings joined end to end in a loop", size=13, weight="600"))
    g.append(text(cx, 310, "line V = phase V;  line I = √3 × phase I", size=13))
    g.append(text(cx, 328, "no neutral; lets 3rd-harmonic current circulate", size=12))
    write("em4-star-delta", svg(640, 340, *g))


# ---------------- 2. why a 30 degree shift: Dy phasors and the clock ----------------
def fig_clock():
    g = []
    # (a) HV star phase voltages and a line voltage
    cx, cy, r = 140, 160, 90
    names = ["VA", "VB", "VC"]
    for a, nm, col in zip([90, 210, 330], names, [RED, ORANGE, BLUE]):
        x, y = pol(cx, cy, r, a)
        g.append(vec(cx, cy, x, y, color=col))
        lx, ly = pol(cx, cy, r + 18, a)
        g.append(ctext(lx, ly, nm, col, size=12))
    # line voltage VAB = VA - VB, leads VA by 30 deg
    xa, ya = pol(cx, cy, r, 90)
    xb, yb = pol(cx, cy, r, 210)
    g.append(vec(xb, yb, xa, ya, color=PURPLE, width=2.6))
    g.append(ctext((xa + xb) / 2 - 28, (ya + yb) / 2 - 6, "VAB", PURPLE, size=12))
    g.append(text(cx, 290, "(a) In a star, the line voltage VAB", size=12, weight="600"))
    g.append(text(cx, 307, "is 30° away from the phase voltage VA", size=12))
    # (b) clock
    cx, cy, R = 450, 160, 100
    g.append(circle(cx, cy, R, 'stroke="currentColor" fill="none" stroke-width="1.4"'))
    for h in range(12):
        x1, y1 = pol(cx, cy, R, 90 - 30 * h)
        x2, y2 = pol(cx, cy, R - 8, 90 - 30 * h)
        g.append(line(x1, y1, x2, y2, 'stroke="currentColor" stroke-width="1.2"'))
        tx, ty = pol(cx, cy, R + 14, 90 - 30 * h)
        g.append(text(tx, ty, str(12 if h == 0 else h), size=11))
    hx, hy = pol(cx, cy, R - 14, 90)
    g.append(vec(cx, cy, hx, hy, color="currentColor", width=3))
    g.append(ctext(cx + 8, cy - 58, "HV", "currentColor", size=12, anchor="start", italic=False, weight="600"))
    for hour, col, lab in [(1, RED, "Yd1 / Dy1: LV lags 30°"), (11, GREEN, "Yd11 / Dy11: LV leads 30°")]:
        x, y = pol(cx, cy, R - 30, 90 - 30 * hour)
        g.append(vec(cx, cy, x, y, color=col, width=2.4))
    g.append(ctext(cx + 62, cy - 56, "1", RED, size=12, italic=False))
    g.append(ctext(cx - 62, cy - 56, "11", GREEN, size=12, italic=False))
    g.append(text(cx, 290, "(b) Clock notation: HV line voltage at 12,", size=12, weight="600"))
    g.append(text(cx, 307, "LV line voltage is the hour hand (30° per hour)", size=12))
    g.append(ctext(cx + R + 26, cy - 20, "Dy1: LV at 1 o'clock", RED, size=12, anchor="start", italic=False))
    g.append(ctext(cx + R + 26, cy, "(lags HV by 30°)", RED, size=12, anchor="start", italic=False))
    g.append(ctext(cx + R + 26, cy + 30, "Dy11: LV at 11 o'clock", GREEN, size=12, anchor="start", italic=False))
    g.append(ctext(cx + R + 26, cy + 50, "(leads HV by 30°)", GREEN, size=12, anchor="start", italic=False))
    write("em4-clock", svg(740, 320, *g))


# ---------------- 3. open delta ----------------
def fig_open_delta():
    g = []
    angs = [90, 210, 330]
    for k, (cx, title, sub) in enumerate([(160, "(a) Delta–delta: 3 units", "capacity 3 × S"),
                                          (480, "(b) Open delta (V–V): 2 units", "capacity √3 × S = 57.7 % of (a)")]):
        cy, r = 140, 95
        pts = [pol(cx, cy, r, a) for a in angs]
        for i in range(3):
            if k == 1 and i == 2:
                x1, y1 = pts[i]
                x2, y2 = pts[(i + 1) % 3]
                g.append(line(x1, y1, x2, y2, DASH))
                g.append(text((x1 + x2) / 2 + 8, (y1 + y2) / 2 + 14, "unit removed", size=12))
                continue
            x1, y1 = pts[i]
            x2, y2 = pts[(i + 1) % 3]
            g.append(coil_zig(x1 + (x2 - x1) * 0.12, y1 + (y2 - y1) * 0.12, x2 - (x2 - x1) * 0.12, y2 - (y2 - y1) * 0.12, n=6))
            g.append(line(x1, y1, x1 + (x2 - x1) * 0.12, y1 + (y2 - y1) * 0.12))
            g.append(line(x2 - (x2 - x1) * 0.12, y2 - (y2 - y1) * 0.12, x2, y2))
        for (x, y), lab, a in zip(pts, "ABC", angs):
            g.append(circle(x, y, 3, 'fill="currentColor"'))
            ex, ey = pol(cx, cy, r + 20, a)
            g.append(text(ex, ey, lab, size=14, weight="600"))
        g.append(text(cx, 270, title, size=13, weight="600"))
        g.append(text(cx, 290, sub, size=12))
    write("em4-open-delta", svg(640, 305, *g))


# ---------------- 4. two transformers in parallel ----------------
def fig_parallel():
    d = schemdraw.Drawing(show=False, unit=2.0)
    d.config(fontsize=13)
    d += (a := elm.Dot(open=True).label("common\nprimary\nvoltage", loc="left"))
    d += elm.Line().right().length(1.0)
    d += (j := elm.Dot())
    d += elm.Line().up().length(1.0)
    d += elm.Resistor().right().label("Z₁ (transformer 1)")
    d += elm.Line().down().length(1.0)
    d += (k := elm.Dot())
    d += elm.Line().at(j.center).down().length(1.0)
    d += elm.Resistor().right().label("Z₂ (transformer 2)", loc="bottom")
    d += elm.Line().up().length(1.0)
    d += elm.Line().at(k.center).right().length(1.0)
    d += elm.Resistor().down().label("load S", loc="bottom")
    d += elm.Ground()
    write("em4-parallel", drawing_svg(d))


# ---------------- 5. autotransformer ----------------
def fig_auto():
    g = []
    # (a) step-down autotransformer: one winding, tap
    x = 240
    top, tap, bot = 50, 160, 250
    g.append(coil_zig(x, top, x, tap, n=6, amp=9))
    g.append(coil_zig(x, tap, x, bot, n=8, amp=9))
    # input leads
    g.append(line(x, top, 110, top))
    g.append(line(x, bot, 110, bot))
    g.append(line(x, bot, 390, bot))
    g.append(line(x, tap, 390, tap))
    for (px, py) in [(110, top), (110, bot), (390, tap), (390, bot)]:
        g.append(circle(px, py, 4, 'stroke="currentColor" fill="none" stroke-width="1.4"'))
    g.append(circle(x, tap, 3.5, 'fill="currentColor"'))
    g.append(text(96, (top + bot) / 2, "V₁ (HV in)", size=13, anchor="end"))
    g.append(text(404, (tap + bot) / 2, "V₂ (LV out)", size=13, anchor="start"))
    g.append(vec(130, top - 12, 190, top - 12, color=BLUE))
    g.append(ctext(160, top - 26, "I₁", BLUE))
    g.append(vec(310, tap - 12, 370, tap - 12, color=RED))
    g.append(ctext(340, tap - 26, "I₂", RED))
    g.append(ctext(x + 18, (top + tap) / 2, "series part (I₁)", ORANGE, size=12, anchor="start", italic=False))
    g.append(ctext(x + 18, (tap + bot) / 2 + 10, "common part (I₂ − I₁)", PURPLE, size=12, anchor="start", italic=False))
    g.append(text(250, 290, "(a) One winding, tapped: part is shared by input and output", size=13, weight="600"))
    # (b) power split bar
    bx, by, bw = 580, 110, 260
    k = 0.75
    g.append(f'<rect x="{bx}" y="{by}" width="{bw * k:.1f}" height="34" fill="{GREEN}" fill-opacity="0.35" stroke="currentColor"/>')
    g.append(f'<rect x="{bx + bw * k:.1f}" y="{by}" width="{bw * (1 - k):.1f}" height="34" fill="{ORANGE}" fill-opacity="0.45" stroke="currentColor"/>')
    g.append(text(bx + bw * k / 2, by + 17, "conducted: k × S", size=12))
    g.append(text(bx + bw * (1 + k) / 2, by + 17, "(1−k)S", size=12))
    g.append(text(bx + bw / 2, by - 20, "Output power S of an autotransformer", size=12, weight="600"))
    g.append(text(bx + bw / 2, by + 64, "only (1 − k)S passes through the iron by induction;", size=12))
    g.append(text(bx + bw / 2, by + 82, "the rest flows straight through the copper", size=12))
    g.append(text(bx + bw / 2, by + 108, "k = V(low) / V(high)   (here k = 0.75)", size=12))
    g.append(text(bx + bw / 2, 290, "(b) Why it is so much smaller", size=13, weight="600"))
    write("em4-auto", svg(870, 305, *g))


# ---------------- 6. two-winding transformer reconnected as an autotransformer ----------------
def fig_auto_reconnect():
    g = []
    x = 260
    top, mid, bot = 40, 110, 250
    g.append(coil_zig(x, top, x, mid, n=4, amp=9))
    g.append(coil_zig(x, mid, x, bot, n=10, amp=9))
    g.append(circle(x, mid, 3.5, 'fill="currentColor"'))
    g.append(line(x, top, 430, top))
    g.append(line(x, bot, 430, bot))
    g.append(line(x, mid, 100, mid))
    g.append(line(x, bot, 100, bot))
    for (cx, cy) in [(430, top), (430, bot), (100, mid), (100, bot)]:
        g.append(circle(cx, cy, 4, 'stroke="currentColor" fill="none" stroke-width="1.4"'))
    g.append(ctext(x - 16, (top + mid) / 2, "220 V winding", ORANGE, size=12, anchor="end", italic=False))
    g.append(ctext(x - 16, (top + mid) / 2 + 16, "(series)", ORANGE, size=12, anchor="end", italic=False))
    g.append(ctext(x + 18, (mid + bot) / 2, "1100 V winding", PURPLE, size=12, anchor="start", italic=False))
    g.append(ctext(x + 18, (mid + bot) / 2 + 16, "(common)", PURPLE, size=12, anchor="start", italic=False))
    g.append(text(86, (mid + bot) / 2, "1100 V in", size=13, anchor="end"))
    g.append(text(444, (top + bot) / 2, "1320 V out", size=13, anchor="start"))
    g.append(vec(330, top - 12, 400, top - 12, color=RED))
    g.append(ctext(365, top - 26, "68.2 A (rated current of the 220 V winding)", RED, size=12, italic=False))
    g.append(text(270, 285, "1320 V × 68.2 A = 90 kVA from a 15 kVA two-winding transformer", size=12, weight="600"))
    write("em4-auto-reconnect", svg(600, 300, *g))


FIGS = {
    "em4-star-delta": fig_star_delta,
    "em4-clock": fig_clock,
    "em4-open-delta": fig_open_delta,
    "em4-parallel": fig_parallel,
    "em4-auto": fig_auto,
    "em4-auto-reconnect": fig_auto_reconnect,
}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
