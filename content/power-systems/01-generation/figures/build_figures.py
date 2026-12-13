"""Figures for Power Systems, Chapter 1 (generation and economics).
Run: python3 build_figures.py   (writes the .svg files next to this script)
Block diagrams are hand-made SVG; graphs use svgkit.plot; the PV circuit uses schemdraw.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import arrow_head, drawing_svg, plot, svg, text  # noqa: E402

import schemdraw  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, content):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(content)


def box(x, y, w, h, lines, dashed=False):
    da = ' stroke-dasharray="5 3"' if dashed else ""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="none" stroke="currentColor" stroke-width="1.4"{da}/>']
    n = len(lines)
    for k, s in enumerate(lines):
        out.append(text(x + w / 2, y + h / 2 + (k - (n - 1) / 2) * 15, s, size=12.5))
    return "\n".join(out)


def arrow(x1, y1, x2, y2, label=None, lx=0, ly=-9):
    out = [f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="currentColor" stroke-width="1.4"/>']
    if abs(x2 - x1) >= abs(y2 - y1):
        out.append(arrow_head(x2, y2, "right" if x2 > x1 else "left"))
    else:
        out.append(arrow_head(x2, y2, "down" if y2 > y1 else "up"))
    if label:
        out.append(text((x1 + x2) / 2 + lx, (y1 + y2) / 2 + ly, label, size=11.5))
    return "\n".join(out)


def poly(points, dashed=False):
    da = ' stroke-dasharray="5 3"' if dashed else ""
    p = " ".join(f"{a},{b}" for a, b in points)
    return f'<polyline points="{p}" fill="none" stroke="currentColor" stroke-width="1.4"{da}/>'


# ---------------- concept figures ----------------

# The chain from power station to consumer (Indian voltages); drawn tall so it reads well on a phone
_rows = [["Generating station", "11-25 kV"], ["Step-up transformer"], ["Transmission", "765 / 400 / 220 kV"],
         ["Sub-transmission", "132 / 66 / 33 kV"], ["Distribution", "11 kV, then 415 / 230 V"]]
_side = ["generation", "", "transmission", "(substations)", "distribution"]
_g = []
for k, (r, side) in enumerate(zip(_rows, _side)):
    y = 8 + k * 70
    _g.append(box(20, y, 190, 46, r))
    if side:
        _g.append(text(225, y + 23, side, size=12, italic=True, anchor="start"))
    if k < len(_rows) - 1:
        _g.append(arrow(115, y + 46, 115, y + 70))
save("c-ps1-structure", svg(380, 8 + 5 * 70 - 14, *_g))

# A daily load curve with maximum demand and average load
hours = [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24]
mw = [30, 25, 25, 40, 60, 70, 65, 60, 65, 90, 80, 50, 30]
pts = []
for k in range(len(hours) - 1):  # draw as steps (each value held for 2 h)
    pts += [(hours[k], mw[k]), (hours[k + 1], mw[k])]
avg = sum(mw[:-1]) / 12
save("c-ps1-load-curve", svg(
    340, 200,
    plot([pts], xmax=24, ymin=0, ymax=100, w=330, h=190, xlabel="hour", ylabel="load (MW)",
         xticks=[(0, ""), (6, "6"), (12, "12"), (18, "18"), (24, "24")],
         yticks=[(90, "90"), (round(avg), str(round(avg)))],
         guides=[((0, 90), (18, 90)), ((0, avg), (24, avg))],
         notes=[(19, 96, "maximum demand", "middle"), (0.5, avg + 6, "average load", "start")], label_origin=True)))

# Load duration curve made from the same day: the loads sorted from largest to smallest
srt = sorted(mw[:-1], reverse=True)
pts2 = []
for k, v in enumerate(srt):
    pts2 += [(2 * k, v), (2 * k + 2, v)]
save("c-ps1-load-duration", svg(
    340, 200,
    plot([pts2], xmax=24, ymin=0, ymax=100, w=330, h=190, xlabel="hours", ylabel="load (MW)",
         xticks=[(6, "6"), (12, "12"), (18, "18"), (24, "24")], yticks=[(90, "90"), (25, "25")],
         notes=[(9, 88, "area = energy of the day", "start")])))

# Base load and peak load: the same load curve split by a horizontal line
base = 40
save("c-ps1-base-peak", svg(
    340, 200,
    plot([pts], xmax=24, ymin=0, ymax=100, w=330, h=190, xlabel="hour", ylabel="load (MW)",
         xticks=[(6, "6"), (12, "12"), (18, "18"), (24, "24")], yticks=[(40, "40"), (90, "90")],
         guides=[((0, base), (24, base))],
         notes=[(12, 20, "base load: runs all 24 h", "middle"), (13, 80, "peak load", "middle")])))

# Steam power plant: the water-steam loop (boxes) and the flue gas path (note at the bottom); phone-friendly width
_L, _R, _W, _Hh = 10, 210, 160, 46
_y = [10, 90, 170, 250]
save("c-ps1-thermal", svg(
    380, 385,
    box(_L, _y[0], _W, _Hh, ["Coal + air"]),
    box(_R, _y[0], _W, _Hh, ["Alternator"]),
    box(_L, _y[1], _W, _Hh, ["Boiler", "(with superheater)"]),
    box(_R, _y[1], _W, _Hh, ["Turbine"]),
    box(_L, _y[2], _W, _Hh, ["Economiser"]),
    box(_R, _y[2], _W, _Hh, ["Condenser"]),
    box(_L, _y[3], _W, _Hh, ["Feed pump"]),
    box(_R, _y[3], _W, _Hh, ["Cooling tower"]),
    arrow(_L + 80, _y[0] + _Hh, _L + 80, _y[1]),
    arrow(_L + _W, _y[1] + 23, _R, _y[1] + 23, "steam"),
    arrow(_R + 80, _y[1], _R + 80, _y[0] + _Hh),
    arrow(_R + 80, _y[1] + _Hh, _R + 80, _y[2], "exhaust", lx=30, ly=0),
    poly([(_R, _y[2] + 23), (190, _y[2] + 23), (190, _y[3] + 23)]),
    arrow(190, _y[3] + 23, _L + _W, _y[3] + 23),
    arrow(_L + 80, _y[3], _L + 80, _y[2] + _Hh, "water", lx=26, ly=0),
    arrow(_L + 80, _y[2], _L + 80, _y[1] + _Hh),
    arrow(_R + 60, _y[3], _R + 60, _y[2] + _Hh),
    arrow(_R + 100, _y[2] + _Hh, _R + 100, _y[3]),
    text(190, 322, "Flue gas: furnace → superheater → economiser", size=12),
    text(190, 342, "→ air preheater → electrostatic precipitator", size=12),
    text(190, 362, "(ESP) → chimney", size=12),
))

# Hydro plant: water path from the reservoir to the tail race; phone-friendly
_hy = [["Reservoir (behind dam)"], ["Penstock (pipe)"], ["Turbine → alternator"], ["Draft tube"], ["Tail race (river below)"]]
_g = []
for k, r in enumerate(_hy):
    y = 8 + k * 64
    _g.append(box(20, y, 190, 42, r))
    if k < len(_hy) - 1:
        _g.append(arrow(115, y + 42, 115, y + 64))
_g.append(box(250, 50, 110, 42, ["Surge tank"], dashed=True))
_g.append(poly([(250, 71), (230, 71), (230, 93), (210, 93)]))
_g.append(text(190, 8 + 5 * 64 + 6, "H = head: height of the water level above the turbine", size=12))
save("c-ps1-hydro", svg(380, 8 + 5 * 64 + 22, *_g))

# Typical I-V curve of a PV cell with the maximum power point
def iv(v, isc=8.0, voc=0.6):
    return isc * (1 - (math.exp(v / 0.07) - 1) / (math.exp(voc / 0.07) - 1))


curve = [(0.6 * k / 80, max(0.0, iv(0.6 * k / 80))) for k in range(81)]
vm = max(curve, key=lambda p: p[0] * p[1])
save("c-ps1-pv-iv", svg(
    340, 200,
    plot([curve], xmax=0.7, ymin=0, ymax=10, w=330, h=190, xlabel="V", ylabel="I",
         xticks=[(vm[0], "Vmp"), (0.6, "Voc")], yticks=[(8, "Isc"), (vm[1], "Imp")],
         guides=[((0, vm[1]), (vm[0], vm[1])), ((vm[0], 0), (vm[0], vm[1]))],
         notes=[(vm[0] + 0.02, vm[1] + 0.9, "MPP", "start")])))


# ---------------- concept figures for the full notes (figkit) ----------------
from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, axes, circle, cline, ctext,  # noqa: E402
                    curve as fcurve, dot, lines, note, path, poly as fpoly, polygon, rbox, tbox, vec)


def _area_curve(hrs, vals):
    """Step curve from 2-hour values."""
    pts = []
    for k in range(len(hrs) - 1):
        pts += [(hrs[k], vals[k]), (hrs[k + 1], vals[k])]
    return pts


# Diversity: two areas peak at different times, so the combined peak is less than the sum of the peaks
_h = list(range(0, 26, 2))
_off = [10, 10, 10, 20, 50, 60, 60, 55, 40, 20, 15, 10, 10]   # offices: peak 60 at noon
_hom = [20, 15, 15, 25, 30, 25, 25, 25, 35, 60, 55, 30, 20]   # homes: peak 60 in the evening
_sum = [a + b for a, b in zip(_off, _hom)]
X, Y, P = axes(50, 30, 300, 200, 0, 24, 0, 100, "hour", "load (MW)")
g = list(P)
g.append(fpoly([(X(x), Y(y)) for x, y in _area_curve(_h, _off)], BLUE, 2))
g.append(fpoly([(X(x), Y(y)) for x, y in _area_curve(_h, _hom)], ORANGE, 2))
g.append(fpoly([(X(x), Y(y)) for x, y in _area_curve(_h, _sum)], CC, 2.4))
g.append(cline(X(0), Y(max(_sum)), X(24), Y(max(_sum)), GRAY, 1, "4 3"))
for v in (60, max(_sum)):
    g.append(note(X(0) - 6, Y(v), str(v), 11, anchor="end"))
for x in (6, 12, 18, 24):
    g.append(note(X(x), Y(0) + 13, str(x), 11))
g.append(note(X(12), Y(max(_sum)) - 12, f"whole area: peak {max(_sum)}, not 60 + 60 = 120", 11, weight="bold"))
g.append(cline(40, 285, 60, 285, BLUE, 2.4))
g.append(note(64, 285, "offices (peak 60 at noon)", 11, anchor="start"))
g.append(cline(40, 302, 60, 302, ORANGE, 2.4))
g.append(note(64, 302, "homes (peak 60 at 6-8 pm)", 11, anchor="start"))
g.append(cline(40, 319, 60, 319, CC, 2.4))
g.append(note(64, 319, "whole area (offices + homes)", 11, anchor="start"))
save("c-ps1-diversity", svg(380, 330, *g))

# Connected load, maximum demand, average load and plant capacity as bars, with the factors between them
g = []
_bars = [("connected", "load", 150, GRAY), ("plant", "capacity", 120, PURPLE), ("maximum", "demand", 90, RED),
         ("average", "load", 54, BLUE)]
_base, _sc = 230, 1.3
for k, (a, b, v, col) in enumerate(_bars):
    x = 30 + k * 85
    g.append(rbox(x, _base - v * _sc, x + 55, _base, col, fill=col, op=0.25))
    g.append(note(x + 27, _base - v * _sc - 10, f"{v} MW", 12, weight="bold"))
    g.append(note(x + 27, _base + 14, a, 11))
    g.append(note(x + 27, _base + 28, b, 11))
g.append(cline(20, _base, 360, _base))
g.append(lines(190, 290, ["demand factor = 90 / 150 = 0.6", "load factor = 54 / 90 = 0.6",
                          "plant capacity factor = 54 / 120 = 0.45", "utilisation factor = 90 / 120 = 0.75"], 12))
save("c-ps1-factors", svg(380, 345, *g))

# Where 100 units of coal heat go in a steam plant
g = []
_parts = [("lost in condenser", 52, BLUE), ("boiler + stack", 10, GRAY), ("other", 3, ORANGE), ("electricity", 35, GREEN)]
x = 20
for name, v, col in _parts:
    w = v * 3.4
    g.append(rbox(x, 60, x + w, 110, col, fill=col, op=0.35))
    if v >= 10:
        g.append(note(x + w / 2, 85, f"{v}", 13, weight="bold"))
    x += w
g.append(note(190, 30, "100 units of heat from the coal", 13, weight="bold"))
g.append(vec(20, 45, 360, 45, CC, 1.2))
g.append(lines(20, 135, ["52: warm cooling water (the latent heat", "     given up when steam turns back to water)",
                         "10: hot flue gas up the chimney, ash, radiation", "3: friction, pumps and other plant use",
                         "35: electrical energy sent out"], 12, anchor="start", gap=17))
save("c-ps1-heat-flow", svg(380, 230, *g))

# Side view of a hydro plant: head H, penstock, surge tank, power house, tail race
g = []
g.append(polygon([(10, 60), (120, 60), (120, 220), (10, 220)], BLUE, fill=BLUE, op=0.18, width=0))  # reservoir
g.append(cline(10, 60, 120, 60, BLUE, 2))
g.append(polygon([(120, 40), (140, 40), (160, 220), (120, 220)], CC, fill=GRAY, op=0.35))      # dam
g.append(note(60, 50, "reservoir", 12, color=BLUE))
g.append(note(142, 30, "dam", 12))
# penstock (two lines) from the dam down to the power house
g.append(fpoly([(140, 175), (210, 175), (300, 245)], CC, 2))
g.append(fpoly([(140, 190), (205, 190), (292, 257)], CC, 2))
# surge tank
g.append(rbox(196, 95, 216, 175, CC))
g.append(cline(196, 120, 216, 120, BLUE, 2))
g.append(note(242, 100, "surge tank", 12, anchor="start"))
# power house
g.append(rbox(292, 228, 352, 272, CC, fill=GRAY, op=0.15))
g.append(circle(318, 252, 10, CC))
g.append(note(322, 220, "turbine", 11))
# tail race water
g.append(polygon([(352, 262), (380, 262), (380, 285), (292, 285), (292, 272), (352, 272)], BLUE, fill=BLUE, op=0.18, width=0))
g.append(cline(352, 262, 380, 262, BLUE, 2))
g.append(note(366, 296, "tail race", 11))
# head
g.append(cline(30, 60, 30, 262, RED, 1, "4 3"))
g.append(cline(30, 262, 352, 262, RED, 1, "4 3"))
g.append(vec(40, 160, 40, 62, RED, 1.6))
g.append(vec(40, 160, 40, 260, RED, 1.6))
g.append(note(52, 160, "H", 15, color=RED, weight="bold", anchor="start"))
g.append(note(190, 238, "penstock", 12))
save("c-ps1-penstock", svg(390, 310, *g))

# Which turbine for which head (head on a log scale)
g = []
import math as _m  # noqa: E402


def _hx(h):
    return 30 + (_m.log10(h) - 0) / 3 * 320


g.append(cline(_hx(1), 150, _hx(1000) + 8, 150))
for h in (1, 10, 30, 100, 300, 1000):
    g.append(cline(_hx(h), 146, _hx(h), 154))
    g.append(note(_hx(h), 167, str(h), 11))
g.append(note(190, 188, "head H (metres, log scale)", 12))
for name, a, b, y, col, nsl in [("Kaplan", 2, 30, 40, TEAL, "Ns 300-1000"), ("Francis", 30, 300, 75, BLUE, "Ns 60-300"),
                                 ("Pelton", 300, 1000, 110, PURPLE, "Ns 10-35")]:
    g.append(rbox(_hx(a), y, _hx(b), y + 26, col, fill=col, op=0.25, r=4))
    g.append(note((_hx(a) + _hx(b)) / 2, y + 13, name, 12, weight="bold"))
    g.append(note(_hx(b) + 4 if b < 1000 else _hx(a) - 4, y + 13, nsl, 11, anchor="start" if b < 1000 else "end"))
g.append(note(190, 15, "low head, big flow  →  high head, small flow", 12))
save("c-ps1-turbine-heads", svg(380, 200, *g))

# Chain reaction: one neutron splits U-235 and frees about 2-3 neutrons, each of which can split another
g = []


def _nuc(x, y, r=16):
    return circle(x, y, r, ORANGE, fill=ORANGE, op=0.3) + note(x, y, "U", 11, weight="bold")


def _neut(x, y):
    return circle(x, y, 4, CC, fill=GRAY, op=0.9, width=1)


g.append(_neut(20, 110))
g.append(vec(26, 110, 52, 110, CC, 1.4))
g.append(_nuc(70, 110))
# fragments and neutrons
g.append(circle(130, 70, 11, RED, fill=RED, op=0.25))
g.append(circle(130, 150, 11, RED, fill=RED, op=0.25))
g.append(cline(84, 102, 119, 76, GRAY, 1))
g.append(cline(84, 118, 119, 144, GRAY, 1))
for (x2, y2) in [(170, 60), (175, 110), (170, 160)]:
    g.append(vec(88, 110, x2 - 8, y2, CC, 1.2, head=7))
    g.append(_neut(x2, y2))
for k, (x0, y0) in enumerate([(170, 60), (175, 110), (170, 160)]):
    g.append(vec(x0 + 6, y0, x0 + 40, y0, CC, 1.2, head=7))
    g.append(_nuc(x0 + 58, y0, 14))
    for dy in (-14, 0, 14):
        g.append(vec(x0 + 72, y0, x0 + 98, y0 + dy, GRAY, 1, head=6))
g.append(note(70, 140, "U-235", 11))
g.append(note(130, 40, "two lighter", 11, color=RED))
g.append(note(130, 52, "nuclei + heat", 11, color=RED))
g.append(note(195, 200, "1 neutron → 2-3 neutrons → 4-9 ...", 12, weight="bold"))
g.append(note(195, 218, "k = 1 keeps the rate steady (control rods do this)", 11))
save("c-ps1-chain", svg(390, 232, *g))

# Pressurised water reactor: core with control rods and moderator, primary loop, steam generator, turbine
g = []
g.append(rbox(20, 60, 120, 230, CC, r=14))                      # pressure vessel
for x in (42, 62, 82, 102):
    g.append(rbox(x - 3, 130, x + 3, 215, ORANGE, fill=ORANGE, op=0.6))   # fuel rods
for x in (52, 72, 92):
    g.append(rbox(x - 2, 30, x + 2, 170, GRAY, fill=GRAY, op=0.9))       # control rods
g.append(note(20, 18, "control rods (absorb neutrons)", 11, anchor="start"))
g.append(note(70, 245, "fuel + moderator (water)", 11))
g.append(rbox(205, 60, 275, 200, CC, r=8))                      # steam generator
g.append(note(240, 50, "steam generator", 11))
g.append(path("M 212 190 L 212 80 L 226 80 L 226 180 L 240 180 L 240 80 L 254 80 L 254 180 L 268 180 L 268 80", RED, 1.6))
g.append(vec(120, 80, 210, 80, RED, 2))
g.append(vec(210, 190, 122, 190, BLUE, 2))
g.append(note(163, 70, "hot water", 11, color=RED))
g.append(note(163, 202, "back", 11, color=BLUE))
g.append(note(163, 104, "primary loop,", 10))
g.append(note(163, 117, "high pressure,", 10))
g.append(note(163, 130, "does not boil", 10))
g.append(vec(275, 100, 312, 100, CC, 2))
g.append(note(293, 90, "steam", 11))
g.append(tbox(312, 85, 382, 125, ["turbine"], CC))
g.append(vec(312, 160, 277, 160, BLUE, 2))
g.append(note(345, 162, "from", 11))
g.append(note(345, 175, "condenser", 11))
save("c-ps1-reactor", svg(392, 258, *g))

# Gas turbine and combined cycle
g = []
g.append(tbox(10, 20, 90, 64, ["compressor"], CC))
g.append(tbox(110, 20, 190, 64, ["combustion", "chamber"], ORANGE, fill=ORANGE))
g.append(tbox(210, 20, 290, 64, ["gas", "turbine"], CC))
g.append(tbox(310, 20, 380, 64, ["G1"], CC))
g.append(vec(90, 42, 110, 42))
g.append(vec(190, 42, 210, 42))
g.append(cline(290, 42, 310, 42, CC, 3))
g.append(note(50, 82, "air in", 11))
g.append(note(150, 80, "fuel (gas) in", 11))
g.append(path("M 50 92 L 50 100 L 230 100 L 230 64", GRAY, 3))   # shared shaft drawn below
g.append(lines(140, 116, ["shared shaft: about 2/3 of the turbine's", "work goes to turn the compressor"], 11, gap=14))
g.append(vec(272, 64, 272, 150, RED, 2))
g.append(note(280, 100, "exhaust", 11, anchor="start", color=RED))
g.append(note(280, 114, "500-600 °C", 11, anchor="start", color=RED))
g.append(tbox(180, 150, 320, 194, ["heat recovery", "steam generator"], RED, fill=RED))
g.append(vec(250, 194, 250, 220, CC, 2))
g.append(note(258, 207, "steam", 11, anchor="start"))
g.append(tbox(180, 220, 320, 260, ["steam turbine → G2"], CC))
g.append(lines(85, 175, ["simple gas turbine:", "about 30-35 %", "", "combined cycle:", "about 50-60 %"], 12, gap=15))
save("c-ps1-gas-turbine", svg(390, 272, *g))

# Wind turbine power curve
X, Y, P = axes(45, 30, 300, 170, 0, 30, 0, 1.2, "wind speed (m/s)", "power")
g = list(P)
_vin, _vr, _vout = 3.5, 12, 25
pc = [(0, 0), (_vin, 0)] + [(v, (v ** 3 - _vin ** 3) / (_vr ** 3 - _vin ** 3)) for v in [_vin + k * (_vr - _vin) / 40 for k in range(41)]]
pc += [(_vout, 1), (_vout, 0), (30, 0)]
g.append(fpoly([(X(a), Y(b)) for a, b in pc], BLUE, 2.4))
for v, lab in [(_vin, "cut-in"), (_vr, "rated"), (_vout, "cut-out")]:
    g.append(cline(X(v), Y(0), X(v), Y(1.08), GRAY, 1, "4 3"))
    g.append(note(X(v), Y(0) + 13, str(v).rstrip("0").rstrip("."), 11))
    g.append(note(X(v), Y(1.14), lab, 11))
g.append(note(X(0) - 5, Y(1), "rated", 11, anchor="end"))
g.append(note(X(0.8), Y(0.62), "P rises as V³", 12, color=BLUE, weight="bold", anchor="start"))
g.append(note(X(18.5), Y(0.85), "held at rated", 11))
g.append(note(X(18.5), Y(0.75), "(blades pitched)", 11))
save("c-ps1-wind-curve", svg(390, 252, *g))

# Betz: power coefficient Cp = 4a(1 - a)^2 against the slowing-down factor a
X, Y, P = axes(45, 30, 290, 160, 0, 1, 0, 0.7, "a", "Cp")
g = list(P)
g.append(fpoly(fcurve(lambda a: 4 * a * (1 - a) ** 2, 0, 1, X, Y), BLUE, 2.4))
g.append(cline(X(1 / 3), Y(0), X(1 / 3), Y(16 / 27), GRAY, 1, "4 3"))
g.append(cline(X(0), Y(16 / 27), X(1 / 3), Y(16 / 27), GRAY, 1, "4 3"))
g.append(dot(X(1 / 3), Y(16 / 27), 4, RED))
g.append(note(X(0) - 5, Y(16 / 27), "16/27", 11, anchor="end"))
g.append(note(X(1 / 3), Y(0) + 13, "1/3", 11))
g.append(note(X(1), Y(0) + 13, "1", 11))

g.append(note(X(1 / 3) + 10, Y(16 / 27) - 12, "best at a = 1/3", 11, anchor="start"))
g.append(note(X(0.62), Y(0.5), "Cp = 4a(1 − a)²", 12, color=BLUE, anchor="start"))
save("c-ps1-betz", svg(380, 242, *g))

# Cost per kWh against load factor
X, Y, P = axes(50, 30, 290, 170, 0, 1, 0, 10, "load factor", "cost per kWh")
g = list(P)
g.append(fpoly(fcurve(lambda f: 1.2 / f + 2, 0.15, 1, X, Y), RED, 2.4))
g.append(cline(X(0), Y(2), X(1), Y(2), GRAY, 1, "4 3"))
g.append(note(X(0.55), Y(2) + 12, "running (fuel) cost per kWh stays the same", 11))
g.append(note(X(0.42), Y(6.5), "fixed cost spread over", 11, anchor="start"))
g.append(note(X(0.42), Y(5.7), "more kWh: falls as 1/LF", 11, anchor="start"))
for f in (0.25, 0.5, 1):
    g.append(note(X(f), Y(0) + 13, str(f), 11))
save("c-ps1-cost-lf", svg(380, 252, *g))

# Screening curves: yearly cost of 1 kW against hours run
X, Y, P = axes(55, 30, 285, 170, 0, 8760, 0, 18000, "hours run in a year", "yearly cost of 1 kW (₹)")
g = list(P)
_coal = lambda h: 6000 + 0.5 * h  # noqa: E731  high fixed cost, low running cost
_gas = lambda h: 2000 + 1.8 * h  # noqa: E731  low fixed cost, high running cost
g.append(fpoly([(X(0), Y(_coal(0))), (X(8760), Y(_coal(8760)))], BLUE, 2.4))
g.append(fpoly([(X(0), Y(_gas(0))), (X(8760), Y(_gas(8760)))], ORANGE, 2.4))
hx = 4000 / 1.3
g.append(cline(X(hx), Y(0), X(hx), Y(_coal(hx)), GRAY, 1, "4 3"))
g.append(dot(X(hx), Y(_coal(hx)), 4, RED))
g.append(note(X(hx), Y(0) + 13, "about 3100 h", 11))
g.append(note(X(6200), Y(_gas(6200)) - 14, "gas", 12, color=ORANGE, weight="bold", anchor="end"))
g.append(note(X(6200), Y(_coal(6200)) + 16, "coal", 12, color=BLUE, weight="bold"))
g.append(note(X(1500), Y(15000), "run less than this:", 11))
g.append(note(X(1500), Y(13800), "gas is cheaper", 11))
g.append(note(X(7200), Y(4000), "run more: coal", 11))
g.append(note(X(7200), Y(2800), "is cheaper", 11))
g.append(note(X(0) - 4, Y(6000), "6000", 11, anchor="end"))
g.append(note(X(0) - 4, Y(2000), "2000", 11, anchor="end"))
save("c-ps1-screening", svg(380, 250, *g))

# ---------------- question figures ----------------

def pv_equivalent():
    """ESE 2021 Q104: photovoltaic cell equivalent circuit (current source, diode, Rsh, series Rs)."""
    d = schemdraw.Drawing(show=False, unit=2.4)
    d += (src := elm.SourceI().up().label("IL", loc="bottom"))
    d += elm.Line().right().length(2)
    d += (top1 := elm.Dot())
    d += elm.Diode().down().label("ID", loc="bottom")
    d += elm.Line().left().length(2)
    d += elm.Line().at(top1.center).right().length(2)
    d += (top2 := elm.Dot())
    d += elm.Resistor().down().label("Rsh", loc="bottom")
    d += (bot2 := elm.Dot())
    d += elm.Line().left().length(2)
    d += elm.Resistor().at(top2.center).right().label("Rs")
    d += (p := elm.Dot(open=True).label("+", loc="right"))
    d += elm.Line().at(bot2.center).right().length(2.4)
    d += (n := elm.Dot(open=True).label("−", loc="right"))
    d += elm.Label().at(((p.center[0] + 0.9), (p.center[1] + n.center[1]) / 2)).label("V (cell output)")
    save("q-ese2021-104", drawing_svg(d))
    save("c-ps1-pv-circuit", drawing_svg(d))  # same drawing for the notes (figure keys must be unique)


pv_equivalent()
print("figures written")
