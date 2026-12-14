"""Concept figures for Electrical Machines Ch 1 (magnetic basics and the transformer principle).
Run: python3 concept_figures.py [keys]. Lines and text use currentColor (day and night mode).
(build_figures.py in this folder makes the question figures.)"""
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




def fig_circuit():
    # iron ring core with a coil and an air gap, and its electric-circuit twin
    o = []
    x, y, w, h, t = 30, 40, 220, 170, 30
    o.append(f'<path d="M{x+w/2+6},{y} H{x+w} V{y+h} H{x} V{y} H{x+w/2-6}" {L}/>')
    o.append(f'<path d="M{x+w/2+6},{y+t} H{x+w-t} V{y+h-t} H{x+t} V{y+t} H{x+w/2-6}" {L}/>')
    o.append(line(x+w/2-6, y, x+w/2-6, y+t)); o.append(line(x+w/2+6, y, x+w/2+6, y+t))
    o.append(ctext(x+w/2, y-14, "air gap", RED, 12, italic=False))
    for k in range(6):
        yy = y+40+k*14
        o.append(f'<ellipse cx="{x+t/2}" cy="{yy}" rx="24" ry="5" stroke="{BLUE}" fill="none" stroke-width="1.8"/>')
    o.append(ctext(x-2, y+h+18, "coil: N turns, current I", BLUE, 12, anchor="start", italic=False))
    # flux path dashed
    m = t/2
    o.append(f'<rect x="{x+m}" y="{y+m}" width="{w-2*m}" height="{h-2*m}" stroke="{GREEN}" fill="none" stroke-width="1.4" stroke-dasharray="6 4"/>')
    o.append(vec(x+w-m, y+90, x+w-m, y+110, GREEN, 2, head=9))
    o.append(ctext(x+w-m-8, y+100, "Φ", GREEN, 15, anchor="end"))
    # twin circuit
    cx = 360
    o.append(line(cx, 70, cx, 100)); o.append(circle(cx, 118, 18)); o.append(line(cx, 136, cx, 190))
    o.append(ctext(cx, 112, "+", "currentColor", 12, italic=False)); o.append(ctext(cx, 125, "−", "currentColor", 12, italic=False))
    o.append(ctext(cx-26, 118, "NI", BLUE, 13, anchor="end"))
    o.append(line(cx, 70, cx+70, 70)); o.append(coil_zig(cx+70, 70, cx+170, 70, n=5))
    o.append(line(cx+170, 70, cx+210, 70)); o.append(line(cx+210, 70, cx+210, 90))
    o.append(coil_zig(cx+210, 90, cx+210, 170, n=4)); o.append(line(cx+210, 170, cx+210, 190)); o.append(line(cx+210, 190, cx, 190))
    o.append(ctext(cx+120, 50, "R iron = l/(μ0 μr A)", "currentColor", 12, italic=False))
    o.append(ctext(cx+226, 130, "R gap = g/(μ0 A)", RED, 12, anchor="start", italic=False))
    o.append(vec(cx+30, 190, cx+90, 190, GREEN, 2))
    o.append(ctext(cx+60, 206, "Φ = NI / (R iron + R gap)", GREEN, 12, italic=False))
    o.append(ctext(cx+110, 240, "MMF is like voltage, flux like current, reluctance like resistance", "currentColor", 12, italic=False))
    write("em1-circuit", svg(700, 260, "\n".join(o)))


def fig_bh():
    ts = [i/100*6 for i in range(101)]
    iron = [(h, 1.6*math.tanh((h/1.4)**1.6)) for h in ts]
    air = [(h, 0.045*h) for h in ts]
    a = plot([iron], dashed=[air], xmax=6.3, ymin=0, ymax=1.9, w=640, h=300, xlabel="H", ylabel="B", left=50,
             notes=[(0.6, 0.12, "foot: B rises slowly", "start"), (1.55, 0.8, "straight part: μ high", "start"),
                    (2.45, 1.38, "knee", "start"), (3.4, 1.74, "saturation: μ falls", "start"),
                    (3.6, 0.36, "air (dashed): B = μ0 H, a straight line", "start")])
    write("em1-bh", svg(690, 310, a))


def fig_hysteresis():
    def poly(p, col):
        return '<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in p) + f'" stroke="{col}" fill="none" stroke-width="2.2"/>'
    o = []
    for cx, title, hc, col in [(170, "Soft iron (transformer core)", 0.3, BLUE), (510, "Hard steel (permanent magnet)", 1.1, RED)]:
        cy, k, hm, sx, sy = 150, 0.55, 2.5, 52, 80
        hs = [-hm + i * 2 * hm / 100 for i in range(101)]
        up = [(cx + h * sx, cy - sy * math.tanh((h - hc) / k)) for h in hs]
        down = [(cx + h * sx, cy - sy * math.tanh((h + hc) / k)) for h in hs]
        o.append(line(cx - 150, cy, cx + 150, cy)); o.append(line(cx, cy - 105, cx, cy + 105))
        o.append(ctext(cx + 156, cy, "H", "currentColor", 13, anchor="start")); o.append(ctext(cx + 8, cy - 104, "B", "currentColor", 13, anchor="start"))
        o.append(poly(up, col)); o.append(poly(down, col))
        br = cy - sy * math.tanh(hc / k)
        o.append(circle(cx, br, 3, f'fill="{col}" stroke="none"')); o.append(ctext(cx + 8, br - 12, "Br", "currentColor", 12, anchor="start"))
        o.append(circle(cx - hc * sx, cy, 3, f'fill="{col}" stroke="none"')); o.append(ctext(cx - hc * sx - 4, cy + 16, "−Hc", "currentColor", 12, anchor="end"))
        o.append(ctext(cx, 24, title, col, 13, italic=False, weight="600"))
    o.append(ctext(170, 274, "thin loop: little energy lost per cycle", "currentColor", 12, italic=False))
    o.append(ctext(510, 274, "wide loop: high Br and Hc, keeps its magnetism", "currentColor", 12, italic=False))
    o.append(ctext(340, 300, "area of the loop = hysteresis loss per cycle per m³", GREEN, 12, italic=False))
    write("em1-hysteresis", svg(690, 315, "\n".join(o)))


def fig_emf():
    ts = [i*3.6 for i in range(101)]
    phi = [(t, math.cos(math.radians(t))) for t in ts]
    e = [(t, math.sin(math.radians(t))) for t in ts]
    a = plot([e], dashed=[phi], xmax=370, ymin=-1.25, ymax=1.35, w=640, h=290, xlabel="ωt", left=50,
             xticks=[(90, "90°"), (180, "180°"), (270, "270°"), (360, "360°")],
             notes=[(200, 1.2, "flux φ = Φm cos ωt (dashed)", "start"), (200, 0.95, "emf e = ωNΦm sin ωt (solid)", "start"),
                    (10, -1.15, "emf is largest where the flux passes zero (changing fastest)", "start")])
    write("em1-emf", svg(690, 300, a))


def fig_transformer():
    o = []
    x, y, w, h, t = 160, 30, 300, 210, 40
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {L}/>')
    o.append(f'<rect x="{x+t}" y="{y+t}" width="{w-2*t}" height="{h-2*t}" {L}/>')
    for k in range(7):
        yy = y+55+k*16
        o.append(f'<ellipse cx="{x+t/2}" cy="{yy}" rx="30" ry="6" stroke="{BLUE}" fill="none" stroke-width="1.8"/>')
    for k in range(5):
        yy = y+70+k*18
        o.append(f'<ellipse cx="{x+w-t/2}" cy="{yy}" rx="30" ry="6" stroke="{RED}" fill="none" stroke-width="1.8"/>')
    o.append(line(x-10, y+55, x-60, y+55)); o.append(line(x-10, y+151, x-60, y+151))
    o.append(circle(x-60, y+103, 20)); o.append(line(x-60, y+55, x-60, y+83)); o.append(line(x-60, y+123, x-60, y+151))
    o.append(ctext(x-60, y+103, "~", "currentColor", 18, italic=False))
    o.append(ctext(x-60, y+180, "V1 (AC supply)", BLUE, 12, italic=False))
    o.append(ctext(x+t/2, y+h+18, "primary, N1", BLUE, 12, italic=False))
    o.append(line(x+w+10, y+70, x+w+60, y+70)); o.append(line(x+w+10, y+142, x+w+60, y+142))
    o.append(f'<rect x="{x+w+50}" y="{y+86}" width="20" height="40" {L}/>'); o.append(line(x+w+60, y+70, x+w+60, y+86)); o.append(line(x+w+60, y+126, x+w+60, y+142))
    o.append(ctext(x+w+76, y+106, "load", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(x+w-t/2, y+h+18, "secondary, N2", RED, 12, italic=False))
    m = t/2
    o.append(f'<rect x="{x+m}" y="{y+m}" width="{w-2*m}" height="{h-2*m}" stroke="{GREEN}" fill="none" stroke-width="1.4" stroke-dasharray="6 4"/>')
    o.append(vec(x+w/2-20, y+m, x+w/2+20, y+m, GREEN, 2)); o.append(ctext(x+w/2, y+m+40, "Φ (mutual flux, alternating)", GREEN, 12, italic=False))
    o.append(ctext(x+w/2, y+h+44, "E1/E2 = N1/N2 = V1/V2,   I1/I2 = N2/N1", "currentColor", 13, italic=False))
    write("em1-transformer", svg(640, 300, "\n".join(o)))


def fig_core_types():
    o = []
    # core type
    x, y = 40, 40
    o.append(f'<rect x="{x}" y="{y}" width="220" height="180" {L}/>'); o.append(f'<rect x="{x+40}" y="{y+40}" width="140" height="100" {L}/>')
    for lx in (x+20, x+200):
        for k in range(6):
            o.append(f'<ellipse cx="{lx}" cy="{y+50+k*16}" rx="30" ry="6" stroke="{BLUE if lx < x+100 else RED}" fill="none" stroke-width="1.6"/>')
    o.append(ctext(x+110, y-18, "Core type", "currentColor", 14, italic=False, weight="600"))
    o.append(ctext(x+110, y+205, "windings surround the core (two limbs)", "currentColor", 12, italic=False))
    # shell type
    x = 380
    o.append(f'<rect x="{x}" y="{y}" width="240" height="180" {L}/>')
    o.append(f'<rect x="{x+35}" y="{y+40}" width="55" height="100" {L}/>'); o.append(f'<rect x="{x+150}" y="{y+40}" width="55" height="100" {L}/>')
    for k in range(6):
        o.append(f'<ellipse cx="{x+120}" cy="{y+50+k*16}" rx="38" ry="6" stroke="{PURPLE}" fill="none" stroke-width="1.6"/>')
    o.append(ctext(x+120, y-18, "Shell type", "currentColor", 14, italic=False, weight="600"))
    o.append(ctext(x+120, y+205, "core surrounds the windings (three limbs)", "currentColor", 12, italic=False))
    o.append(ctext(x+120, y+222, "both windings on the centre limb", "currentColor", 12, italic=False))
    write("em1-core-types", svg(660, 275, "\n".join(o)))


def fig_loss_separation():
    fs = [i*0.6 for i in range(101)]
    wf = [(f, 1.0 + 0.02*f) for f in fs]
    a = plot([wf], xmax=62, ymin=0, ymax=2.4, w=640, h=290, xlabel="f (Hz)", ylabel="core loss ÷ f", left=60,
             xticks=[(25, "25"), (50, "50")], guides=[((0, 1.0), (60, 1.0))],
             notes=[(2, 0.85, "intercept A: hysteresis part (Ph = A f)", "start"),
                    (34, 1.4, "slope B: eddy part (Pe = B f²)", "start"),
                    (2, 2.25, "constant B: core loss = A f + B f², so loss ÷ f = A + B f is a straight line", "start")])
    write("em1-loss-separation", svg(690, 300, a))


FIGS = {
    "em1-circuit": fig_circuit,
    "em1-bh": fig_bh,
    "em1-hysteresis": fig_hysteresis,
    "em1-emf": fig_emf,
    "em1-transformer": fig_transformer,
    "em1-core-types": fig_core_types,
    "em1-loss-separation": fig_loss_separation,
}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
