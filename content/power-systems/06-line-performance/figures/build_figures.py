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



# ---------------------------------------------------------------- new figures (12 Dec 2026 rewrite)
GRAY = "#8a8f98"
TEAL = "#0f9d9a"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def note(x, y, s, size=12, anchor="middle", color="currentColor", weight=None):
    return ctext(x, y, s, color, size, anchor=anchor, italic=False, weight=weight)


def rbox(x1, y1, x2, y2, color="currentColor", fill=None, op=0.15):
    f = f'fill="{fill}" fill-opacity="{op}"' if fill else 'fill="none"'
    return f'<rect x="{x1:.1f}" y="{y1:.1f}" width="{x2 - x1:.1f}" height="{y2 - y1:.1f}" stroke="{color}" stroke-width="1.6" {f}/>'


def cline(x1, y1, x2, y2, color, width=1.6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}"{d}/>'


def poly(pts, color="currentColor", width=2.0, dash=None, fill="none"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    return f'<polyline points="{p}" fill="{fill}" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"{d}/>'


def dot(x, y, r=3.5, color="currentColor"):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


def term(x, y):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" stroke="currentColor" fill="none" stroke-width="1.4"/>'


def coil_v(x, y1, y2, n=4, color="currentColor"):
    """Vertical coil drawn as bumps on the right side."""
    h = (y2 - y1) / n
    d = f"M {x:.1f} {y1:.1f} "
    for i in range(n):
        d += f"a {h / 2:.1f} {h / 2:.1f} 0 0 1 0 {h:.1f} "
    return f'<path d="{d}" stroke="{color}" fill="none" stroke-width="1.6"/>'


def coil_h(x1, x2, y, n=4, color="currentColor"):
    w = (x2 - x1) / n
    d = f"M {x1:.1f} {y:.1f} "
    for i in range(n):
        d += f"a {w / 2:.1f} {w / 2:.1f} 0 0 1 {w:.1f} 0 "
    return f'<path d="{d}" stroke="{color}" fill="none" stroke-width="1.6"/>'


def cap_v(x, y, color="currentColor", w=12, gap=5):
    return cline(x - w, y - gap, x + w, y - gap, color, 2) + cline(x - w, y + gap, x + w, y + gap, color, 2)


def source(x, y, r=20):
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" stroke="currentColor" fill="none" stroke-width="1.6"/>'
            f'<path d="M {x - 10:.1f} {y:.1f} q 5 -9 10 0 t 10 0" stroke="currentColor" fill="none" stroke-width="1.6"/>')


def axes(ox, oy, w, h, xmin, xmax, ymin, ymax, xlabel="", ylabel=""):
    """Return (X, Y, parts) for a coloured plot. ox, oy = top-left of the plotting area."""
    def X(x):
        return ox + (x - xmin) / (xmax - xmin) * w

    def Y(y):
        return oy + (ymax - y) / (ymax - ymin) * h
    yb = Y(0) if ymin <= 0 <= ymax else Y(ymin)
    xl = X(0) if xmin <= 0 <= xmax else X(xmin)
    parts = [cline(xl, yb, X(xmax) + 10, yb, "currentColor", 1.2), arrow_head(X(xmax) + 12, yb, "right"),
             cline(xl, Y(ymin), xl, Y(ymax) - 8, "currentColor", 1.2), arrow_head(xl, Y(ymax) - 10, "up")]
    if xlabel:
        parts.append(ctext(X(xmax) + 6, yb + 16, xlabel, "currentColor", 12, anchor="end"))
    if ylabel:
        parts.append(ctext(xl + 6, Y(ymax) - 8, ylabel, "currentColor", 12, anchor="start"))
    return X, Y, parts


# ---- lesson 1
def fig_four_constants():
    o = []
    yt, yb = 80, 190
    o.append(note(345, 20, "The four line constants, drawn for one small piece of one phase", 13, weight="600"))
    o.append(term(30, yt)); o.append(term(30, yb)); o.append(term(640, yt)); o.append(term(640, yb))
    o.append(note(30, 44, "towards sending end", 11, anchor="start", color=GRAY)); o.append(note(640, 44, "towards receiving end", 11, anchor="end", color=GRAY))
    o.append(line(34, yt, 110, yt)); o.append(rbox(110, yt - 9, 180, yt + 9, ORANGE)); o.append(line(180, yt, 220, yt))
    o.append(coil_h(220, 300, yt, 4, PURPLE)); o.append(line(300, yt, 636, yt)); o.append(line(34, yb, 636, yb))
    o.append(note(145, 60, "R", 14, color=ORANGE, weight="600")); o.append(note(260, 60, "L", 14, color=PURPLE, weight="600"))
    o.append(line(420, yt, 420, 130)); o.append(cap_v(420, 135, BLUE)); o.append(line(420, 140, 420, yb))
    o.append(note(442, 135, "C", 14, color=BLUE, anchor="start", weight="600"))
    o.append(line(530, yt, 530, 110)); o.append(rbox(521, 110, 539, 160, GRAY)); o.append(line(530, 160, 530, yb))
    o.append(note(548, 135, "G", 14, color=GRAY, anchor="start", weight="600"))
    o.append(vec(330, yt - 12, 390, yt - 12, GREEN, 1.8, head=7)); o.append(note(360, yt - 26, "load current", 11, color=GREEN))
    o.append(note(345, 218, "R and L are in SERIES: the load current flows THROUGH them, along the wire.", 12))
    o.append(note(345, 238, "C and G are in SHUNT: they sit ACROSS, from the wire to neutral, and let a small current leak across.", 12))
    o.append(note(345, 262, "R: heating loss  ·  L: most of the voltage drop  ·  C: charging current  ·  G: leakage, tiny, neglected", 12, color=GRAY))
    write("c-ps6-four-constants", svg(690, 280, "\n".join(o)))


def fig_short_circuit():
    o = []
    yt, yb = 70, 180
    o.append(note(345, 22, "Short line: only R and X in series, nothing in shunt", 13, weight="600"))
    o.append(source(70, 125)); o.append(line(70, yt, 70, 105)); o.append(line(70, 145, 70, yb))
    o.append(line(70, yt, 150, yt)); o.append(rbox(150, yt - 9, 220, yt + 9, ORANGE)); o.append(note(185, yt - 22, "R", 13, color=ORANGE, weight="600"))
    o.append(line(220, yt, 260, yt)); o.append(coil_h(260, 340, yt, 4, PURPLE)); o.append(note(300, yt - 22, "X = 2πfL", 13, color=PURPLE))
    o.append(line(340, yt, 560, yt)); o.append(line(70, yb, 560, yb))
    o.append(line(560, yt, 560, 100)); o.append(rbox(545, 100, 575, 150, GREEN, GREEN, 0.12)); o.append(line(560, 150, 560, yb))
    o.append(note(590, 125, "load", 12, anchor="start", color=GREEN))
    o.append(vec(400, yt - 12, 470, yt - 12, GREEN, 1.8, head=7)); o.append(note(435, yt - 26, "I", 13, color=GREEN))
    o.append(note(112, 125, "V_S", 13, color=RED)); o.append(note(112, 108, "+", 12)); o.append(note(112, 145, "−", 12))
    o.append(note(515, 125, "V_R", 13, color=BLUE)); o.append(note(515, 108, "+", 12)); o.append(note(515, 145, "−", 12))
    o.append(note(345, 210, "There is no side path for current, so the same I flows from end to end: I_S = I_R.", 12))
    o.append(note(345, 230, "V_S = V_R + I·R + j·I·X  (one phase; the other two phases are the same, 120° apart)", 12))
    write("c-ps6-short-circuit", svg(690, 245, "\n".join(o)))


def fig_pf_phasors():
    o = []
    th = math.degrees(math.atan2(2, 1))  # line impedance angle (X = 2R)
    vr, iz, il = 110, 50, 44
    panels = [(-37, "Lagging pf", ["V_S much longer than V_R", "regulation large, +"]),
              (0, "Unity pf", ["V_S a little longer", "regulation small, +"]),
              (90 - th, "Leading: IZ at 90° to V_R", ["V_S about as long as V_R", "regulation ≈ 0"]),
              (60, "More leading", ["V_S shorter than V_R", "regulation negative"])]
    for k, (ia, title, cap) in enumerate(panels):
        x0 = 8 + 172 * k
        ox, oy = x0 + 12, 150
        o.append(note(x0 + 84, 22, title, 12, weight="600"))
        arc = [pol(ox, oy, vr, a) for a in range(-12, 48, 2)]
        o.append(poly(arc, GRAY, 1.1, "3 3"))
        o.append(vec(ox, oy, ox + vr, oy, BLUE, 2.2, head=8))
        o.append(note(ox + 85, oy + 14, "V_R", 12, color=BLUE))
        ix, iy = pol(ox, oy, il, ia)
        o.append(vec(ox, oy, ix, iy, GREEN, 1.8, head=7))
        if ia < 0:
            o.append(note(ix + 8, iy, "I", 12, color=GREEN, anchor="start"))
        elif ia == 0:
            o.append(note(ix + 2, iy + 14, "I", 12, color=GREEN))
        elif ia < 45:
            o.append(note(ix + 8, iy + 12, "I", 12, color=GREEN, anchor="start"))
        else:
            o.append(note(ix - 6, iy - 2, "I", 12, color=GREEN, anchor="end"))
        zx, zy = pol(ox + vr, oy, iz, ia + th)
        o.append(vec(ox + vr, oy, zx, zy, ORANGE, 2, head=7))
        o.append(note((ox + vr + zx) / 2 + 12, (oy + zy) / 2, "IZ", 11, color=ORANGE, anchor="start"))
        o.append(vec(ox, oy, zx, zy, RED, 2.2, head=8))
        sx, sy = pol(ox, oy, 0.72 * math.hypot(zx - ox, zy - oy), math.degrees(math.atan2(oy - zy, zx - ox)))
        o.append(note(sx - 8, sy - 12, "V_S", 12, color=RED))
        o.append(note(x0 + 84, 190, cap[0], 11)); o.append(note(x0 + 84, 207, cap[1], 11, weight="600"))
    o.append(note(345, 232, "Dashed arc: a circle as long as V_R. If the tip of V_S is outside it, V_S > V_R; inside it, V_S < V_R.", 12, color=GRAY))
    write("c-ps6-pf-phasors", svg(700, 245, "\n".join(o)))


# ---- lesson 2
def fig_charging_spread():
    o = []
    yt, yb = 80, 170
    o.append(note(345, 20, "Charging current is drawn little by little along the WHOLE line", 13, weight="600"))
    o.append(term(40, yt)); o.append(term(40, yb)); o.append(term(640, yt)); o.append(term(640, yb))
    o.append(line(44, yt, 636, yt)); o.append(line(44, yb, 636, yb))
    xs = [110 + 90 * k for k in range(6)]
    for k, x in enumerate(xs):
        o.append(line(x, yt, x, 120)); o.append(cap_v(x, 125, BLUE)); o.append(line(x, 130, x, yb))
        o.append(vec(x + 16, 98, x + 16, 118, BLUE, 1.6, head=6))
        o.append(note(x + 22, 108, "i", 12, color=BLUE, anchor="start"))
    labels = ["I_R + 6i", "I_R + 5i", "I_R + 4i", "I_R + 3i", "I_R + 2i", "I_R + i", "I_R"]
    segs = [40] + xs + [640]
    for k in range(7):
        mx = (segs[k] + segs[k + 1]) / 2
        o.append(note(mx, yt - 14, labels[k], 11, color=GREEN))
    o.append(note(40, 52, "S", 12, weight="600")); o.append(note(640, 52, "R", 12, weight="600"))
    o.append(note(345, 198, "Like a long garden hose with tiny holes all along it: more water goes in at the tap than comes out at the nozzle.", 12))
    o.append(note(345, 218, "Medium-line models replace the many small leaks by one or two big ones:", 12))
    o.append(note(345, 238, "π model: half of all the C at each end.    T model: all of the C in the middle.", 12, color=BLUE))
    write("c-ps6-charging-spread", svg(690, 252, "\n".join(o)))


def fig_pi_phasor():
    o = []
    ox, oy = 50, 170
    vr = 330
    ir_ang, ir = -32, 120
    icx = 46
    o.append(note(350, 20, "Phasor diagram of the nominal π (lagging load)", 13, weight="600"))
    o.append(vec(ox, oy, ox + vr, oy, BLUE, 2.4)); o.append(note(ox + 200, oy + 16, "V_R (reference)", 12, color=BLUE))
    ax, ay = pol(ox, oy, ir, ir_ang)
    o.append(vec(ox, oy, ax, ay, GREEN, 1.8, head=7)); o.append(note(ax - 10, ay + 10, "I_R", 12, color=GREEN, anchor="end"))
    bx, by = ax, ay - icx
    o.append(vec(ax, ay, bx, by, TEAL, 1.8, head=7)); o.append(note(bx + 8, (ay + by) / 2 + 4, "I_C1 = (Y/2)·V_R, 90° ahead of V_R", 11, color=TEAL, anchor="start"))
    o.append(vec(ox, oy, bx, by, ORANGE, 2.0, head=8)); o.append(note((ox + bx) / 2 + 18, (oy + by) / 2 + 16, "I", 12, color=ORANGE))
    ang = math.degrees(math.atan2(oy - by, bx - ox))
    px, py = pol(ox + vr, oy, 50, ang)
    o.append(vec(ox + vr, oy, px, py, ORANGE, 1.8, head=7)); o.append(note(px + 6, py + 12, "IR", 11, color=ORANGE, anchor="start"))
    qx, qy = pol(px, py, 120, ang + 90)
    o.append(vec(px, py, qx, qy, PURPLE, 1.8, head=7)); o.append(note(px + 10, (py + qy) / 2, "jIX", 11, color=PURPLE, anchor="start"))
    o.append(vec(ox, oy, qx, qy, RED, 2.4)); o.append(note((ox + qx) / 2 - 20, (oy + qy) / 2 - 16, "V_S", 13, color=RED))
    o.append(note(350, 268, "I_R + I_C1 = I, the current in Z. The charging current pulls I forward, so I lags less than I_R.", 12))
    o.append(note(350, 288, "Then the drops IR and jIX are added to V_R exactly as in the short line.", 12))
    write("c-ps6-pi-phasor", svg(700, 302, "\n".join(o)))


def fig_two_port():
    o = []
    o.append(note(345, 20, "Any line seen from outside: a box with two terminals at each end", 13, weight="600"))
    o.append(rbox(250, 50, 440, 160, "currentColor", BLUE, 0.08))
    o.append(note(345, 92, "the line", 14, weight="600")); o.append(note(345, 115, "(short, π, T or long)", 12, color=GRAY))
    for y in (70, 140):
        o.append(line(110, y, 250, y)); o.append(line(440, y, 580, y))
    o.append(term(110, 70)); o.append(term(110, 140)); o.append(term(580, 70)); o.append(term(580, 140))
    o.append(vec(150, 58, 210, 58, GREEN, 1.8, head=7)); o.append(note(180, 44, "I_S", 12, color=GREEN))
    o.append(vec(480, 58, 540, 58, GREEN, 1.8, head=7)); o.append(note(510, 44, "I_R", 12, color=GREEN))
    o.append(note(90, 105, "V_S", 13, color=RED, anchor="end")); o.append(note(600, 105, "V_R", 13, color=BLUE, anchor="start"))
    o.append(note(345, 192, "V_S = A·V_R + B·I_R", 14, color=PURPLE, weight="600"))
    o.append(note(345, 216, "I_S = C·V_R + D·I_R", 14, color=PURPLE, weight="600"))
    o.append(note(345, 244, "Know the receiving end (V_R, I_R) → the four constants give the sending end (V_S, I_S).", 12))
    write("c-ps6-two-port", svg(690, 258, "\n".join(o)))


def fig_abcd_tests():
    o = []
    for k, (title, short) in enumerate([("Test 1: receiving end OPEN (I_R = 0)", False), ("Test 2: receiving end SHORTED (V_R = 0)", True)]):
        x0 = 10 + 345 * k
        o.append(note(x0 + 165, 22, title, 12, weight="600"))
        o.append(rbox(x0 + 110, 50, x0 + 220, 130, "currentColor", BLUE, 0.08)); o.append(note(x0 + 165, 90, "line", 13))
        o.append(line(x0 + 40, 65, x0 + 110, 65)); o.append(line(x0 + 40, 115, x0 + 110, 115))
        o.append(source(x0 + 40, 90, 16)); o.append(line(x0 + 40, 65, x0 + 40, 74)); o.append(line(x0 + 40, 106, x0 + 40, 115))
        o.append(line(x0 + 220, 65, x0 + 270, 65)); o.append(line(x0 + 220, 115, x0 + 270, 115))
        if short:
            o.append(cline(x0 + 270, 65, x0 + 270, 115, RED, 3)); o.append(note(x0 + 280, 90, "short", 11, color=RED, anchor="start"))
            o.append(vec(x0 + 228, 55, x0 + 262, 55, GREEN, 1.6, head=6)); o.append(note(x0 + 245, 42, "I_R", 11, color=GREEN))
            o.append(note(x0 + 165, 160, "B = V_S / I_R   (ohm)", 13, color=PURPLE, weight="600"))
            o.append(note(x0 + 165, 184, "D = I_S / I_R   (no unit)", 13, color=PURPLE, weight="600"))
            o.append(note(x0 + 165, 212, "B is the impedance the source", 11)); o.append(note(x0 + 165, 228, "pushes current through.", 11))
        else:
            o.append(term(x0 + 270, 65)); o.append(term(x0 + 270, 115)); o.append(note(x0 + 286, 90, "V_R", 12, color=BLUE, anchor="start"))
            o.append(note(x0 + 165, 160, "A = V_S / V_R   (no unit)", 13, color=PURPLE, weight="600"))
            o.append(note(x0 + 165, 184, "C = I_S / V_R   (siemens)", 13, color=PURPLE, weight="600"))
            o.append(note(x0 + 165, 212, "C is the charging current", 11)); o.append(note(x0 + 165, 228, "per volt at no load.", 11))
    write("c-ps6-abcd-tests", svg(690, 245, "\n".join(o)))


def fig_cascade():
    o = []
    o.append(note(345, 20, "Two networks in a row (cascade)", 13, weight="600"))
    for x, lab in ((150, "network 1"), (380, "network 2")):
        o.append(rbox(x, 50, x + 160, 130, "currentColor", BLUE, 0.08))
        o.append(note(x + 80, 78, lab, 13, weight="600"))
        o.append(note(x + 80, 104, "A" + lab[-1] + "  B" + lab[-1] + "  C" + lab[-1] + "  D" + lab[-1], 12, color=PURPLE))
    for y in (65, 115):
        o.append(line(90, y, 150, y)); o.append(line(310, y, 380, y)); o.append(line(540, y, 600, y))
    o.append(note(78, 90, "V_S, I_S", 12, color=RED, anchor="end")); o.append(note(345, 90, "V_M, I_M", 12, color=ORANGE))
    o.append(note(612, 90, "V_R, I_R", 12, color=BLUE, anchor="start"))
    o.append(note(345, 162, "Network 2 turns (V_R, I_R) into (V_M, I_M); network 1 then turns (V_M, I_M) into (V_S, I_S).", 12))
    o.append(note(345, 184, "So the whole thing = [matrix 1] × [matrix 2], in the order the power flows (S side first).", 12, weight="600"))
    write("c-ps6-cascade", svg(690, 200, "\n".join(o)))


# ---- lesson 3
def fig_slice():
    o = []
    yt, yb = 80, 180
    o.append(note(345, 20, "Zoom in on one tiny slice of a long line, of length dx", 13, weight="600"))
    o.append(line(60, yt, 230, yt)); o.append(rbox(230, yt - 10, 330, yt + 10, PURPLE, PURPLE, 0.1))
    o.append(note(280, yt - 24, "z·dx  (series)", 12, color=PURPLE))
    o.append(line(330, yt, 620, yt)); o.append(line(60, yb, 620, yb))
    o.append(line(450, yt, 450, 115)); o.append(rbox(438, 115, 462, 145, BLUE, BLUE, 0.1)); o.append(line(450, 145, 450, yb))
    o.append(note(470, 130, "y·dx  (shunt)", 12, color=BLUE, anchor="start"))
    o.append(term(60, yt)); o.append(term(60, yb)); o.append(term(620, yt)); o.append(term(620, yb))
    o.append(note(48, 130, "V + dV", 13, color=RED, anchor="end")); o.append(note(632, 130, "V", 13, color=BLUE, anchor="start"))
    o.append(vec(110, yt - 12, 170, yt - 12, GREEN, 1.6, head=6)); o.append(note(140, yt - 26, "I + dI", 12, color=GREEN))
    o.append(vec(530, yt - 12, 590, yt - 12, GREEN, 1.6, head=6)); o.append(note(560, yt - 26, "I", 12, color=GREEN))
    o.append(vec(470, 96, 470, 112, BLUE, 1.6, head=6)); o.append(note(482, 100, "dI", 11, color=BLUE, anchor="start"))
    o.append(vec(620, 212, 60, 212, GRAY, 1.4, head=8)); o.append(note(620, 228, "x = 0 at the receiving end", 11, color=GRAY, anchor="end"))
    o.append(note(60, 228, "x grows towards the sending end", 11, color=GRAY, anchor="start"))
    o.append(note(345, 256, "Series piece: the current I makes a small drop  →  dV = I · z · dx", 12))
    o.append(note(345, 276, "Shunt piece: the voltage V pushes a small current across  →  dI = V · y · dx", 12))
    write("c-ps6-slice", svg(690, 290, "\n".join(o)))


def fig_wave_snapshot():
    o = []
    X, Y, parts = axes(60, 50, 560, 150, 0, 3.1, -1.25, 1.25, "", "voltage")
    o += parts
    a = 0.22
    pts = [(x / 100, math.exp(-a * x / 100) * math.cos(2 * math.pi * x / 100)) for x in range(0, 311)]
    o.append(poly([(X(p), Y(q)) for p, q in pts], BLUE, 2.2))
    for s in (1, -1):
        o.append(poly([(X(x / 100), Y(s * math.exp(-a * x / 100))) for x in range(0, 311, 5)], RED, 1.3, "5 4"))
    o.append(cline(X(1), Y(1.0), X(2), Y(1.0), PURPLE, 1.4)); o.append(arrow_head(X(2), Y(1.0), "right")); o.append(arrow_head(X(1), Y(1.0), "left"))
    o.append(note(X(1.5), Y(1.0) - 12, "one wavelength λ = 2π/β", 12, color=PURPLE))
    o.append(note(X(3.1), Y(-1.25) + 6, "distance along the line →", 12, anchor="end"))
    o.append(note(X(2.75), Y(1.13), "dashed: size shrinks as e^(−αx)", 12, color=RED))
    o.append(note(340, 225, "β (phase constant): how many radians the angle turns per km. A full turn (2π) takes one wavelength.", 12))
    o.append(note(340, 245, "α (attenuation constant): how fast the size shrinks per km. Lossless line: α = 0, no shrinking.", 12))
    o.append(note(340, 22, "A snapshot of the voltage wave along a line at one instant", 13, weight="600"))
    write("c-ps6-wave-snapshot", svg(690, 260, "\n".join(o)))


def fig_equiv_pi():
    o = []
    y1, y2 = 70, 160
    o.append(note(345, 22, "Equivalent π of a long line: the nominal π with two small corrections", 13, weight="600"))
    o.append(line(150, y1, 250, y1)); o.append(rbox(250, y1 - 10, 440, y1 + 10, PURPLE, PURPLE, 0.1)); o.append(line(440, y1, 540, y1))
    o.append(note(345, y1 - 24, "Z' = Z × sinh(γl) / (γl)", 13, color=PURPLE))
    o.append(line(150, y2, 540, y2))
    for x in (190, 500):
        o.append(line(x, y1, x, 110)); o.append(cap_v(x, 115, BLUE)); o.append(line(x, 120, x, y2))
    o.append(note(176, 115, "Y'/2", 12, color=BLUE, anchor="end")); o.append(note(514, 115, "Y'/2", 12, color=BLUE, anchor="start"))
    o.append(note(345, 115, "Y'/2 = (Y/2) × tanh(γl/2) / (γl/2)", 13, color=BLUE))
    o.append(term(150, y1)); o.append(term(150, y2)); o.append(term(540, y1)); o.append(term(540, y2))
    o.append(note(345, 190, "For a 300 km line the two factors are only about 0.984 and 1.008,", 12))
    o.append(note(345, 210, "so the nominal π (factors taken as 1) is within about 2 %: that is why it works up to ~250 km.", 12))
    write("c-ps6-equiv-pi", svg(690, 225, "\n".join(o)))


# ---- lesson 4
def fig_var_balance():
    o = []
    X, Y, parts = axes(70, 50, 520, 190, 0, 2.0, 0, 2.4, "load (in multiples of SIL)", "reactive power")
    o += parts
    o.append(poly([(X(0), Y(1)), (X(2), Y(1))], BLUE, 2.4))
    o.append(poly([(X(x / 50), Y((x / 50) ** 2)) for x in range(0, 76)], RED, 2.4))
    o.append(cline(X(1), Y(1), X(1), Y(0), GRAY, 1.2, "4 3")); o.append(dot(X(1), Y(1), 4.5))
    o.append(note(X(1), Y(0) + 14, "SIL", 12, weight="600"))
    o.append(note(X(1.35), Y(1) - 12, "VAR made by C (grows as V², nearly fixed)", 12, color=BLUE, anchor="start"))
    o.append(note(X(1.4), Y(2.05), "VAR used by L (grows as I²)", 12, color=RED, anchor="end"))
    o.append(note(X(0.5), Y(1.55), "made > used:", 12, color=GREEN)); o.append(note(X(0.5), Y(1.38), "voltage RISES", 12, color=GREEN, weight="600"))
    o.append(note(X(0.5), Y(1.21), "(add shunt reactors)", 11, color=GREEN))
    o.append(note(X(1.62), Y(0.62), "used > made:", 12, color=ORANGE)); o.append(note(X(1.62), Y(0.45), "voltage FALLS", 12, color=ORANGE, weight="600"))
    o.append(note(X(1.62), Y(0.28), "(add capacitors)", 11, color=ORANGE))
    o.append(note(345, 22, "Where SIL comes from: the line's two VAR 'taps' balance", 13, weight="600"))
    write("c-ps6-var-balance", svg(690, 285, "\n".join(o)))


def fig_p_delta():
    o = []
    X, Y, parts = axes(70, 50, 500, 170, 0, 190, 0, 1.15, "", "P")
    o.append(note(X(190) + 20, Y(0), "δ", 13, anchor="start"))
    o += parts
    o.append(poly([(X(d), Y(math.sin(math.radians(d)))) for d in range(0, 181, 2)], BLUE, 2.4))
    o.append(cline(X(90), Y(1), X(90), Y(0), GRAY, 1.2, "4 3")); o.append(cline(X(0), Y(1), X(90), Y(1), GRAY, 1.2, "4 3"))
    for d, lab in ((90, "90°"), (180, "180°")):
        o.append(note(X(d), Y(0) + 14, lab, 12))
    o.append(note(X(0) - 6, Y(1), "P_max", 12, anchor="end", color=PURPLE))
    o.append(dot(X(30), Y(0.5), 4.5, GREEN)); o.append(note(X(30) + 8, Y(0.5) + 14, "normal working point (δ ≈ 30°)", 11, color=GREEN, anchor="start"))
    o.append(note(X(45), Y(1.08), "stable side: more δ gives more P", 11, color=GREEN))
    o.append(note(X(140), Y(1.08), "unstable side: more δ gives less P", 11, color=RED))
    o.append(note(345, 262, "P = (V_S · V_R / X) · sin δ ,  P_max = V_S · V_R / X  at δ = 90°", 13, color=PURPLE, weight="600"))
    o.append(note(345, 22, "Power sent over a line against the angle δ between V_S and V_R", 13, weight="600"))
    write("c-ps6-p-delta", svg(690, 276, "\n".join(o)))


def fig_loadability():
    o = []
    X, Y, parts = axes(70, 50, 520, 180, 0, 600, 0, 4.0, "", "power it can carry (× SIL)")
    o += parts
    pts = [(0, 3.2), (80, 3.0), (120, 2.5), (160, 2.05), (240, 1.6), (320, 1.3), (400, 1.12), (480, 1.0), (560, 0.9), (600, 0.86)]
    # smooth-ish curve through points
    o.append(poly([(X(a), Y(b)) for a, b in pts], RED, 2.4))
    for x in (80, 300):
        o.append(cline(X(x), Y(0), X(x), Y(3.95), GRAY, 1.1, "4 3"))
    o.append(note(X(40), Y(3.85), "thermal", 12, color=ORANGE, weight="600")); o.append(note(X(40), Y(3.85) + 15, "limit", 12, color=ORANGE))
    o.append(note(X(190), Y(3.85), "voltage-drop limit", 12, color=PURPLE, weight="600"))
    o.append(note(X(450), Y(3.85), "stability limit", 12, color=BLUE, weight="600"))
    o.append(note(X(300), Y(0) + 34, "line length (km)", 12))
    o.append(cline(X(0), Y(1), X(600), Y(1), GRAY, 1, "2 3"))
    for v in (1, 2, 3):
        o.append(note(X(0) - 6, Y(v), str(v), 12, anchor="end"))
    for v in (80, 300, 600):
        o.append(note(X(v), Y(0) + 14, str(v), 12))
    o.append(note(345, 290, "Approximate (St. Clair curve). The longer the line, the less power it can carry.", 12, color=GRAY))
    o.append(note(345, 22, "How much power an AC line can carry, against its length", 13, weight="600"))
    write("c-ps6-loadability", svg(690, 304, "\n".join(o)))


def fig_reactor():
    o = []
    yt, yb = 70, 180
    o.append(note(345, 22, "Cure for the Ferranti rise: a shunt reactor at the receiving end", 13, weight="600"))
    o.append(source(70, 125)); o.append(line(70, yt, 70, 105)); o.append(line(70, 145, 70, yb))
    o.append(line(70, yt, 180, yt)); o.append(coil_h(180, 280, yt, 4, PURPLE)); o.append(note(230, yt - 22, "line X", 12, color=PURPLE))
    o.append(line(280, yt, 600, yt)); o.append(line(70, yb, 600, yb))
    o.append(line(400, yt, 400, 120)); o.append(cap_v(400, 125, BLUE)); o.append(line(400, 130, 400, yb))
    o.append(note(382, 125, "line's own C", 11, color=BLUE, anchor="end"))
    o.append(line(540, yt, 540, 100)); o.append(coil_v(540, 100, 150, 4, RED)); o.append(line(540, 150, 540, yb))
    o.append(note(560, 125, "shunt reactor", 12, color=RED, anchor="start"))
    o.append(vec(415, 92, 415, 112, BLUE, 1.6, head=6)); o.append(note(424, 100, "I_C (leads V by 90°)", 11, color=BLUE, anchor="start"))
    o.append(vec(555, 158, 555, 174, RED, 1.6, head=6)); o.append(note(566, 166, "I_L (lags V by 90°)", 11, color=RED, anchor="start"))
    o.append(note(345, 208, "The reactor's current lags V by 90°; the charging current leads V by 90°. They cancel.", 12))
    o.append(note(345, 228, "So almost no current flows through the line X at no load, and the voltage stops rising.", 12))
    o.append(note(345, 248, "At heavy load the reactor is switched off (then the line needs all its own VAR).", 12, color=GRAY))
    write("c-ps6-reactor", svg(690, 262, "\n".join(o)))


# ---- lesson 5
def fig_wavefront():
    o = []
    yt, yb = 70, 140
    xf = 380
    o.append(note(345, 22, "A switched-on voltage moves along the line as a wave front", 13, weight="600"))
    o.append(f'<rect x="40" y="{yt}" width="{xf - 40}" height="{yb - yt}" fill="{BLUE}" fill-opacity="0.15" stroke="none"/>')
    o.append(line(40, yt, 640, yt)); o.append(line(40, yb, 640, yb)); o.append(cline(xf, yt - 6, xf, yb + 6, BLUE, 2.4))
    o.append(note(210, 98, "already reached: voltage V,", 12, color=BLUE)); o.append(note(210, 116, "current I", 12, color=BLUE))
    o.append(note(520, 105, "not reached yet: 0 V, 0 A", 12, color=GRAY))
    o.append(vec(xf + 6, 55, xf + 70, 55, RED, 2, head=8)); o.append(note(xf + 40, 42, "speed v", 12, color=RED))
    o.append(f'<rect x="{xf}" y="{yt}" width="50" height="{yb - yt}" fill="{ORANGE}" fill-opacity="0.18" stroke="{ORANGE}" stroke-dasharray="3 3"/>')
    o.append(note(xf + 25, yb + 16, "v·dt", 11, color=ORANGE))
    o.append(note(345, 182, "In a small time dt the front moves on by v·dt. That new piece of line must be filled:", 12))
    o.append(note(345, 204, "charge it gets = (c·v·dt)·V   →   current I = c·v·V", 12, color=BLUE))
    o.append(note(345, 226, "magnetic flux it gets = (l·v·dt)·I   →   voltage V = l·v·I", 12, color=PURPLE))
    o.append(note(345, 252, "Multiply the two: v = 1/√(lc).   Divide them: V/I = √(l/c) = Z_c.", 13, weight="600"))
    write("c-ps6-wavefront", svg(690, 268, "\n".join(o)))


def fig_lightning():
    o = []
    y = 110
    o.append(note(345, 22, "Lightning strikes the middle of a line", 13, weight="600"))
    o.append(line(40, y, 650, y))
    bolt = [(352, 34), (330, 72), (345, 72), (325, 106), (362, 62), (346, 62), (366, 34)]
    o.append('<polygon points="' + " ".join(f"{a},{b}" for a, b in bolt) + f'" fill="{ORANGE}" stroke="{ORANGE}"/>')
    o.append(note(380, 50, "current I", 12, color=ORANGE, anchor="start"))
    o.append(vec(320, y + 14, 180, y + 14, RED, 2, head=8)); o.append(note(250, y + 30, "I/2", 12, color=RED))
    o.append(vec(370, y + 14, 510, y + 14, RED, 2, head=8)); o.append(note(440, y + 30, "I/2", 12, color=RED))
    o.append(note(120, y - 14, "this side looks like Z_c", 12, color=BLUE)); o.append(note(570, y - 14, "this side looks like Z_c", 12, color=BLUE))
    o.append(note(345, 175, "The stroke sees two Z_c in parallel = Z_c / 2,", 12))
    o.append(note(345, 197, "so the voltage of the waves is V = I × Z_c / 2  (each wave carries I/2).", 13, color=PURPLE, weight="600"))
    write("c-ps6-lightning", svg(690, 212, "\n".join(o)))


def fig_junction():
    o = []
    o.append(note(345, 22, "A wave reaches a junction where the surge impedance changes", 13, weight="600"))
    o.append(line(40, 70, 350, 70)); o.append(line(40, 130, 350, 130))
    o.append(f'<rect x="350" y="80" width="300" height="40" fill="{GRAY}" fill-opacity="0.25" stroke="currentColor" stroke-width="1.6"/>')
    o.append(cline(350, 50, 350, 150, GRAY, 1.2, "4 3"))
    o.append(note(190, 100, "overhead line, Z₁", 12)); o.append(note(500, 100, "cable, Z₂", 12))
    o.append(vec(120, 48, 300, 48, BLUE, 2, head=8)); o.append(note(210, 36, "incident V", 12, color=BLUE))
    o.append(vec(300, 152, 120, 152, RED, 2, head=8)); o.append(note(210, 168, "reflected Γ·V", 12, color=RED))
    o.append(vec(400, 60, 600, 60, GREEN, 2, head=8)); o.append(note(500, 47, "transmitted τ·V", 12, color=GREEN))
    o.append(note(345, 198, "Rule 1: at the joint there is only one voltage:  V + ΓV = τV", 12))
    o.append(note(345, 218, "Rule 2: current in = current out:  V/Z₁ − ΓV/Z₁ = τV/Z₂", 12))
    o.append(note(345, 244, "Γ = (Z₂ − Z₁)/(Z₂ + Z₁),    τ = 2Z₂/(Z₁ + Z₂) = 1 + Γ", 13, color=PURPLE, weight="600"))
    write("c-ps6-junction", svg(690, 258, "\n".join(o)))


def fig_thevenin_end():
    o = []
    o.append(note(345, 22, "The handy trick: at the end, the arriving wave acts like a source 2V behind Z₁", 13, weight="600"))
    o.append(line(40, 70, 230, 70)); o.append(line(40, 140, 230, 140))
    o.append(rbox(230, 60, 300, 150, "currentColor", GRAY, 0.15)); o.append(note(265, 105, "Z₂", 13))
    o.append(vec(70, 55, 190, 55, BLUE, 2, head=8)); o.append(note(130, 42, "incident V on line Z₁", 12, color=BLUE))
    o.append(note(345, 105, "same as", 13, weight="600"))
    o.append(source(430, 105, 22)); o.append(note(400, 105, "2V", 13, color=RED, anchor="end"))
    o.append(line(430, 70, 430, 83)); o.append(line(430, 127, 430, 140))
    o.append(line(430, 70, 480, 70)); o.append(rbox(480, 61, 550, 79, BLUE)); o.append(note(515, 52, "Z₁", 12, color=BLUE))
    o.append(line(550, 70, 620, 70)); o.append(line(430, 140, 620, 140))
    o.append(rbox(605, 85, 635, 125, "currentColor", GRAY, 0.15)); o.append(note(648, 105, "Z₂", 13, anchor="start"))
    o.append(line(620, 70, 620, 85)); o.append(line(620, 125, 620, 140))
    o.append(note(345, 180, "Voltage at the end = 2V × Z₂/(Z₁ + Z₂) = τV  (a simple potential divider)", 13, color=PURPLE, weight="600"))
    o.append(note(345, 206, "Open end (Z₂ = ∞): 2V.    Short (Z₂ = 0): 0.    Matched (Z₂ = Z₁): V.", 12))
    o.append(note(345, 226, "Put an L or a C in place of Z₂ and it is a simple RL or RC circuit with resistance Z₁.", 12))
    write("c-ps6-thevenin-end", svg(690, 240, "\n".join(o)))


def fig_lc_ends():
    o = []
    for k, (title, f, col, lab) in enumerate([
            ("Inductor at the end", lambda t: 2 * math.exp(-t), RED, "time constant L/Z₁"),
            ("Capacitor at the end", lambda t: 2 * (1 - math.exp(-t)), BLUE, "time constant Z₁·C")]):
        x0 = 30 + 340 * k
        X, Y, parts = axes(x0 + 30, 55, 250, 120, 0, 5, 0, 2.3, "time", "voltage at end")
        o += parts
        o.append(poly([(X(t / 20), Y(f(t / 20))) for t in range(0, 101)], col, 2.4))
        o.append(cline(X(0), Y(2), X(5), Y(2), GRAY, 1, "4 3")); o.append(note(X(0) - 6, Y(2), "2V", 12, anchor="end"))
        o.append(note(x0 + 155, 30, title, 12, weight="600"))
        o.append(note(x0 + 155, 205, lab, 11, color=col))
    o.append(note(345, 228, "An inductor's current cannot jump, so at first it acts as an OPEN end (2V), later as a short (0).", 12))
    o.append(note(345, 248, "A capacitor's voltage cannot jump, so at first it acts as a SHORT (0), later as an open end (2V).", 12))
    write("c-ps6-lc-ends", svg(690, 262, "\n".join(o)))


def fig_lattice():
    o = []
    xa, xb, y0, dt = 130, 470, 60, 44
    o.append(note(345, 20, "Lattice (Bewley) diagram: a 100 kV wave bouncing between the two ends", 13, weight="600"))
    o.append(cline(xa, y0, xa, y0 + 8 * dt + 10, "currentColor", 2)); o.append(cline(xb, y0, xb, y0 + 8 * dt + 10, "currentColor", 2))
    o.append(note(xa, y0 - 14, "sending end, Γ = −0.5", 11, color=ORANGE)); o.append(note(xb, y0 - 14, "open end, Γ = +1", 11, color=GREEN))
    o.append(vec(40, y0, 40, y0 + 8 * dt, GRAY, 1.2, head=7)); o.append(note(30, y0 + 4 * dt, "time", 11, color=GRAY, anchor="end"))
    waves = [100, 100, -50, -50, 25, 25, -12.5, -12.5]
    for k, w in enumerate(waves):
        xs, xe = (xa, xb) if k % 2 == 0 else (xb, xa)
        ys, ye = y0 + k * dt, y0 + (k + 1) * dt
        col = BLUE if w > 0 else RED
        o.append(vec(xs, ys, xe, ye, col, 1.6, head=7))
        mx, my = (xs + xe) / 2, (ys + ye) / 2
        o.append(note(mx + (14 if k % 2 == 0 else -14), my - 8, f"{w:+g}", 11, color=col, anchor="start" if k % 2 == 0 else "end"))
    for k in range(9):
        o.append(note(xa - 10, y0 + k * dt, f"{k}T", 10, color=GRAY, anchor="end"))
    totals = [(1, "200"), (3, "200 − 100 = 100"), (5, "100 + 50 = 150"), (7, "150 − 25 = 125")]
    for k, s in totals:
        o.append(dot(xb, y0 + k * dt, 3.5, GREEN)); o.append(note(xb + 12, y0 + k * dt, f"t = {k}T: {s} kV", 11, color=GREEN, anchor="start"))
    o.append(note(xb + 12, y0 + 8 * dt, "… settles at 133 kV", 11, color=GREEN, anchor="start", weight="600"))
    o.append(note(345, y0 + 8 * dt + 34, "T = time for one trip along the line. Each arrival at the open end adds the wave twice (it doubles).", 11))
    write("c-ps6-lattice", svg(690, y0 + 8 * dt + 48, "\n".join(o)))


FIGS2 = {"c-ps6-four-constants": fig_four_constants, "c-ps6-short-circuit": fig_short_circuit, "c-ps6-pf-phasors": fig_pf_phasors,
         "c-ps6-charging-spread": fig_charging_spread, "c-ps6-pi-phasor": fig_pi_phasor, "c-ps6-two-port": fig_two_port,
         "c-ps6-abcd-tests": fig_abcd_tests, "c-ps6-cascade": fig_cascade, "c-ps6-slice": fig_slice,
         "c-ps6-wave-snapshot": fig_wave_snapshot, "c-ps6-equiv-pi": fig_equiv_pi, "c-ps6-var-balance": fig_var_balance,
         "c-ps6-p-delta": fig_p_delta, "c-ps6-loadability": fig_loadability, "c-ps6-reactor": fig_reactor,
         "c-ps6-wavefront": fig_wavefront, "c-ps6-lightning": fig_lightning, "c-ps6-junction": fig_junction,
         "c-ps6-thevenin-end": fig_thevenin_end, "c-ps6-lc-ends": fig_lc_ends, "c-ps6-lattice": fig_lattice}

FIGS = {"c-ps6-short-phasor": fig_short_phasor, "c-ps6-pi-t": fig_pi_t, "c-ps6-distributed": fig_distributed,
        "c-ps6-sil": fig_sil, "c-ps6-ferranti": fig_ferranti, "c-ps6-waves": fig_waves}
FIGS.update(FIGS2)

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
