"""Concept figures for Power Systems Ch 6 (performance of lines).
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




def cap(x, y, vertical=True, gap=5, w=12):
    """Capacitor centred at (x, y) on a vertical wire."""
    return (line(x - w, y - gap, x + w, y - gap) + line(x - w, y + gap, x + w, y + gap))


def box(x1, y, x2, label, h=16):
    return f'<rect x="{x1}" y="{y - h / 2}" width="{x2 - x1}" height="{h}" {L}/>' + ctext((x1 + x2) / 2, y - 18, label, "currentColor", 12, italic=False)


def fig_short_phasor():
    o = []
    ox, oy = 60, 190
    i_ang = -36.87
    vrl = 300
    o.append(vec(ox, oy, ox + vrl, oy, "currentColor", 2.4))
    o.append(ctext(ox + 150, oy + 16, "V_R (reference)", "currentColor", 13))
    ix, iy = pol(ox, oy, 110, i_ang)
    o.append(vec(ox, oy, ix, iy, GREEN, 2)); o.append(ctext(ix + 8, iy + 6, "I (lags by φ)", GREEN, 12, anchor="start"))
    ax, ay = ox + vrl, oy
    bx, by = pol(ax, ay, 60, i_ang)
    o.append(vec(ax, ay, bx, by, ORANGE, 2)); o.append(ctext(bx + 6, by + 10, "IR (along I)", ORANGE, 12, anchor="start"))
    cx_, cy_ = pol(bx, by, 140, i_ang + 90)
    o.append(vec(bx, by, cx_, cy_, PURPLE, 2)); o.append(ctext(bx + 62, (by + cy_) / 2 + 14, "jIX (90° ahead of I)", PURPLE, 12, anchor="start"))
    o.append(vec(ox, oy, cx_, cy_, RED, 2.4)); o.append(ctext((ox + cx_) / 2 - 10, (oy + cy_) / 2 - 16, "V_S = V_R + IR + jIX", RED, 13))
    o.append(f'<line x1="{ax}" y1="{oy}" x2="{cx_ + 20:.1f}" y2="{oy}" {DASH}/>')
    o.append(ctext(360, 30, "The part of IZ along V_R is I(R cos φ + X sin φ):", "currentColor", 12, italic=False))
    o.append(ctext(360, 50, "that is almost the whole rise from V_R to V_S", "currentColor", 12, italic=False))
    write("c-ps6-short-phasor", svg(690, 290, "\n".join(o)))


def fig_pi_t():
    o = []
    # nominal pi
    y1, y2 = 60, 150
    o.append(ctext(170, 22, "Nominal π: C split, half at each end", "currentColor", 13, italic=False, weight="600"))
    o.append(line(20, y1, 90, y1)); o.append(box(90, y1, 250, "Z = R + jX")); o.append(line(250, y1, 320, y1))
    o.append(line(20, y2, 320, y2))
    for x in (60, 280):
        o.append(line(x, y1, x, 100)); o.append(cap(x, 105)); o.append(line(x, 110, x, y2))
        o.append(ctext(x + 18, 105, "Y/2", BLUE, 12, anchor="start"))
    o.append(ctext(20, 45, "S", "currentColor", 12, italic=False)); o.append(ctext(320, 45, "R", "currentColor", 12, italic=False))
    # nominal T
    dx = 370
    o.append(ctext(dx + 150, 22, "Nominal T: C lumped in the middle", "currentColor", 13, italic=False, weight="600"))
    o.append(line(dx, y1, dx + 20, y1)); o.append(box(dx + 20, y1, dx + 120, "Z/2")); o.append(line(dx + 120, y1, dx + 180, y1))
    o.append(box(dx + 180, y1, dx + 280, "Z/2")); o.append(line(dx + 280, y1, dx + 300, y1)); o.append(line(dx, y2, dx + 300, y2))
    o.append(line(dx + 150, y1, dx + 150, 100)); o.append(cap(dx + 150, 105)); o.append(line(dx + 150, 110, dx + 150, y2))
    o.append(ctext(dx + 168, 105, "Y", BLUE, 12, anchor="start"))
    o.append(ctext(335, 185, "Y = jωCl, the whole line's shunt admittance; Z = the whole line's series impedance", "currentColor", 12, italic=False))
    write("c-ps6-pi-t", svg(690, 200, "\n".join(o)))


def fig_distributed():
    o = []
    y1, y2 = 50, 130
    x = 30
    o.append(line(10, y1, 30, y1)); o.append(line(10, y2, 640, y2))
    for k in range(6):
        o.append(coil_zig(x, y1, x + 50, y1, n=3, amp=5)); o.append(line(x + 50, y1, x + 90, y1))
        o.append(line(x + 90, y1, x + 90, 85)); o.append(cap(x + 90, 90)); o.append(line(x + 90, 95, x + 90, y2))
        x += 100
    o.append(ctext(320, 20, "A long line: tiny series z and shunt y in every metre", "currentColor", 13, italic=False, weight="600"))
    o.append(ctext(320, 160, "the current and the voltage change all the way along, so lumping C is no longer good enough", "currentColor", 12, italic=False))
    write("c-ps6-distributed", svg(650, 175, "\n".join(o)))


def fig_sil():
    xs = [i / 100 for i in range(101)]
    below = [(x, 1 + 0.12 * math.sin(math.pi * x / 2)) for x in xs]
    at = [(x, 1.0) for x in xs]
    above = [(x, 1 - 0.18 * math.sin(math.pi * x / 2)) for x in xs]
    a = plot([below, at, above], xmax=1.08, ymin=0.7, ymax=1.2, w=640, h=290, xlabel="distance", ylabel="voltage", left=60,
             xticks=[(0, ""), (1.0, "receiving end")], yticks=[(1.0, "Vs")],
             notes=[(0.35, 1.13, "light load (below SIL): voltage rises along the line", "start"),
                    (0.35, 1.02, "load = SIL: flat voltage profile", "start"),
                    (0.35, 0.85, "heavy load (above SIL): voltage falls", "start")])
    write("c-ps6-sil", svg(690, 300, a))


def fig_ferranti():
    o = []
    ox, oy = 80, 235
    o.append(vec(ox, oy, ox + 380, oy, BLUE, 2.4)); o.append(ctext(ox + 380, oy + 18, "V_R", BLUE, 13))
    o.append(vec(ox, oy, ox, oy - 140, GREEN, 2)); o.append(ctext(ox + 10, oy - 130, "I_c (leads V_R by 90°)", GREEN, 12, anchor="start"))
    o.append(vec(ox + 380, oy - 6, ox + 300, oy - 6, RED, 2.2)); o.append(ctext(ox + 340, oy - 24, "I_c X", RED, 12))
    o.append(vec(ox, oy + 30, ox + 300, oy + 30, PURPLE, 2.4)); o.append(ctext(ox + 150, oy + 46, "V_S = V_R − I_c X (shorter)", PURPLE, 13))
    o.append(ctext(310, 22, "At no load the only current is the charging current I_c.", "currentColor", 12, italic=False))
    o.append(ctext(310, 42, "Its drop across X points backwards, so V_R ends up bigger than V_S.", "currentColor", 12, italic=False))
    write("c-ps6-ferranti", svg(620, 295, "\n".join(o)))


def fig_waves():
    o = []
    def panel(y, title, refl, note):
        o.append(ctext(330, y - 64, title, "currentColor", 13, italic=False, weight="600"))
        o.append(line(40, y, 460, y)); o.append(line(460, y - 40, 460, y + 10, 'stroke="currentColor" stroke-width="3"'))
        o.append(f'<rect x="280" y="{y - 30}" width="100" height="30" stroke="{BLUE}" fill="{BLUE}" fill-opacity="0.2" stroke-width="1.6"/>')
        o.append(vec(390, y - 15, 440, y - 15, BLUE, 2)); o.append(ctext(330, y - 40, "incident V", BLUE, 11, italic=False))
        o.append(ctext(480, y - 15, note, refl, 12, anchor="start", italic=False))
    panel(80, "Open end: wave reflects with the same sign", GREEN, "V doubles, I becomes 0")
    panel(200, "Short-circuited end: wave reflects with opposite sign", RED, "V becomes 0, I doubles")
    o.append(ctext(330, 255, "reflection coefficient of voltage = (ZL − Zc)/(ZL + Zc); matched end (ZL = Zc): no reflection", "currentColor", 12, italic=False))
    write("c-ps6-waves", svg(700, 270, "\n".join(o)))


FIGS = {"c-ps6-short-phasor": fig_short_phasor, "c-ps6-pi-t": fig_pi_t, "c-ps6-distributed": fig_distributed,
        "c-ps6-sil": fig_sil, "c-ps6-ferranti": fig_ferranti, "c-ps6-waves": fig_waves}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
