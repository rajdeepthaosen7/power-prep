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
    g.append(ctext(x - 16, (top + mid) / 2, "250 V winding", ORANGE, size=12, anchor="end", italic=False))
    g.append(ctext(x - 16, (top + mid) / 2 + 16, "(series)", ORANGE, size=12, anchor="end", italic=False))
    g.append(ctext(x + 18, (mid + bot) / 2, "1000 V winding", PURPLE, size=12, anchor="start", italic=False))
    g.append(ctext(x + 18, (mid + bot) / 2 + 16, "(common)", PURPLE, size=12, anchor="start", italic=False))
    g.append(text(86, (mid + bot) / 2, "1000 V in", size=13, anchor="end"))
    g.append(text(444, (top + bot) / 2, "1250 V out", size=13, anchor="start"))
    g.append(vec(330, top - 12, 400, top - 12, color=RED))
    g.append(ctext(365, top - 26, "80 A (rated current of the 250 V winding)", RED, size=12, italic=False))
    g.append(text(270, 285, "1250 V × 80 A = 100 kVA from a 20 kVA two-winding transformer", size=12, weight="600"))
    write("em4-auto-reconnect", svg(600, 300, *g))


# =====================================================================================
# New concept figures (Dec 2026 rewrite). Drawn with figkit helpers (imported as fk).
# =====================================================================================
import figkit as fk  # noqa: E402

GRAY = fk.GRAY
TEAL = fk.TEAL
PH = {"A": RED, "B": ORANGE, "C": BLUE}


def zig(x1, y1, x2, y2, color="currentColor", n=5, amp=6, width=1.8):
    """A coloured winding drawn as a zig-zag."""
    pts = [(x1, y1)]
    dx, dy = x2 - x1, y2 - y1
    ln = math.hypot(dx, dy)
    px, py = -dy / ln, dx / ln
    m = 2 * n
    for i in range(1, m):
        t = i / m
        s = amp if i % 2 else -amp
        pts.append((x1 + dx * t + px * s, y1 + dy * t + py * s))
    pts.append((x2, y2))
    return fk.poly(pts, color, width)


def arc(cx, cy, r, a1, a2, color="currentColor", width=1.3):
    """Arc from angle a1 to a2 (degrees, maths sense)."""
    pts = [pol(cx, cy, r, a1 + (a2 - a1) * k / 30) for k in range(31)]
    return fk.poly(pts, color, width)


# ---------------- bank of three units vs one three-limb core ----------------
def fig_bank_vs_core():
    g = []
    # (a) three separate single-phase cores
    for k, ph in enumerate("ABC"):
        x0 = 25 + k * 92
        col = PH[ph]
        g.append(fk.rbox(x0, 60, x0 + 78, 190, GRAY, fill=GRAY, op=0.25))
        g.append(fk.rbox(x0 + 18, 82, x0 + 60, 168, "currentColor", fill=None, width=1.2))
        g.append(fk.rbox(x0 - 4, 92, x0 + 22, 158, col, fill=col, op=0.35))
        g.append(fk.note(x0 + 9, 125, ph, 13, weight="600"))
        g.append(fk.poly([(x0 + 9, 72), (x0 + 69, 72), (x0 + 69, 178), (x0 + 9, 178)], col, 1.2, dash="4 3"))
        g.append(fk.ctext(x0 + 50, 46, "Φ" + ph, col, 13, italic=True))
        g.append(fk.ctext(x0 + 69, 200, "return", GRAY, 11))
    g.append(fk.lines(155, 222, ["(a) Bank: three single-phase units,",
                                 "each with its own return limb"], 12, weight="600"))
    # (b) top view: the three return limbs merged into one
    cx, cy = 455, 128
    for a, ph in zip([90, 210, 330], "ABC"):
        x, y = pol(cx, cy, 78, a)
        g.append(fk.cline(cx, cy, x, y, GRAY, 9))
        g.append(fk.circle(x, y, 22, PH[ph], fill=PH[ph], op=0.35))
        g.append(fk.note(x, y, ph, 13, weight="600"))
    g.append(fk.circle(cx, cy, 15, "currentColor", fill="#ffffff", op=0.0, dash="4 3"))
    g.append(fk.note(cx + 20, cy - 22, "shared limb?", 11, anchor="start"))
    g.append(fk.lines(455, 222, ["(b) Seen from above: the shared limb would",
                                 "carry ΦA + ΦB + ΦC = 0, so leave it out"], 12, weight="600"))
    # (c) three-limb core
    x1, x2, y1, y2 = 640, 880, 60, 190
    g.append(fk.rbox(x1, y1, x2, y2, GRAY, fill=GRAY, op=0.25))
    g.append(fk.rbox(x1 + 30, y1 + 24, (x1 + x2) / 2 - 15, y2 - 24, "currentColor", width=1.2))
    g.append(fk.rbox((x1 + x2) / 2 + 15, y1 + 24, x2 - 30, y2 - 24, "currentColor", width=1.2))
    for xc, ph in zip([x1 + 15, (x1 + x2) / 2, x2 - 15], "ABC"):
        g.append(fk.rbox(xc - 24, 92, xc + 24, 158, PH[ph], fill=PH[ph], op=0.35))
        g.append(fk.note(xc, 125, ph, 13, weight="600"))
    g.append(fk.lines(760, 222, ["(c) Three-phase core: three limbs,",
                                 "no return limb, about 15 % less iron"], 12, weight="600"))
    write("em4-bank-vs-core", svg(900, 250, *g))


# ---------------- star line voltage and delta line current, by phasors ----------------
def fig_star_delta_phasors():
    g = []
    R = 90
    # (a) star: VAB = VA + (-VB)
    ox, oy = 190, 205
    tips = {}
    for a, ph in zip([90, -30, 210], "ABC"):
        x, y = pol(ox, oy, R, a)
        tips[ph] = (x, y)
        g.append(fk.vec(ox, oy, x, y, PH[ph], 2.2))
        lx, ly = pol(ox, oy, R + 16, a)
        g.append(fk.ctext(lx, ly, "V" + ph, PH[ph], 13, italic=True))
    xa, ya = tips["A"]
    ex, ey = xa + R * math.cos(math.radians(150)), ya - R * math.sin(math.radians(150))
    g.append(fk.vec(xa, ya, ex, ey, ORANGE, 2.0, dash=True))
    g.append(fk.ctext((xa + ex) / 2 + 8, (ya + ey) / 2 - 12, "−VB", ORANGE, 13, italic=True))
    g.append(fk.vec(ox, oy, ex, ey, PURPLE, 2.8))
    g.append(fk.ctext(ex - 34, ey + 4, "VAB", PURPLE, 13, italic=True, weight="600"))
    g.append(arc(ox, oy, 42, 90, 120, PURPLE))
    g.append(fk.ctext(ox - 12, oy - 54, "30°", PURPLE, 12))
    g.append(fk.lines(190, 285, ["(a) Star: VAB = VA − VB = VA + (−VB)",
                                 "two phasors 60° apart: |VAB| = 2V cos 30° = √3 V,",
                                 "and VAB is 30° ahead of VA"], 12))
    # (b) delta: IA = IAB + (-ICA)
    ox, oy = 560, 205
    names = {"A": "IAB", "B": "IBC", "C": "ICA"}
    for a, ph in zip([90, -30, 210], "ABC"):
        x, y = pol(ox, oy, R, a)
        tips[ph] = (x, y)
        g.append(fk.vec(ox, oy, x, y, PH[ph], 2.2))
        lx, ly = pol(ox, oy, R + 18, a)
        g.append(fk.ctext(lx, ly, names[ph], PH[ph], 13, italic=True))
    xa, ya = tips["A"]
    ex, ey = xa + R * math.cos(math.radians(30)), ya - R * math.sin(math.radians(30))
    g.append(fk.vec(xa, ya, ex, ey, BLUE, 2.0, dash=True))
    g.append(fk.ctext((xa + ex) / 2 - 6, (ya + ey) / 2 - 14, "−ICA", BLUE, 13, italic=True))
    g.append(fk.vec(ox, oy, ex, ey, PURPLE, 2.8))
    g.append(fk.ctext(ex + 22, ey + 4, "IA", PURPLE, 13, italic=True, weight="600"))
    g.append(arc(ox, oy, 42, 60, 90, PURPLE))
    g.append(fk.ctext(ox + 14, oy - 56, "30°", PURPLE, 12))
    g.append(fk.lines(560, 285, ["(b) Delta: line current IA = IAB − ICA",
                                 "two phasors 60° apart: |IA| = √3 × phase current,",
                                 "and IA is 30° behind IAB"], 12))
    write("em4-star-delta-phasors", svg(760, 335, *g))


# ---------------- Dy11 built step by step from the winding diagram ----------------
def fig_dy11_build():
    g = []
    # (a) the three limbs
    for k, ph in enumerate("ABC"):
        x = 55 + k * 78
        col = PH[ph]
        g.append(fk.rbox(x - 6, 52, x + 6, 238, GRAY, fill=GRAY, op=0.3, width=1))
        g.append(zig(x, 62, x, 132, col, n=5, amp=11))
        g.append(zig(x, 158, x, 228, col, n=5, amp=11))
        g.append(fk.dot(x - 17, 62, 3.5, col))
        g.append(fk.dot(x - 17, 158, 3.5, col))
        g.append(fk.ctext(x + 16, 64, ph + "1", col, 11, anchor="start"))
        g.append(fk.ctext(x + 16, 130, ph + "2", col, 11, anchor="start"))
        lo = ph.lower()
        g.append(fk.ctext(x + 16, 160, lo + "1", col, 11, anchor="start"))
        g.append(fk.ctext(x + 16, 226, lo + "2", col, 11, anchor="start"))
    g.append(fk.rbox(43, 42, 223, 52, GRAY, fill=GRAY, op=0.3, width=1))
    g.append(fk.rbox(43, 238, 223, 248, GRAY, fill=GRAY, op=0.3, width=1))
    g.append(fk.note(30, 97, "HV", 11, anchor="end"))
    g.append(fk.note(30, 193, "LV", 11, anchor="end"))
    g.append(fk.lines(135, 272, ["(a) One limb = one colour. HV and LV",
                                 "on a limb: same flux, voltages in phase",
                                 "(dotted end to dotted end)"], 12))
    # (b) HV delta drawn as a triangle
    cx, cy, R = 395, 150, 88
    P = {ph: pol(cx, cy, R, a) for ph, a in zip("ABC", [90, -30, 210])}
    for frm, to, ph, lab in [("B", "A", "A", "A1A2: VAB"), ("C", "B", "B", "B1B2: VBC"), ("A", "C", "C", "C1C2: VCA")]:
        (x1, y1), (x2, y2) = P[frm], P[to]
        g.append(fk.vec(x1, y1, x2, y2, PH[ph], 2.4))
    g.append(fk.ctext(452, 112, "A1A2 = VAB", RED, 12, anchor="start"))
    g.append(fk.ctext(395, 212, "B1B2 = VBC", ORANGE, 12))
    g.append(fk.ctext(338, 112, "C1C2 = VCA", BLUE, 12, anchor="end"))
    for ph, (x, y) in P.items():
        lx, ly = pol(cx, cy, R + 16, {"A": 90, "B": -30, "C": 210}[ph])
        g.append(fk.note(lx, ly, ph, 14, weight="600"))
    g.append(fk.cline(cx, cy, *P["A"], GRAY, 1.2, dash="4 3"))
    g.append(fk.dot(cx, cy, 3, GRAY))
    g.append(fk.ctext(cx + 6, cy + 14, "N (virtual)", GRAY, 11, anchor="start"))
    g.append(fk.lines(395, 272, ["(b) HV delta: draw each winding as a side",
                                 "of the triangle (A at 12 o'clock)"], 12))
    # (c) LV star: each spoke parallel to its limb's HV side
    cx, cy, R = 660, 150, 88
    for ph, a in zip("ABC", [120, 0, 240]):
        x, y = pol(cx, cy, R, a)
        g.append(fk.vec(cx, cy, x, y, PH[ph], 2.4))
        lx, ly = pol(cx, cy, R + 14, a)
        g.append(fk.note(lx, ly, ph.lower(), 14, weight="600"))
    xa, ya = pol(cx, cy, R, 90)
    g.append(fk.cline(cx, cy, xa, ya, GRAY, 1.4, dash="4 3"))
    g.append(fk.ctext(xa + 4, ya - 8, "A (12)", GRAY, 11, anchor="start"))
    g.append(arc(cx, cy, 50, 90, 120, GREEN, 1.8))
    g.append(fk.ctext(cx + 12, cy - 64, "30°", GREEN, 12))
    g.append(fk.lines(660, 272, ["(c) LV star: a parallel to VAB, b to VBC, c to VCA.",
                                 "a sits at 11 o'clock: LV leads by 30°",
                                 "so this is Dy11"], 12))
    write("em4-dy11-build", svg(800, 320, *g))


# ---------------- the six common vector groups ----------------
def _shape(g, cx, cy, kind, hour, color, upper):
    R = 42
    a0 = 90 - 30 * hour
    angs = [a0, a0 - 120, a0 - 240]
    labs = ["A", "B", "C"] if upper else ["a", "b", "c"]
    pts = [pol(cx, cy, R, a) for a in angs]
    if kind == "Y":
        for (x, y) in pts:
            g.append(fk.cline(cx, cy, x, y, color, 2.0))
        g.append(fk.dot(cx, cy, 2.5, color))
    else:
        g.append(fk.polygon(pts, color, None, width=2.0))
        g.append(fk.dot(cx, cy, 2.2, GRAY))
        g.append(fk.cline(cx, cy, *pts[0], GRAY, 1, dash="3 3"))
    for (x, y), lab, a in zip(pts, labs, angs):
        lx, ly = pol(cx, cy, R + 12, a)
        g.append(fk.ctext(lx, ly, lab, color, 12, weight="600"))


def fig_vector_groups():
    g = []
    groups = [("Yy0", "Y", "Y", 0), ("Dd0", "D", "D", 0), ("Yd1", "Y", "D", 1),
              ("Yd11", "Y", "D", 11), ("Dy1", "D", "Y", 1), ("Dy11", "D", "Y", 11)]
    sub = {0: "0°: in phase", 1: "LV lags by 30°", 11: "LV leads by 30°"}
    colr = {0: BLUE, 1: RED, 11: GREEN}
    for i, (name, hv, lv, hr) in enumerate(groups):
        col, row = i % 3, i // 3
        x0, y0 = 15 + col * 262, 15 + row * 175
        g.append(fk.rbox(x0, y0, x0 + 248, y0 + 162, GRAY, r=8, width=1))
        g.append(fk.ctext(x0 + 124, y0 + 16, f"{name}  ({sub[hr]})", colr[hr], 13, weight="600"))
        _shape(g, x0 + 66, y0 + 92, hv, 0, "currentColor", True)
        _shape(g, x0 + 184, y0 + 92, lv, hr, colr[hr], False)
        g.append(fk.note(x0 + 66, y0 + 152, "HV", 11))
        g.append(fk.note(x0 + 184, y0 + 152, f"LV: a at {hr if hr else 12} o'clock", 11))
    write("em4-vector-groups", svg(800, 370, *g))


# ---------------- third harmonics: in phase, and where they can flow ----------------
def fig_third_harmonic():
    g = []
    for k, (oy, title, harm) in enumerate([(40, "fundamentals: 120° apart", 1),
                                            (185, "3rd harmonics: all three in step", 3)]):
        X, Y, parts = fk.axes(55, oy, 250, 90, 0, 360, -1.2, 1.2, "ωt", "")
        g += parts
        for ph, sh, dash, wd in [("A", 0, None, 2.4), ("B", 120, "7 4", 2.0), ("C", 240, "2 3", 2.0)]:
            pts = fk.curve(lambda t: math.sin(math.radians(harm * (t - sh))), 0, 360, X, Y, 180)
            g.append(fk.poly(pts, PH[ph], wd, dash=dash))
        g.append(fk.note(180, oy - 10, title, 12, weight="600"))
    g.append(fk.ctext(60, 152, "A", RED, 12, anchor="start"))
    g.append(fk.ctext(80, 152, "B (dashed)", ORANGE, 12, anchor="start"))
    g.append(fk.ctext(160, 152, "C (dotted)", BLUE, 12, anchor="start"))
    g.append(fk.note(180, 300, "3 × 120° = 360°: the three 3rd harmonics coincide", 12))
    # paths
    def star(cx, cy, col_arrow):
        out = []
        for a in [90, 210, 330]:
            x, y = pol(cx, cy, 60, a)
            xi, yi = pol(cx, cy, 14, a)
            out.append(zig(x, y, xi, yi, "currentColor", n=4, amp=6, width=1.5))
            out.append(fk.cline(xi, yi, cx, cy))
            mx, my = pol(cx, cy, 72, a)
            ex, ey = pol(cx, cy, 44, a)
            out.append(fk.vec(mx, my, ex, ey, col_arrow, 2.0))
        out.append(fk.dot(cx, cy, 3.5))
        return out
    # (i) star, isolated neutral
    g += star(450, 150, RED)
    g.append(fk.ctext(450, 172, "N", "currentColor", 12))
    g.append(fk.ctext(478, 140, "?", RED, 18, weight="700"))
    g.append(fk.lines(450, 245, ["(i) Star, neutral isolated:", "all three push into N at once;",
                                 "no way out, so no 3rd-harmonic", "current can flow"], 12))
    # (ii) delta
    cx, cy, R = 640, 150, 66
    pts = [pol(cx, cy, R, a) for a in [90, -30, 210]]
    for i in range(3):
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % 3]
        g.append(zig(x1 + (x2 - x1) * 0.15, y1 + (y2 - y1) * 0.15, x2 - (x2 - x1) * 0.15, y2 - (y2 - y1) * 0.15,
                     "currentColor", n=5, amp=6, width=1.5))
        g.append(fk.cline(x1, y1, x1 + (x2 - x1) * 0.15, y1 + (y2 - y1) * 0.15))
        g.append(fk.cline(x2 - (x2 - x1) * 0.15, y2 - (y2 - y1) * 0.15, x2, y2))
    g.append(arc(cx, cy + 6, 22, 120, -170, GREEN, 2.0))
    ax, ay = pol(cx, cy + 6, 22, -170)
    g.append(fk.vec(ax + 2, ay - 6, ax, ay, GREEN, 2.0, head=8))
    g.append(fk.lines(640, 245, ["(ii) Delta: the in-step currents", "simply go round the closed loop",
                                 "(a circulating current)"], 12))
    # (iii) star with earthed neutral
    g += star(830, 140, BLUE)
    g.append(fk.cline(830, 140, 830, 196))
    g.append(fk.ground(830, 196))
    g.append(fk.vec(820, 160, 820, 194, BLUE, 2.0))
    g.append(fk.ctext(812, 200, "3 × I3", BLUE, 12, anchor="end"))
    g.append(fk.lines(830, 245, ["(iii) Star, neutral earthed:", "they return through the", "neutral wire"], 12))
    write("em4-third-harmonic", svg(920, 315, *g))


# ---------------- open delta: why each unit runs at 30 degrees ----------------
def fig_vv_phasor():
    g = []
    # (a) circuit
    A, B, C = (150, 60), (240, 215), (60, 215)
    g.append(zig(A[0] + (B[0] - A[0]) * 0.12, A[1] + (B[1] - A[1]) * 0.12, B[0] - (B[0] - A[0]) * 0.12,
                 B[1] - (B[1] - A[1]) * 0.12, RED, n=6, amp=7))
    g.append(fk.cline(*A, A[0] + (B[0] - A[0]) * 0.12, A[1] + (B[1] - A[1]) * 0.12))
    g.append(fk.cline(B[0] - (B[0] - A[0]) * 0.12, B[1] - (B[1] - A[1]) * 0.12, *B))
    g.append(zig(B[0] - 25, B[1], C[0] + 25, C[1], ORANGE, n=6, amp=7))
    g.append(fk.cline(*B, B[0] - 25, B[1]))
    g.append(fk.cline(C[0] + 25, C[1], *C))
    g.append(fk.cline(*C, *A, GRAY, 1.3, dash="5 4"))
    g.append(fk.ctext(78, 130, "no unit", GRAY, 11, anchor="end"))
    for (x, y), lab, dx, dy in [(A, "A", 0, -1), (B, "B", 1, 0.4), (C, "C", -1, 0.4)]:
        g.append(fk.dot(x, y))
        g.append(fk.cline(x, y, x + 40 * dx, y + 40 * dy))
        g.append(fk.note(x + 52 * dx, y + 52 * dy, lab, 14, weight="600"))
    g.append(fk.vec(150, 34, 150, 18, PURPLE, 2.0))
    g.append(fk.ctext(160, 22, "IA flows only in unit AB", PURPLE, 11, anchor="start"))
    g.append(fk.vec(35, 231, 22, 236, PURPLE, 2.0))
    g.append(fk.ctext(16, 252, "IC only in unit BC", PURPLE, 11, anchor="start"))
    g.append(fk.lines(150, 285, ["(a) Each remaining unit carries", "a full LINE current"], 12, weight="600"))
    # (b) phasors at unity power factor
    ox, oy, R = 520, 160, 110
    g.append(fk.vec(ox, oy, *pol(ox, oy, 62, 0), GRAY, 1.6, dash=True))
    g.append(fk.ctext(ox + 66, oy + 12, "VAN", GRAY, 11, anchor="start", italic=True))
    g.append(fk.vec(ox, oy, *pol(ox, oy, R, 30), RED, 2.6))
    g.append(fk.ctext(*pol(ox, oy, R + 18, 30), "VAB", RED, 13, italic=True))
    g.append(fk.vec(ox, oy, *pol(ox, oy, 75, 0), PURPLE, 2.2))
    g.append(fk.ctext(ox + 84, oy - 10, "IA", PURPLE, 13, italic=True))
    g.append(arc(ox, oy, 40, 0, 30, RED))
    g.append(fk.ctext(ox + 50, oy - 14, "30°", RED, 11, anchor="start"))
    g.append(fk.vec(ox, oy, *pol(ox, oy, R, -90), ORANGE, 2.6))
    g.append(fk.ctext(ox - 12, oy + R - 14, "VBC", ORANGE, 13, italic=True, anchor="end"))
    g.append(fk.vec(ox, oy, *pol(ox, oy, 75, -60), PURPLE, 2.2))
    g.append(fk.ctext(*pol(ox, oy, 92, -60), "−IC", PURPLE, 13, italic=True))
    g.append(arc(ox, oy, 46, -90, -60, ORANGE))
    g.append(fk.ctext(ox + 8, oy + 62, "30°", ORANGE, 11, anchor="start"))
    g.append(fk.vec(ox, oy, *pol(ox, oy, R, 150), GRAY, 1.4, dash=True))
    g.append(fk.ctext(*pol(ox, oy, R + 22, 150), "VCA (no unit)", GRAY, 11, italic=True))
    g.append(fk.lines(560, 285, ["(b) Unity-pf load: each unit's current is 30° away",
                                 "from its own voltage, so each runs at pf 0.866"], 12, weight="600"))
    write("em4-vv-phasor", svg(760, 315, *g))


# ---------------- Scott (T) connection ----------------
def fig_scott():
    g = []
    B, C, M, A = (60, 220), (280, 220), (170, 220), (170, 60)
    g.append(zig(80, 220, 260, 220, PURPLE, n=9, amp=7))
    g.append(fk.cline(*B, 80, 220, PURPLE))
    g.append(fk.cline(260, 220, *C, PURPLE))
    g.append(zig(170, 80, 170, 210, TEAL, n=6, amp=7))
    g.append(fk.cline(*A, 170, 80, TEAL))
    g.append(fk.cline(170, 210, *M, TEAL))
    for (x, y), lab in [(A, "A"), (B, "B"), (C, "C")]:
        g.append(fk.dot(x, y))
        g.append(fk.note(x + (-14 if lab == "B" else 14 if lab == "C" else 0), y - (14 if lab == "A" else -16), lab, 14, weight="600"))
    g.append(fk.dot(*M))
    g.append(fk.note(182, 236, "M (centre tap)", 11, anchor="start"))
    g.append(fk.ctext(184, 120, "teaser primary", TEAL, 12, anchor="start"))
    g.append(fk.ctext(184, 136, "0.866 N turns", TEAL, 12, anchor="start"))
    g.append(fk.ctext(170, 252, "main primary: N turns, tapped at the middle", PURPLE, 12))
    g.append(fk.lines(170, 285, ["(a) Two single-phase units joined in a T.",
                                 "Each has a secondary of equal turns."], 12, weight="600"))
    # (b) phasors
    ox, oy, s = 470, 225, 190
    PB, PC = (ox, oy), (ox + s, oy)
    PA = (ox + s / 2, oy - s * math.sqrt(3) / 2)
    PM = (ox + s / 2, oy)
    g.append(fk.polygon([PA, PB, PC], GRAY, None, width=1.2))
    g.append(fk.vec(*PB, *PC, PURPLE, 2.6))
    g.append(fk.vec(*PM, *PA, TEAL, 2.6))
    for (x, y), lab, dx, dy in [(PA, "A", 0, -14), (PB, "B", -12, 8), (PC, "C", 12, 8), (PM, "M", 0, 16)]:
        g.append(fk.note(x + dx, y + dy, lab, 13, weight="600"))
    g.append(fk.rbox(PM[0], PM[1] - 12, PM[0] + 12, PM[1], "currentColor", width=1))
    g.append(fk.ctext(ox + s / 2 + 30, oy - 150, "VMA = 0.866 VL (teaser)", TEAL, 12, anchor="start"))
    g.append(fk.ctext(ox + s * 0.8, oy + 34, "VBC = VL (main)", PURPLE, 12))
    g.append(fk.lines(565, 285, ["(b) MA is at right angles to BC:",
                                 "the two outputs are 90° apart (two-phase)"], 12, weight="600"))
    write("em4-scott", svg(780, 315, *g))


# ---------------- three-winding transformer and its star equivalent ----------------
def fig_three_winding():
    g = []
    g.append(fk.rbox(60, 40, 76, 220, GRAY, fill=GRAY, op=0.3, width=1))
    for (y1, y2, col, lab) in [(48, 100, RED, "1 primary"), (110, 160, BLUE, "2 secondary"), (170, 212, GREEN, "3 tertiary (Δ)")]:
        g.append(fk.rbox(46, y1, 90, y2, col, fill=col, op=0.3))
        g.append(fk.ctext(100, (y1 + y2) / 2, lab, col, 12, anchor="start"))
    g.append(fk.lines(110, 250, ["(a) Three windings", "on the same limb"], 12, weight="600"))
    # (b) star equivalent
    S = (470, 115)
    ends = {"1": (290, 60), "2": (650, 60), "3": (470, 210)}
    cols = {"1": RED, "2": BLUE, "3": GREEN}
    for k, (x, y) in ends.items():
        ax, ay = x + (S[0] - x) * 0.3, y + (S[1] - y) * 0.3
        bx, by = x + (S[0] - x) * 0.7, y + (S[1] - y) * 0.7
        g.append(fk.cline(x, y, ax, ay))
        g.append(zig(ax, ay, bx, by, cols[k], n=5, amp=7, width=2.2))
        g.append(fk.cline(bx, by, S[0], S[1]))
        mx, my = (ax + bx) / 2, (ay + by) / 2
        off = {"1": (-6, 22), "2": (6, 22), "3": (24, 0)}[k]
        g.append(fk.ctext(mx + off[0], my + off[1], "Z" + k, cols[k], 13, italic=True, weight="600",
                          anchor="start" if k == "3" else "middle"))
        g.append(fk.circle(x, y, 4))
        lab = {"1": (x - 10, y, "end"), "2": (x + 10, y, "start"), "3": (x + 12, y, "start")}[k]
        g.append(fk.ctext(lab[0], lab[1], "terminal " + k, cols[k], 12, anchor=lab[2]))
    g.append(fk.dot(*S))
    g.append(fk.lines(470, 250, ["(b) Star equivalent: a test between terminals 1 and 2 (3 open) sees Z1 + Z2"], 12, weight="600"))
    write("em4-three-winding", svg(760, 270, *g))


# ---------------- parallel operation: polarity ----------------
def _branch(g, x, top, bot, flip, zlab, elab):
    g.append(fk.cline(x, top, x, top + 18))
    g.append(fk.rbox(x - 12, top + 18, x + 12, top + 58, "currentColor", fill=GRAY, op=0.2))
    g.append(fk.ctext(x + 18, top + 38, zlab, "currentColor", 12, anchor="start", italic=True))
    g.append(fk.cline(x, top + 58, x, 140))
    g.append(fk.circle(x, 162, 22))
    up, dn = ("+", "−") if not flip else ("−", "+")
    g.append(fk.note(x, 150, up, 14, weight="700"))
    g.append(fk.note(x, 175, dn, 14, weight="700"))
    g.append(fk.ctext(x + 28, 162, elab, "currentColor", 12, anchor="start", italic=True))
    g.append(fk.cline(x, 184, x, bot))


def fig_polarity_loop():
    g = []
    for k, (x0, flip, title, res, col) in enumerate([
            (30, False, "(a) Correct polarity", ["round the loop: E − E = 0", "no current"], GREEN),
            (380, True, "(b) One secondary reversed", ["round the loop: E + E = 2E", "huge current (a dead short)"], RED)]):
        top, bot = 50, 230
        xa, xb = x0 + 60, x0 + 200
        g.append(fk.cline(xa, top, xb, top))
        g.append(fk.cline(xa, bot, xb, bot))
        g.append(fk.cline(xb, top, xb + 60, top))
        g.append(fk.cline(xb, bot, xb + 60, bot))
        g.append(fk.ctext(xb + 64, top, "to load", "currentColor", 11, anchor="start"))
        _branch(g, xa, top, bot, False, "Z1", "E")
        _branch(g, xb, top, bot, flip, "Z2", "E")
        cx, cy = (xa + xb) / 2, 140
        if flip:
            g.append(arc(cx, cy, 30, 200, -110, RED, 2.2))
            ex, ey = pol(cx, cy, 30, -110)
            g.append(fk.vec(ex - 7, ey - 3, ex, ey, RED, 2.2, head=8))
            g.append(fk.ctext(cx, cy, "Ic", RED, 13, italic=True, weight="600"))
        g.append(fk.ctext((xa + xb) / 2 + 30, 18, title, col, 13, weight="600"))
        g.append(fk.lines((xa + xb) / 2 + 30, 258, res, 12, color=col))
    write("em4-polarity-loop", svg(740, 285, *g))


# ---------------- load share + circulating current ----------------
def fig_share_superpose():
    g = []
    top, bot = 50, 250
    xs = [70, 230, 390]
    g.append(fk.cline(xs[0], top, xs[2], top))
    g.append(fk.cline(xs[0], bot, xs[2], bot))
    for x, z, e in [(xs[0], "Z1", "E1"), (xs[1], "Z2", "E2")]:
        g.append(fk.cline(x, top, x, top + 20))
        g.append(fk.rbox(x - 12, top + 20, x + 12, top + 62, "currentColor", fill=GRAY, op=0.2))
        g.append(fk.ctext(x - 18, top + 41, z, "currentColor", 13, anchor="end", italic=True))
        g.append(fk.cline(x, top + 62, x, 150))
        g.append(fk.circle(x, 172, 22))
        g.append(fk.note(x, 161, "+", 14, weight="700"))
        g.append(fk.note(x, 184, "−", 14, weight="700"))
        g.append(fk.ctext(x - 28, 172, e, "currentColor", 13, anchor="end", italic=True))
        g.append(fk.cline(x, 194, x, bot))
    x = xs[2]
    g.append(fk.cline(x, top, x, 120))
    g.append(fk.rbox(x - 14, 120, x + 14, 180, "currentColor", fill=GRAY, op=0.2))
    g.append(fk.ctext(x + 20, 150, "load", "currentColor", 12, anchor="start"))
    g.append(fk.cline(x, 180, x, bot))
    g.append(fk.vec(x + 14, 70, x + 14, 112, PURPLE, 2.0))
    g.append(fk.ctext(x + 22, 90, "I", PURPLE, 13, anchor="start", italic=True))
    # blue load-share arrows
    for xx, lab in [(xs[0], "I Z2/(Z1+Z2)"), (xs[1], "I Z1/(Z1+Z2)")]:
        g.append(fk.vec(xx + 30, 128, xx + 30, 92, BLUE, 2.0))
    g.append(fk.ctext(xs[0] + 36, 100, "share", BLUE, 11, anchor="start"))
    g.append(fk.ctext(xs[1] + 36, 100, "share", BLUE, 11, anchor="start"))
    # red circulating loop
    cx, cy = (xs[0] + xs[1]) / 2, 165
    g.append(arc(cx, cy, 34, 200, -110, RED, 2.2))
    ex, ey = pol(cx, cy, 34, -110)
    g.append(fk.vec(ex - 7, ey - 3, ex, ey, RED, 2.2, head=8))
    g.append(fk.ctext(cx, cy, "Ic", RED, 13, italic=True, weight="600"))
    tx = 470
    g.append(fk.ctext(tx, 70, "Load share (blue): the load current I", BLUE, 12, anchor="start"))
    g.append(fk.ctext(tx, 88, "divides like a current divider.", BLUE, 12, anchor="start"))
    g.append(fk.ctext(tx, 120, "Circulating current (red), only if E1 ≠ E2:", RED, 12, anchor="start"))
    g.append(fk.ctext(tx, 138, "Ic = (E1 − E2)/(Z1 + Z2), round the loop.", RED, 12, anchor="start"))
    g.append(fk.ctext(tx, 175, "I1 = I Z2/(Z1+Z2) + Ic", PURPLE, 13, anchor="start", weight="600"))
    g.append(fk.ctext(tx, 197, "I2 = I Z1/(Z1+Z2) − Ic", PURPLE, 13, anchor="start", weight="600"))
    g.append(fk.ctext(tx, 228, "The unit with the higher open-circuit", "currentColor", 12, anchor="start"))
    g.append(fk.ctext(tx, 244, "voltage takes the extra current.", "currentColor", 12, anchor="start"))
    write("em4-share-superpose", svg(780, 270, *g))


# ---------------- vector-group mismatch ----------------
def fig_group_mismatch():
    g = []
    ox, oy, R = 170, 210, 150
    p11 = pol(ox, oy, R, 120)
    p1 = pol(ox, oy, R, 60)
    g.append(fk.cline(ox, oy, *pol(ox, oy, R + 10, 90), GRAY, 1.2, dash="4 3"))
    g.append(fk.ctext(ox, oy - R - 18, "HV at 12", GRAY, 11))
    g.append(fk.vec(ox, oy, *p11, GREEN, 2.6))
    g.append(fk.ctext(p11[0] - 10, p11[1] - 10, "E1 (Yd11)", GREEN, 12, anchor="end"))
    g.append(fk.vec(ox, oy, *p1, RED, 2.6))
    g.append(fk.ctext(p1[0] + 10, p1[1] - 10, "E2 (Yd1)", RED, 12, anchor="start"))
    g.append(fk.vec(p1[0], p1[1], p11[0] + 2, p11[1], PURPLE, 2.6))
    g.append(fk.ctext(ox, p1[1] - 14, "E1 − E2", PURPLE, 13, weight="600"))
    g.append(arc(ox, oy, 46, 60, 120, "currentColor"))
    g.append(fk.ctext(ox, oy - 60, "60°", "currentColor", 12))
    g.append(fk.note(ox, 240, "a triangle with two sides E and a 60° angle", 12))
    g.append(fk.note(ox, 256, "is equilateral: |E1 − E2| = E = 1 pu", 12))
    tx = 380
    g.append(fk.note(tx, 50, "Size of the difference: |E1 − E2| = 2E sin(θ/2)", 13, anchor="start", weight="600"))
    rows = [("θ (shift between LVs)", "|E1 − E2|", "Ic with 5 % + 5 %"),
            ("30° (Yy0 with Yd1)", "0.52 pu", "5.2 × full load"),
            ("60° (Yd1 with Yd11)", "1.00 pu", "10 × full load"),
            ("180° (Yy0 with Yy6)", "2.00 pu", "20 × full load")]
    for i, (a, b, c) in enumerate(rows):
        y = 90 + i * 30
        w = "600" if i == 0 else None
        g.append(fk.note(tx, y, a, 12, anchor="start", weight=w))
        g.append(fk.note(tx + 190, y, b, 12, anchor="start", weight=w))
        g.append(fk.note(tx + 270, y, c, 12, anchor="start", weight=w, color=RED if i else "currentColor"))
    g.append(fk.cline(tx, 103, tx + 400, 103, GRAY, 1))
    g.append(fk.note(tx, 222, "Ic = |E1 − E2| / (Z1 + Z2), in per unit", 12, anchor="start"))
    write("em4-group-mismatch", svg(800, 270, *g))


# ---------------- equal and unequal X/R ----------------
def fig_xr_phasor():
    g = []
    for k, (ox, title, a1, a2, res) in enumerate([
            (40, "(a) Same X/R: currents in step", -37, -37, ["|I| = |I1| + |I2|", "no capacity wasted"]),
            (420, "(b) Different X/R: currents apart", -20, -55, ["|I| < |I1| + |I2|", "more current, more copper loss"])]):
        oy = 70
        g.append(fk.vec(ox, oy, ox + 300, oy, "currentColor", 1.6))
        g.append(fk.ctext(ox + 306, oy, "V", "currentColor", 13, anchor="start", italic=True))
        p1 = pol(ox, oy, 130, a1)
        g.append(fk.vec(ox, oy, *p1, BLUE, 2.4))
        p2 = (p1[0] + 110 * math.cos(math.radians(a2)), p1[1] - 110 * math.sin(math.radians(a2)))
        g.append(fk.vec(p1[0], p1[1], *p2, ORANGE, 2.4))
        if k == 0:
            g.append(fk.vec(ox - 8, oy + 12, p2[0] - 8, p2[1] + 12, PURPLE, 2.0))
        else:
            g.append(fk.vec(ox, oy, *p2, PURPLE, 2.0, dash=True))
        g.append(fk.ctext((ox + p1[0]) / 2 + 6, (oy + p1[1]) / 2 - 12, "I1", BLUE, 13, italic=True))
        g.append(fk.ctext((p1[0] + p2[0]) / 2 + 12, (p1[1] + p2[1]) / 2 - 8, "I2", ORANGE, 13, italic=True))
        g.append(fk.ctext((ox + p2[0]) / 2 - 16, (oy + p2[1]) / 2 + 12, "I", PURPLE, 13, italic=True))
        g.append(fk.note(ox + 160, 30, title, 13, weight="600"))
        g.append(fk.lines(ox + 160, 270, res, 12))
    write("em4-xr-phasor", svg(800, 305, *g))


# ---------------- autotransformer: where the copper goes ----------------
def fig_auto_copper():
    g = []
    sc_l, sc_t = 2.0, 1.0   # px per turn, px per ampere
    N1, N2, I1, I2 = 100, 80, 10.0, 12.5
    def bar(x, y, n, i, col, lab, val):
        g.append(fk.rbox(x, y, x + n * sc_l, y + i * sc_t * 1.6, col, fill=col, op=0.4))
        g.append(fk.ctext(x + n * sc_l + 10, y + i * sc_t * 0.8, lab, col, 12, anchor="start"))
        g.append(fk.ctext(x + n * sc_l + 10, y + i * sc_t * 0.8 + 16, val, col, 11, anchor="start"))
    g.append(fk.note(190, 22, "(a) Two-winding transformer", 13, weight="600"))
    bar(30, 50, N1, I1, BLUE, "primary: N1 turns × I1", "100 × 10 = 1000")
    bar(30, 110, N2, I2, RED, "secondary: N2 turns × I2", "80 × 12.5 = 1000")
    g.append(fk.note(190, 175, "copper grows as turns × current: total 2000", 12))
    g.append(fk.note(590, 22, "(b) Autotransformer, same job", 13, weight="600"))
    bar(430, 50, N1 - N2, I1, ORANGE, "series part: (N1 − N2) × I1", "20 × 10 = 200")
    bar(430, 110, N2, I2 - I1, PURPLE, "common part: N2 × (I2 − I1)", "80 × 2.5 = 200")
    g.append(fk.note(590, 175, "total 400 = (1 − k) × 2000, with k = 0.8", 12))
    g.append(fk.note(400, 212, "Bar length = turns, bar thickness = current, bar area = copper.", 12))
    g.append(fk.note(400, 230, "Example: 200 V from 250 V (k = 0.8), 2.5 kVA output.", 12))
    write("em4-auto-copper", svg(800, 245, *g))


# ---------------- autotransformer: additive and subtractive ----------------
def fig_auto_four_ways():
    g = []
    for k, (x0, title, dot_top_series, vtxt, col) in enumerate([
            (30, "(a) Additive: dots at the same end", True, "V(series) + V(common)", GREEN),
            (420, "(b) Subtractive: dots meet at the joint", False, "V(common) − V(series)", RED)]):
        x = x0 + 140
        top, mid, bot = 50, 115, 245
        g.append(zig(x, top, x, mid, ORANGE, n=4, amp=9))
        g.append(zig(x, mid, x, bot, PURPLE, n=8, amp=9))
        g.append(fk.dot(x, mid))
        g.append(fk.dot(x - 18, top + 4 if dot_top_series else mid - 6, 3.5, ORANGE))
        g.append(fk.dot(x - 18, mid + 6, 3.5, PURPLE))
        g.append(fk.ctext(x + 16, (top + mid) / 2, "series winding", ORANGE, 12, anchor="start"))
        g.append(fk.ctext(x + 16, (mid + bot) / 2, "common winding", PURPLE, 12, anchor="start"))
        g.append(fk.cline(x, top, x - 90, top))
        g.append(fk.cline(x, bot, x - 90, bot))
        g.append(fk.circle(x - 94, top, 4))
        g.append(fk.circle(x - 94, bot, 4))
        g.append(fk.cline(x, mid, x + 160, mid))
        g.append(fk.cline(x, bot, x + 160, bot))
        g.append(fk.circle(x + 164, mid, 4))
        g.append(fk.circle(x + 164, bot, 4))
        g.append(fk.ctext(x - 98, (top + bot) / 2 - 8, "outer", col, 12, anchor="end"))
        g.append(fk.ctext(x - 98, (top + bot) / 2 + 8, "terminals", col, 12, anchor="end"))
        g.append(fk.ctext(x + 168, (mid + bot) / 2, "V(common)", PURPLE, 12, anchor="start"))
        g.append(fk.note(x + 40, 18, title, 13, weight="600", color=col))
        g.append(fk.ctext(x + 40, 272, "across the outer terminals: " + vtxt, col, 12))
    write("em4-auto-four-ways", svg(820, 290, *g))


# ---------------- autotransformer: loss of isolation ----------------
def fig_auto_danger():
    g = []
    for k, (x0, broken, title) in enumerate([(30, False, "(a) Healthy: 240 V out"),
                                              (420, True, "(b) Common part broken: about 2400 V out")]):
        x = x0 + 130
        top, tap, bot = 50, 205, 245
        g.append(zig(x, top, x, tap, "currentColor", n=8, amp=9))
        if broken:
            g.append(zig(x, tap, x, 222, "currentColor", n=1, amp=9))
            g.append(zig(x, 232, x, bot, "currentColor", n=1, amp=9))
            g.append(fk.ctext(x + 18, 227, "break", RED, 13, anchor="start", weight="700"))
            g.append(fk.cline(x - 8, 221, x + 8, 233, RED, 2.4))
            g.append(fk.cline(x + 8, 221, x - 8, 233, RED, 2.4))
        else:
            g.append(zig(x, tap, x, bot, "currentColor", n=2, amp=9))
        g.append(fk.dot(x, tap))
        g.append(fk.cline(x, top, x - 80, top))
        g.append(fk.cline(x, bot, x - 80, bot))
        g.append(fk.circle(x - 84, top, 4))
        g.append(fk.circle(x - 84, bot, 4))
        g.append(fk.ctext(x - 88, (top + bot) / 2, "2400 V in", "currentColor", 12, anchor="end"))
        g.append(fk.cline(x, tap, x + 140, tap, RED if broken else "currentColor", 2.0 if broken else 1.6))
        g.append(fk.cline(x, bot, x + 140, bot))
        g.append(fk.circle(x + 144, tap, 4))
        g.append(fk.circle(x + 144, bot, 4))
        g.append(fk.ctext(x + 150, (tap + bot) / 2, "240 V load" if not broken else "≈ 2400 V!", RED if broken else GREEN,
                          12, anchor="start", weight="600"))
        g.append(fk.note(x + 30, 20, title, 13, weight="600", color=RED if broken else GREEN))
        if broken:
            g.append(fk.ctext(x + 20, 120, "no current, no drop:", RED, 12, anchor="start"))
            g.append(fk.ctext(x + 20, 136, "the tap sits at the top", RED, 12, anchor="start"))
            g.append(fk.ctext(x + 20, 152, "terminal's potential", RED, 12, anchor="start"))
    write("em4-auto-danger", svg(820, 275, *g))

FIGS = {
    "em4-star-delta": fig_star_delta,
    "em4-clock": fig_clock,
    "em4-open-delta": fig_open_delta,
    "em4-parallel": fig_parallel,
    "em4-auto": fig_auto,
    "em4-auto-reconnect": fig_auto_reconnect,
    "em4-bank-vs-core": fig_bank_vs_core,
    "em4-star-delta-phasors": fig_star_delta_phasors,
    "em4-dy11-build": fig_dy11_build,
    "em4-vector-groups": fig_vector_groups,
    "em4-third-harmonic": fig_third_harmonic,
    "em4-vv-phasor": fig_vv_phasor,
    "em4-scott": fig_scott,
    "em4-three-winding": fig_three_winding,
    "em4-polarity-loop": fig_polarity_loop,
    "em4-share-superpose": fig_share_superpose,
    "em4-group-mismatch": fig_group_mismatch,
    "em4-xr-phasor": fig_xr_phasor,
    "em4-auto-copper": fig_auto_copper,
    "em4-auto-four-ways": fig_auto_four_ways,
    "em4-auto-danger": fig_auto_danger,
}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
