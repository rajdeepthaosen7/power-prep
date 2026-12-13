"""Concept figures for Power Systems (protection).
Run: python3 build_figures.py [keys]. Lines and text use currentColor (day and night mode).
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import arrow_head, drawing_svg, plot, svg, text  # noqa: E402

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




def fig_zones():
    o = []
    y = 100
    xs = [70, 230, 420, 590]
    o.append(circle(40, y, 20)); o.append(ctext(40, y, "G", "currentColor", 12, italic=False))
    o.append(line(60, y, 650, y))
    for x in (150, 330, 510):
        o.append(f'<rect x="{x - 8}" y="{y - 8}" width="16" height="16" stroke="currentColor" fill="white" stroke-width="1.6"/>')
    o.append(circle(240, y, 14)); o.append(circle(256, y, 14)); o.append(ctext(248, y - 30, "transformer", "currentColor", 11, italic=False))
    o.append(line(420, y - 30, 420, y + 30, 'stroke="currentColor" stroke-width="5"')); o.append(ctext(420, y - 40, "bus", "currentColor", 11, italic=False))
    for x1, x2, col, lab in [(15, 165, RED, "generator zone"), (135, 345, BLUE, "transformer zone"), (315, 525, GREEN, "bus zone"), (495, 660, PURPLE, "line zone")]:
        o.append(f'<rect x="{x1}" y="{y - 52 if col in (RED, GREEN) else y - 44}" width="{x2 - x1}" height="{104 if col in (RED, GREEN) else 88}" rx="10" stroke="{col}" fill="none" stroke-width="1.6" stroke-dasharray="6 4"/>')
        o.append(ctext((x1 + x2) / 2, y + 70, lab, col, 12, italic=False))
    o.append(ctext(340, 200, "zones overlap at every breaker (small squares), so no part is left unprotected", "currentColor", 12, italic=False))
    write("c-ps15-zones", svg(680, 215, "\n".join(o)))


def fig_idmt():
    ms = [1.3 + i * 0.187 for i in range(101)]
    def curve(k, a): return [(m, min(k / (m ** a - 1), 9.8)) for m in ms]
    a = plot([curve(0.14, 0.02), curve(13.5, 1), curve(80, 2)], xmax=20.5, xmin=0, ymin=0, ymax=10, w=640, h=300,
             xlabel="PSM", ylabel="time (s)", left=55, xticks=[(10, "10"), (20, "20")],
             notes=[(10.5, 3.6, "normal inverse (IDMT)", "start"), (6.5, 1.6, "very inverse", "start"), (2.6, 0.6, "extremely inverse", "start"),
                    (4, 9.0, "higher current (plug setting multiplier) → faster trip", "start")])
    write("c-ps15-idmt", svg(690, 310, a))


def fig_mho():
    o = []
    ox, oy = 200, 250
    o.append(vec(ox - 150, oy, ox + 320, oy, "currentColor", 1.2, head=7)); o.append(vec(ox, oy + 30, ox, 15, "currentColor", 1.2, head=7))
    o.append(ctext(ox + 325, oy, "R", "currentColor", 13, anchor="start")); o.append(ctext(ox + 8, 18, "X", "currentColor", 13, anchor="start"))
    ang = math.radians(75)
    for reach, col, lab in [(110, RED, "zone 1 (80–90 % of line, instant)"), (165, ORANGE, "zone 2 (about 120 %, delayed)"), (230, BLUE, "zone 3 (backup, longer delay)")]:
        cx, cy = ox + reach / 2 * math.cos(ang), oy - reach / 2 * math.sin(ang)
        o.append(circle(cx, cy, reach / 2, f'stroke="{col}" fill="none" stroke-width="1.8"'))
        o.append(ctext(ox + 150, oy - reach * 0.95 + 40, lab, col, 12, anchor="start", italic=False))
    lx, ly = ox + 200 * math.cos(ang), oy - 200 * math.sin(ang)
    o.append(line(ox, oy, lx, ly, 'stroke="currentColor" stroke-width="2.4"')); o.append(ctext(lx - 6, ly, "line impedance", "currentColor", 11, anchor="end", italic=False))
    o.append(ctext(ox + 160, oy + 26, "mho relay: trips when the measured Z falls inside its circle", "currentColor", 12, italic=False))
    write("c-ps15-mho", svg(620, 290, "\n".join(o)))


def fig_diff():
    o = []
    y = 70
    o.append(line(20, y, 600, y))
    o.append(f'<rect x="230" y="{y - 30}" width="160" height="60" rx="6" stroke="currentColor" fill="{ORANGE}" fill-opacity="0.15" stroke-width="1.6"/>')
    o.append(ctext(310, y, "protected unit", "currentColor", 12, italic=False))
    for x in (130, 490):
        o.append(f'<ellipse cx="{x}" cy="{y}" rx="10" ry="22" stroke="currentColor" fill="none" stroke-width="1.6"/>')
        o.append(ctext(x, y - 34, "CT", "currentColor", 11, italic=False))
    o.append(vec(40, y - 14, 100, y - 14, GREEN, 1.8)); o.append(ctext(70, y - 26, "I1 in", GREEN, 11, italic=False))
    o.append(vec(520, y - 14, 580, y - 14, GREEN, 1.8)); o.append(ctext(550, y - 26, "I2 out", GREEN, 11, italic=False))
    o.append(line(130, y + 22, 130, 170)); o.append(line(490, y + 22, 490, 170)); o.append(line(130, 170, 490, 170))
    o.append(line(310, 170, 310, 195)); o.append(f'<rect x="290" y="195" width="40" height="30" stroke="{RED}" fill="none" stroke-width="1.8"/>')
    o.append(ctext(310, 210, "R", RED, 13, italic=False)); o.append(line(310, 225, 310, 245))
    o.append(ctext(345, 210, "relay sees I1 − I2", RED, 12, anchor="start", italic=False))
    o.append(ctext(310, 265, "healthy or outside fault: I1 = I2, relay current 0; inside fault: I1 ≠ I2, relay trips", "currentColor", 12, italic=False))
    write("c-ps15-diff", svg(620, 280, "\n".join(o)))


FIGS = {"c-ps15-zones": fig_zones, "c-ps15-idmt": fig_idmt, "c-ps15-mho": fig_mho, "c-ps15-diff": fig_diff}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)


# ---------------------------------------------------------------------------
# Figures for the full rewrite (shared figkit helpers)
# ---------------------------------------------------------------------------
from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, cline, coil_v,  # noqa: E402,F811
                    dot, lines, note, path, poly, polygon, rbox, tbox)
from figkit import circle as fcircle  # noqa: E402
from figkit import vec as fvec  # noqa: E402

save = write
RAD = math.radians


def bolt(x, y1, y2, color=RED):
    m = (y1 + y2) / 2
    return poly([(x, y1), (x - 10, m - 4), (x + 8, m + 4), (x, y2)], color, 2.6)


# The protection chain: CT, relay, trip coil, breaker
g = []
y = 70
g.append(cline(20, y, 470, y, CC, 2.4))
g.append(cline(530, y, 640, y, CC, 2.4))
# breaker contacts (open position shown dashed)
g.append(poly([(470, y), (500, y - 22)], CC, 2.4))
g.append(dot(470, y, 4))
g.append(dot(530, y, 4))
g.append(note(500, y - 34, "circuit breaker", 12, weight="bold"))
g.append(bolt(615, y + 4, y + 44))
g.append(note(615, y + 62, "fault", 12, color=RED))
# CT
g.append(fcircle(110, y, 14, CC, width=2))
g.append(note(110, y - 24, "CT", 12, weight="bold"))
g.append(cline(110, y + 14, 110, 150))
g.append(cline(110, 150, 190, 150))
g.append(tbox(190, 128, 290, 172, ["relay", "(compares I", "with setting)"], BLUE, fill=BLUE, size=11))
g.append(note(150, 142, "5 A side", 11, color=GRAY))
# trip circuit
g.append(fvec(290, 140, 336, 140, BLUE, 1.4))
g.append(cline(316, 150, 330, 150))
g.append(poly([(330, 150), (352, 138)], CC, 2))
g.append(dot(330, 150, 3))
g.append(dot(356, 150, 3))
g.append(note(343, 128, "relay contact", 11, color=BLUE, anchor="start"))
g.append(cline(356, 150, 430, 150))
g.append(tbox(430, 130, 510, 170, ["trip coil"], ORANGE, fill=ORANGE, size=12))
g.append(cline(510, 150, 560, 150))
g.append(cline(560, 150, 560, 205))
g.append(cline(316, 205, 560, 205))
g.append(cline(316, 205, 316, 150))
g.append(cline(455, 196, 455, 214, CC, 2.4))
g.append(cline(465, 200, 465, 210, CC, 2.4))
g.append(note(460, 232, "station battery (DC)", 11, color=GRAY))
g.append(fvec(470, 128, 490, 88, ORANGE, 2))
g.append(note(470, 108, "pulls the latch", 11, color=ORANGE, anchor="end"))
g.append(lines(330, 268, ["1. CT makes a small copy of the line current.  2. Relay decides: fault or not?",
                          "3. Relay contact closes the DC trip circuit.  4. Trip coil releases the breaker, which breaks the current."],
               12, gap=17))
save("c-ps15-chain", svg(660, 300, *g))


# Time grading of overcurrent relays on a radial feeder
g = []
ys = 50
xs = {"A": 90, "B": 260, "C": 430, "D": 600}
g.append(fcircle(40, ys, 16, CC, width=1.8))
g.append(note(40, ys + 4, "G", 12))
g.append(cline(56, ys, 640, ys, CC, 2.2))
for k, x in xs.items():
    g.append(cline(x, ys - 16, x, ys + 16, CC, 4))
    g.append(note(x, ys - 22, k, 12, weight="bold"))
for name, x, col in (("R1", 90, BLUE), ("R2", 260, GREEN), ("R3", 430, RED)):
    g.append(rbox(x + 6, ys + 6, x + 36, ys + 28, col, fill=col, r=3))
    g.append(note(x + 21, ys + 21, name, 11, color=col, weight="bold"))
ox, oy = 90, 300
g.append(fvec(ox, oy, 640, oy, CC, 1.4))
g.append(fvec(ox, oy, ox, 115, CC, 1.4))
g.append(note(645, oy + 4, "distance", 12, anchor="start", italic=True))
g.append(note(ox - 8, 112, "time (s)", 12, italic=True, anchor="end"))
sc = 140
for t, x, col, lab in ((1.0, 90, BLUE, "R1: 1.0 s"), (0.6, 260, GREEN, "R2: 0.6 s"), (0.2, 430, RED, "R3: 0.2 s")):
    yy = oy - t * sc
    g.append(cline(x, yy, 620, yy, col, 3))
    g.append(note(x + 4, yy - 9, lab, 12, color=col, anchor="start", weight="bold"))
    g.append(note(ox - 6, yy + 4, f"{t}", 11, anchor="end"))
g.append(fvec(560, oy - 0.2 * sc, 560, oy - 0.6 * sc, GRAY, 1.4))
g.append(note(566, oy - 0.4 * sc + 4, "0.4 s margin", 11, color=GRAY, anchor="start"))
g.append(note(365, oy + 24, "fault beyond C: R3 trips at 0.2 s; R2 and R1 wait, ready as back-up", 12))
save("c-ps15-grading", svg(730, 340, *g))


# Directional relay: forward and reverse fault phasors
g = []


def ang(cx, cy, mag, deg, color, width=2.6):
    a = RAD(deg)
    return fvec(cx, cy, cx + mag * math.cos(a), cy - mag * math.sin(a), color, width)


for cx, title, ideg, verdict, vcol in ((170, "fault in front of the relay", -70, "trip", GREEN),
                                        (490, "fault behind the relay", 110, "block", RED)):
    cy = 150
    pts = [(cx, cy)]
    for d in range(-160, 21, 5):
        pts.append((cx + 105 * math.cos(RAD(d)), cy - 105 * math.sin(RAD(d))))
    g.append(polygon(pts, GREEN, fill=GREEN, op=0.12, width=0.8))
    g.append(note(title and cx, 30, title, 13, weight="bold"))
    g.append(ang(cx, cy, 110, 0, BLUE))
    g.append(note(cx + 122, cy + 4, "V", 13, color=BLUE, weight="bold", anchor="start"))
    g.append(ang(cx, cy, 85, ideg, RED))
    a = RAD(ideg)
    g.append(note(cx + 100 * math.cos(a), cy - 100 * math.sin(a) + 4, "I", 13, color=RED, weight="bold"))
    g.append(note(cx, 296, verdict, 14, color=vcol, weight="bold"))
g.append(note(250, 200, "trip region", 11, color=GREEN))
g.append(note(570, 200, "trip region", 11, color=GREEN))
g.append(note(170, 268, "I lags V by about 70°", 11))
g.append(note(490, 268, "I has turned round by 180°", 11))
save("c-ps15-direction", svg(660, 310, *g))


# Arc resistance: mho under-reaches, reactance relay does not
g = []
ox, oy = 200, 300
g.append(fvec(ox - 60, oy, 530, oy, CC, 1.4))
g.append(fvec(ox, oy + 20, ox, 50, CC, 1.4))
g.append(note(538, oy + 4, "R", 13, anchor="start", italic=True))
g.append(note(ox - 10, 52, "X", 13, anchor="end", italic=True))
Lz, th = 220, RAD(75)
ex, ey = ox + Lz * math.cos(th), oy - Lz * math.sin(th)
g.append(cline(ox, oy, ex, ey, CC, 2.4))
g.append(note(ex + 6, ey, "line impedance", 11, anchor="start"))
rr = 0.4 * Lz
ccx, ccy = ox + rr * math.cos(th), oy - rr * math.sin(th)
g.append(fcircle(ccx, ccy, rr, RED, width=2.2))
g.append(note(ccx - rr - 6, ccy, "mho (zone 1)", 12, color=RED, anchor="end"))
xset = oy - 0.8 * Lz * math.sin(th)
g.append(cline(ox - 50, xset, 510, xset, BLUE, 2.2, dash="6 4"))
g.append(note(512, xset - 10, "reactance relay setting", 12, color=BLUE, anchor="end"))
fx, fy = ox + 0.62 * Lz * math.cos(th), oy - 0.62 * Lz * math.sin(th)
g.append(dot(fx, fy, 5, CC))
g.append(note(fx - 8, fy - 6, "F", 13, anchor="end", weight="bold"))
g.append(fvec(fx, fy, fx + 92, fy, ORANGE, 2.4))
g.append(note(fx + 46, fy + 18, "+ arc R", 11, color=ORANGE))
g.append(dot(fx + 92, fy, 5, ORANGE))
g.append(note(fx + 100, fy + 4, "F′ seen", 13, color=ORANGE, anchor="start", weight="bold"))
g.append(lines(330, 340, ["F′ is outside the mho circle (mho misses it: under-reach)",
                          "but still below the reactance line (reactance relay trips)"], 12, gap=17))
save("c-ps15-reach", svg(580, 370, *g))


# Percentage (biased) differential characteristic
g = []
ox, oy, W, H = 90, 270, 440, 220
g.append(fvec(ox, oy, ox + W + 20, oy, CC, 1.4))
g.append(fvec(ox, oy, ox, oy - H - 20, CC, 1.4))
g.append(note(ox + W + 24, oy + 4, "through current (restraint)", 12, anchor="start", italic=True))
g.append(note(ox + 6, oy - H - 28, "difference current (operate)", 12, anchor="start", italic=True))
p0 = 18
pts = [(ox, oy - p0), (ox + 60, oy - p0), (ox + W, oy - p0 - 0.3 * (W - 60))]
g.append(polygon([(ox, oy - H)] + pts + [(ox + W, oy - H)], RED, fill=RED, op=0.10, width=0))
g.append(poly(pts, CC, 2.6))
g.append(note(ox + 140, oy - 170, "TRIP", 15, color=RED, weight="bold"))
g.append(note(ox + 240, oy - 14, "NO TRIP", 15, color=GREEN, weight="bold"))
g.append(note(ox + W - 6, oy - p0 - 0.3 * (W - 60) - 10, "slope = bias, say 30 %", 12, anchor="end"))
g.append(dot(ox + 390, oy - 60, 6, GREEN))
g.append(note(ox + 390, oy - 36, "through-fault with CT error", 11, color=GREEN))
g.append(dot(ox + 120, oy - 140, 6, RED))
g.append(note(ox + 132, oy - 136, "internal fault", 11, color=RED, anchor="start"))
g.append(note(ox - 6, oy - p0 + 4, "pick-up", 11, anchor="end"))
save("c-ps15-bias", svg(720, 300, *g))


# Magnetising inrush current
g = []
ox, oy, W, H = 70, 200, 560, 160
g.append(fvec(ox, oy, ox + W + 20, oy, CC, 1.4))
g.append(fvec(ox, oy + 50, ox, oy - H - 10, CC, 1.4))
g.append(note(ox + W + 24, oy + 4, "t", 13, anchor="start", italic=True))
g.append(note(ox - 8, oy - H - 12, "i", 13, anchor="end", italic=True))
cyc = 6
pts1, pts2 = [], []
for i in range(601):
    t = i / 600 * cyc
    s = math.sin(2 * math.pi * t)
    peak = max(0.0, s - 0.35) / 0.65
    amp = 1.0 * math.exp(-t / 9)
    pts1.append((ox + i / 600 * W, oy - H * amp * peak ** 1.6))
    pts2.append((ox + i / 600 * W, oy - 12 * s))
g.append(poly(pts2, BLUE, 1.8))
g.append(poly(pts1, RED, 2.4))
g.append(note(ox + 90, oy - H + 4, "inrush at switch-on", 12, color=RED, anchor="start", weight="bold"))
g.append(note(ox + 330, oy + 34, "normal magnetising current (tiny)", 12, color=BLUE))
g.append(lines(350, oy + 62, ["one-sided peaks, many times full-load current, flowing in the primary only:",
                              "looks like an internal fault, but it is rich in 2nd harmonic"], 12, gap=17))
save("c-ps15-inrush", svg(680, 290, *g))


# Buchholz relay
g = []
g.append(rbox(30, 100, 220, 270, CC, width=2))
g.append(rbox(32, 122, 218, 268, BLUE, fill=BLUE, op=0.15, width=0))
g.append(note(125, 92, "main tank (full of oil)", 12, weight="bold"))
for x in (85, 165):
    g.append(coil_v(x, 160, 240, 5))
g.append(note(125, 290, "windings", 11, color=GRAY))
# pipe
g.append(poly([(220, 112), (300, 100)], CC, 2))
g.append(poly([(220, 128), (300, 116)], CC, 2))
g.append(poly([(400, 86), (470, 76)], CC, 2))
g.append(poly([(400, 102), (470, 92)], CC, 2))
# relay chamber
g.append(rbox(300, 60, 400, 150, ORANGE, width=2.2))
g.append(rbox(302, 84, 398, 148, BLUE, fill=BLUE, op=0.15, width=0))
g.append(rbox(302, 62, 398, 84, GRAY, fill=GRAY, op=0.12, width=0))
g.append(note(350, 77, "gas", 11, color=GRAY))
g.append(fcircle(330, 92, 9, ORANGE, fill=ORANGE, op=0.5))
g.append(poly([(330, 92), (360, 92)], ORANGE, 2))
g.append(rbox(365, 110, 375, 145, ORANGE, fill=ORANGE, op=0.5))
g.append(note(350, 50, "Buchholz relay", 13, color=ORANGE, weight="bold"))
# conservator
g.append(rbox(470, 40, 640, 120, CC, r=30, width=2))
g.append(rbox(472, 72, 638, 118, BLUE, fill=BLUE, op=0.15, r=20, width=0))
g.append(note(555, 32, "conservator", 12, weight="bold"))
g.append(fvec(260, 180, 320, 100, GRAY, 1.4))
g.append(note(240, 196, "slow fault: oil breaks down into gas,", 11, color=CC, anchor="start"))
g.append(note(240, 212, "gas rises, upper float drops: ALARM", 11, color=ORANGE, anchor="start", weight="bold"))
g.append(fvec(480, 232, 372, 140, GRAY, 1.4))
g.append(note(460, 250, "severe fault: oil surges towards the", 11, anchor="start"))
g.append(note(460, 266, "conservator, flap tilts: TRIP", 11, color=RED, anchor="start", weight="bold"))
save("c-ps15-buchholz", svg(700, 300, *g))


# Loss of excitation: impedance moves into the offset mho circle
g = []
ox, oy = 280, 110
g.append(fvec(60, oy, 520, oy, CC, 1.4))
g.append(fvec(ox, 330, ox, 30, CC, 1.4))
g.append(note(526, oy + 4, "R", 13, anchor="start", italic=True))
g.append(note(ox - 8, 34, "X", 13, anchor="end", italic=True))
top, bot = oy + 25, oy + 205
g.append(fcircle(ox, (top + bot) / 2, (bot - top) / 2, RED, fill=RED, width=2.2))
g.append(note(ox + 96, bot - 10, "offset mho relay", 12, color=RED, anchor="start", weight="bold"))
g.append(note(ox + 8, top - 4, "offset X′d/2", 11, anchor="start", color=GRAY))
g.append(dot(440, 62, 6, GREEN))
g.append(note(448, 52, "normal load", 12, color=GREEN, anchor="start"))
g.append(path(f"M440,62 C 470,150 380,230 {ox + 30},{(top + bot) / 2 + 20}", ORANGE, 2.4))
g.append(fvec(ox + 46, (top + bot) / 2 + 14, ox + 30, (top + bot) / 2 + 20, ORANGE, 2.4))
g.append(note(430, 200, "field lost:", 12, color=ORANGE, anchor="start"))
g.append(note(430, 216, "Z slides into -X", 12, color=ORANGE, anchor="start"))
save("c-ps15-lof", svg(580, 350, *g))
