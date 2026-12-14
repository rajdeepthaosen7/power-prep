"""Concept figures for Electric Circuits Ch 9 (coupled circuits).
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


def coil(o, x, y, n=4, r=10):
    d = f"M{x},{y}"
    for i in range(n):
        d += f" a{r},{r} 0 0,1 {2 * r},0"
    o.append(f'<path d="{d}" {L}/>')
    return x + 2 * r * n


def pair(o, x0, y, aid):
    o.append(line(x0 - 30, y, x0, y))
    e = coil(o, x0, y)
    o.append(line(e, y, e + 40, y))
    e2 = coil(o, e + 40, y)
    o.append(line(e2, y, e2 + 30, y))
    o.append(circle(x0 + 6, y - 18, 3.5, 'fill="currentColor" stroke="none"'))
    if aid:
        o.append(circle(e + 46, y - 18, 3.5, 'fill="currentColor" stroke="none"'))
    else:
        o.append(circle(e2 - 6, y - 18, 3.5, 'fill="currentColor" stroke="none"'))
    o.append(vec(x0 - 30, y + 14, x0 - 4, y + 14, RED, 1.6, head=6)); o.append(ctext(x0 - 30, y + 26, "i", RED, 12, anchor="start"))
    o.append(ctext(x0 + 40, y + 22, "L1", "currentColor", 12)); o.append(ctext(e + 80, y + 22, "L2", "currentColor", 12))


def fig_dots():
    o = []
    pair(o, 60, 80, True)
    o.append(ctext(160, 125, "current enters both dotted ends: fluxes add", GREEN, 12, italic=False))
    o.append(ctext(160, 145, "L = L1 + L2 + 2M (series aiding)", GREEN, 13, italic=False))
    pair(o, 400, 80, False)
    o.append(ctext(500, 125, "enters one dot, leaves the other: fluxes oppose", RED, 12, italic=False))
    o.append(ctext(500, 145, "L = L1 + L2 − 2M (series opposing)", RED, 13, italic=False))
    o.append(ctext(330, 190, "M = k√(L1 L2), 0 ≤ k ≤ 1. Measure both: M = (L_aid − L_opp) / 4", "currentColor", 12, italic=False))
    write("ec9-dots", svg(680, 205, "\n".join(o)))



# ---------------------------------------------------------------- new concept figures (Dec 2026 rewrite)
import figkit as fk  # noqa: E402

CC = "currentColor"
GRAY = fk.GRAY


def W(*pts, color=CC, width=1.6):
    return fk.poly(list(pts), color, width)


def coilv(x, y1, y2, n=4, right=True, color=CC):
    """Vertical winding: n half-circle bumps, bulging right (or left)."""
    h = (y2 - y1) / n
    sw = 1 if right else 0
    d = f"M {x:.1f} {y1:.1f} " + "".join(f"a {h / 2:.1f} {h / 2:.1f} 0 0 {sw} 0 {h:.1f} " for _ in range(n))
    return fk.path(d, color)


def coilh(x1, x2, y, n=4, up=True, color=CC):
    w = (x2 - x1) / n
    sw = 1 if up else 0
    d = f"M {x1:.1f} {y:.1f} " + "".join(f"a {w / 2:.1f} {w / 2:.1f} 0 0 {sw} {w:.1f} 0 " for _ in range(n))
    return fk.path(d, color)


def term(x, y):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" stroke="currentColor" stroke-width="1.4" fill="none"/>'


def T(x, y, s, color=CC, size=13, anchor="middle", weight=None, italic=False):
    return fk.ctext(x, y, s, color, size, anchor=anchor, italic=italic, weight=weight)


def loop_arrow(cx, cy, r, label, color):
    """Clockwise mesh-current arrow with its label in the middle."""
    pts = []
    for k in range(41):
        t = math.radians(-60 + 290 * k / 40)
        pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    out = [fk.poly(pts[:-3], color, 1.6)]
    out.append(fk.vec(pts[-4][0], pts[-4][1], pts[-1][0], pts[-1][1], color, 1.6, head=8))
    out.append(T(cx, cy, label, color, 13, italic=True))
    return "\n".join(out)


def diamond(x, y, s, plus_top, label, color, anchor="end", dx=-22):
    out = [fk.polygon([(x, y - s), (x + s, y), (x, y + s), (x - s, y)], color, fill=color, op=0.08, width=1.6)]
    out.append(T(x, y - s / 2 + 1, "+" if plus_top else "−", color, 11))
    out.append(T(x, y + s / 2 - 1, "−" if plus_top else "+", color, 11))
    out.append(T(x + dx, y, label, color, 13, anchor=anchor, italic=True))
    return "\n".join(out)


def zbox_h(x1, x2, y, label, color=CC, dy=-20):
    return fk.rbox(x1, y - 9, x2, y + 9, color) + T((x1 + x2) / 2, y + dy, label, color, 13, italic=True)


def zbox_v(x, y1, y2, label, color=CC, dx=16, anchor="start"):
    return fk.rbox(x - 9, y1, x + 9, y2, color) + T(x + dx, (y1 + y2) / 2, label, color, 13, anchor=anchor, italic=True)


def core_ring(xo1, yo1, xo2, yo2, xi1, yi1, xi2, yi2):
    d = (f"M {xo1} {yo1} H {xo2} V {yo2} H {xo1} Z M {xi1} {yi1} H {xi2} V {yi2} H {xi1} Z")
    return (f'<path d="{d}" fill="{GRAY}" fill-opacity="0.18" fill-rule="evenodd" stroke="{CC}" stroke-width="1.4"/>')


def flux_loop(x1, y1, x2, y2, color=GREEN):
    out = [fk.rbox(x1, y1, x2, y2, color, dash="6 4", width=1.6)]
    xm = (x1 + x2) / 2
    out.append(fk.vec(xm - 20, y1, xm + 16, y1, color, 2, head=9))
    out.append(fk.vec(xm + 20, y2, xm - 16, y2, color, 2, head=9))
    return "\n".join(out)


def winding(xl, xr, ytop, nt, kind, side, p=24, s=8, arrow=None):
    """A helix on a vertical limb. kind A: front strokes run left to right; B: right to left.
    side: which side the two leads leave from. Returns (svg, start_point, end_point)."""
    o = []
    front = []
    back = []
    a, b = (xl, xr) if kind == "A" else (xr, xl)   # front stroke runs a -> b
    y = ytop
    start_side = a
    lead_x = xl if side == "left" else xr
    if start_side != lead_x:   # begin with a hidden half turn from the lead side
        back.append(((lead_x, ytop - p + s), (a, ytop)))
        start = (lead_x, ytop - p + s)
    else:
        start = (a, ytop)
    for k in range(nt):
        y = ytop + k * p
        front.append(((a, y), (b, y + s)))
        if k < nt - 1:
            back.append(((b, y + s), (a, y + p)))
    end = (b, y + s)
    if b != lead_x:
        back.append(((b, y + s), (lead_x, y + p)))
        end = (lead_x, y + p)
    for (p1, p2) in back:
        o.append(fk.cline(p1[0], p1[1], p2[0], p2[1], GRAY, 1.4, dash="3 3"))
    for (p1, p2) in front:
        o.append(fk.cline(p1[0], p1[1], p2[0], p2[1], CC, 2.2))
    if arrow:
        (p1, p2) = front[0]
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
        ux, uy = (p2[0] - p1[0]), (p2[1] - p1[1])
        ln = math.hypot(ux, uy)
        o.append(fk.vec(mx - 9 * ux / ln, my - 9 * uy / ln, mx + 9 * ux / ln, my + 9 * uy / ln, arrow, 2.4, head=8))
    return "\n".join(o), start, end


def fig_flux_sharing():
    o = []
    # mutual loops (blue), drawn first
    for (yi, yr, bx) in ((166, 46, 60), (160, 64, 72)):
        d = (f"M 105 {yi} L 455 {yi} C {560 - bx} {yi} {560 - bx} {yr} 455 {yr} L 105 {yr} "
             f"C {bx} {yr} {bx} {yi} 105 {yi} Z")
        o.append(fk.path(d, BLUE, 1.5))
    o.append(fk.vec(265, 166, 290, 166, BLUE, 1.8, head=8))
    o.append(fk.vec(300, 46, 270, 46, BLUE, 1.8, head=8))
    # leakage loop (orange)
    d = "M 125 152 L 240 152 C 272 152 272 112 240 112 L 125 112 C 93 112 93 152 125 152 Z"
    o.append(fk.path(d, ORANGE, 1.5))
    o.append(fk.vec(190, 112, 168, 112, ORANGE, 1.8, head=8))
    # rings
    for x in range(130, 231, 20):
        o.append(f'<ellipse cx="{x}" cy="170" rx="6" ry="27" stroke="currentColor" stroke-width="1.8" fill="none"/>')
    for x in range(330, 431, 20):
        o.append(f'<ellipse cx="{x}" cy="170" rx="6" ry="27" stroke="currentColor" stroke-width="1.8" fill="none"/>')
    # leads
    o.append(W((130, 197), (130, 250))); o.append(term(130, 253))
    o.append(W((230, 197), (230, 250))); o.append(term(230, 253))
    o.append(fk.vec(118, 248, 118, 214, RED, 1.8, head=8)); o.append(T(108, 232, "i1", RED, 13, "end", italic=True))
    o.append(W((330, 197), (330, 250))); o.append(term(330, 253))
    o.append(W((430, 197), (430, 250))); o.append(term(430, 253))
    o.append(T(345, 253, "+", PURPLE, 14)); o.append(T(415, 253, "−", PURPLE, 14))
    o.append(T(380, 253, "v2", PURPLE, 13, italic=True))
    o.append(T(180, 280, "coil 1: N1 turns, carries i1", CC, 12))
    o.append(T(380, 280, "coil 2: N2 turns, open (i2 = 0)", CC, 12))
    o.append(T(280, 22, "φ21 (blue): mutual flux, passes through coil 1 AND coil 2", BLUE, 12))
    o.append(T(182, 92, "φ11 (orange): leakage, links coil 1 only", ORANGE, 12))
    o.append(T(280, 312, "φ1 = φ11 + φ21.   Only φ21 links coil 2, so only φ21 makes v2.   (The lines close the same way below the axis.)", CC, 11))
    write("ec9-flux-sharing", svg(580, 325, "\n".join(o)))


def fig_dot_winding():
    o = []
    for x0, kind2, title, rows in (
            (0, "A", "(a) coil 2 wound like coil 1", ["into A: flux goes up the left limb, then clockwise",
                                                       "into C: flux UP the right limb: fights it",
                                                       "into D: flux down: helps.  Dots on A and D"]),
            (350, "B", "(b) coil 2 wound the other way", ["into A: flux goes up the left limb, then clockwise",
                                                           "into C: flux DOWN the right limb: helps",
                                                           "so the dots go on A and C"])):
        o.append(T(x0 + 175, 22, title, CC, 13, weight="600"))
        o.append(core_ring(x0 + 60, 50, x0 + 300, 262, x0 + 100, 90, x0 + 260, 222))
        o.append(flux_loop(x0 + 80, 70, x0 + 280, 242))
        w1, s1, e1 = winding(x0 + 54, x0 + 106, 110, 4, "A", "left", arrow=RED)
        o.append(w1)
        o.append(W((x0 + 20, s1[1]), s1)); o.append(term(x0 + 17, s1[1]))
        o.append(W((x0 + 20, e1[1]), e1)); o.append(term(x0 + 17, e1[1]))
        o.append(T(x0 + 17, s1[1] - 16, "A", CC, 13, weight="600")); o.append(T(x0 + 17, e1[1] + 17, "B", CC, 13, weight="600"))
        o.append(fk.dot(x0 + 32, s1[1] - 10, 4, PURPLE))
        w2, s2, e2 = winding(x0 + 254, x0 + 306, 110, 4, kind2, "right", arrow=RED)
        o.append(w2)
        o.append(W(s2, (x0 + 335, s2[1]))); o.append(term(x0 + 338, s2[1]))
        o.append(W(e2, (x0 + 335, e2[1]))); o.append(term(x0 + 338, e2[1]))
        o.append(T(x0 + 338, s2[1] - 16, "C", CC, 13, weight="600")); o.append(T(x0 + 338, e2[1] + 17, "D", CC, 13, weight="600"))
        if kind2 == "A":
            o.append(fk.dot(x0 + 322, e2[1] + 10, 4, PURPLE))
        else:
            o.append(fk.dot(x0 + 322, s2[1] - 10, 4, PURPLE))
        o.append(T(x0 + 180, 156, "φ", GREEN, 15, italic=True))
        o.append(fk.lines(x0 + 180, 284, rows, 11.5, gap=15))
    o.append(T(350, 335, "Red arrows: the current on the front of each coil when current enters the TOP terminal. Grey dashes: wire behind the core.", GRAY, 11))
    write("ec9-dot-winding", svg(700, 345, "\n".join(o)))


def coupled_symbol(o, x0, dot2_top, core=False, i2_in=True, labels=True, y1=80, y2=160):
    """Two vertical coupled coils: coil 1 at x0+110 (bulges right), coil 2 at x0+190 (bulges left)."""
    o.append(coilv(x0 + 110, y1, y2, 4, True)); o.append(coilv(x0 + 190, y1, y2, 4, False))
    if core:
        o.append(fk.cline(x0 + 145, y1 - 5, x0 + 145, y2 + 5, CC, 1.6)); o.append(fk.cline(x0 + 155, y1 - 5, x0 + 155, y2 + 5, CC, 1.6))
    else:
        o.append(T(x0 + 150, (y1 + y2) / 2, "M", CC, 14, italic=True))
    o.append(W((x0 + 110, y1), (x0 + 110, y1 - 20), (x0 + 40, y1 - 20))); o.append(term(x0 + 37, y1 - 20))
    o.append(W((x0 + 110, y2), (x0 + 110, y2 + 20), (x0 + 40, y2 + 20))); o.append(term(x0 + 37, y2 + 20))
    o.append(W((x0 + 190, y1), (x0 + 190, y1 - 20), (x0 + 260, y1 - 20))); o.append(term(x0 + 263, y1 - 20))
    o.append(W((x0 + 190, y2), (x0 + 190, y2 + 20), (x0 + 260, y2 + 20))); o.append(term(x0 + 263, y2 + 20))
    o.append(fk.dot(x0 + 97, y1 + 3, 4, PURPLE))
    o.append(fk.dot(x0 + 203, (y1 + 3) if dot2_top else (y2 - 3), 4, PURPLE))
    if labels:
        o.append(T(x0 + 95, (y1 + y2) / 2, "L1", CC, 12, "end", italic=True))
        o.append(T(x0 + 205, (y1 + y2) / 2, "L2", CC, 12, "start", italic=True))


def vlabels(o, x, y1, y2, name, color, anchor):
    o.append(T(x, y1 + 12, "+", color, 15)); o.append(T(x, y2 - 12, "−", color, 15))
    o.append(T(x, (y1 + y2) / 2, name, color, 13, italic=True))


def fig_sign_rule():
    o = []
    for x0, top, title, eq in ((0, True, "(a) both currents enter dots: + M", ["v1 = L1 di1/dt + M di2/dt", "v2 = L2 di2/dt + M di1/dt"]),
                               (330, False, "(b) i2 enters the undotted end: − M", ["v1 = L1 di1/dt − M di2/dt", "v2 = L2 di2/dt − M di1/dt"])):
        o.append(T(x0 + 150, 20, title, GREEN if top else RED, 13, weight="600"))
        coupled_symbol(o, x0, top)
        o.append(fk.vec(x0 + 52, 60, x0 + 86, 60, RED, 1.8, head=8)); o.append(T(x0 + 68, 46, "i1", RED, 13, italic=True))
        o.append(fk.vec(x0 + 248, 60, x0 + 214, 60, BLUE, 1.8, head=8)); o.append(T(x0 + 232, 46, "i2", BLUE, 13, italic=True))
        vlabels(o, x0 + 22, 60, 180, "v1", CC, "end")
        vlabels(o, x0 + 280, 60, 180, "v2", CC, "start")
        o.append(fk.lines(x0 + 150, 212, eq, 13, gap=20))
    write("ec9-sign-rule", svg(640, 250, "\n".join(o)))


def fig_parallel():
    o = []
    for x0, aid, title, eq in ((0, True, "(a) parallel aiding: dots at the same end", "L = (L1L2 − M²) / (L1 + L2 − 2M)"),
                               (330, False, "(b) parallel opposing: dots at opposite ends", "L = (L1L2 − M²) / (L1 + L2 + 2M)")):
        o.append(T(x0 + 160, 20, title, GREEN if aid else RED, 12.5, weight="600"))
        o.append(W((x0 + 45, 60), (x0 + 250, 60))); o.append(W((x0 + 45, 200), (x0 + 250, 200)))
        o.append(term(x0 + 42, 60)); o.append(term(x0 + 42, 200))
        for x in (x0 + 150, x0 + 250):
            o.append(W((x, 60), (x, 90))); o.append(coilv(x, 90, 170, 4, True)); o.append(W((x, 170), (x, 200)))
        o.append(fk.dot(x0 + 137, 93, 4, PURPLE))
        o.append(fk.dot(x0 + 237, 93 if aid else 167, 4, PURPLE))
        o.append(T(x0 + 200, 130, "M", CC, 14, italic=True))
        o.append(T(x0 + 128, 130, "L1", CC, 12, "end", italic=True)); o.append(T(x0 + 228, 130, "L2", CC, 12, "end", italic=True))
        o.append(fk.vec(x0 + 60, 50, x0 + 95, 50, RED, 1.8, head=8)); o.append(T(x0 + 77, 38, "i", RED, 13, italic=True))
        o.append(fk.vec(x0 + 140, 64, x0 + 140, 86, RED, 1.6, head=7)); o.append(T(x0 + 128, 75, "i1", RED, 12, "end", italic=True))
        o.append(fk.vec(x0 + 240, 64, x0 + 240, 86, RED, 1.6, head=7)); o.append(T(x0 + 228, 75, "i2", RED, 12, "end", italic=True))
        vlabels(o, x0 + 25, 60, 200, "v", CC, "end")
        o.append(T(x0 + 160, 228, "the same v across both coils; i = i1 + i2", CC, 11.5))
        o.append(T(x0 + 160, 250, eq, GREEN if aid else RED, 13))
    write("ec9-parallel", svg(660, 265, "\n".join(o)))


def fig_t_equiv():
    o = []
    o.append(T(150, 12, "two coils with one common terminal", CC, 13, weight="600"))
    o.append(coilv(110, 75, 155, 4, True)); o.append(coilv(190, 75, 155, 4, False))
    o.append(T(150, 115, "M", CC, 14, italic=True))
    o.append(W((110, 75), (110, 55), (40, 55))); o.append(term(37, 55))
    o.append(W((190, 75), (190, 55), (260, 55))); o.append(term(263, 55))
    o.append(W((110, 155), (110, 190))); o.append(W((190, 155), (190, 190)))
    o.append(W((40, 190), (260, 190))); o.append(term(37, 190)); o.append(term(263, 190))
    o.append(fk.dot(97, 78, 4, PURPLE)); o.append(fk.dot(203, 78, 4, PURPLE))
    o.append(T(95, 115, "L1", CC, 12, "end", italic=True)); o.append(T(205, 115, "L2", CC, 12, "start", italic=True))
    o.append(fk.vec(50, 45, 85, 45, RED, 1.8, head=8)); o.append(T(67, 33, "i1", RED, 13, italic=True))
    o.append(fk.vec(250, 45, 215, 45, BLUE, 1.8, head=8)); o.append(T(232, 33, "i2", BLUE, 13, italic=True))
    o.append(T(37, 120, "v1", CC, 13, italic=True)); o.append(T(263, 120, "v2", CC, 13, italic=True))
    o.append(T(305, 122, "=", CC, 30))
    o.append(T(495, 12, "the T-equivalent (no coupling left)", CC, 13, weight="600"))
    o.append(term(347, 55)); o.append(W((350, 55), (370, 55))); o.append(coilh(370, 450, 55, 4, True)); o.append(W((450, 55), (510, 55)))
    o.append(coilh(510, 590, 55, 4, True)); o.append(W((590, 55), (620, 55))); o.append(term(623, 55))
    o.append(fk.dot(480, 55, 3.5))
    o.append(W((480, 55), (480, 85))); o.append(coilv(480, 85, 160, 4, True)); o.append(W((480, 160), (480, 190)))
    o.append(W((350, 190), (620, 190))); o.append(term(347, 190)); o.append(term(623, 190))
    o.append(T(410, 33, "L1 − M", PURPLE, 13, italic=True)); o.append(T(550, 33, "L2 − M", PURPLE, 13, italic=True))
    o.append(T(503, 122, "M", PURPLE, 13, "start", italic=True))
    o.append(fk.vec(468, 92, 468, 120, ORANGE, 1.6, head=7)); o.append(T(462, 106, "i1 + i2", ORANGE, 12, "end", italic=True))
    o.append(T(330, 225, "Dots at the same ends (both away from the common wire). If one dot is moved: L1 + M, L2 + M and a shunt of −M.", CC, 11.5))
    write("ec9-t-equiv", svg(660, 240, "\n".join(o)))


def mesh_panel(o, oy, with_sources):
    xs, x1, x2, xr = 90, 240, 310, 440
    yt, yb = oy + 50, oy + 210
    o.append(fk.source(xs, oy + 130))
    o.append(T(xs - 24, oy + 112, "+", CC, 14))
    o.append(T(xs - 26, oy + 132, "Vs = 10 V", CC, 12, "end", italic=True))
    o.append(W((xs, oy + 112), (xs, yt), (130, yt))); o.append(zbox_h(130, 190, yt, "2 Ω"))
    o.append(W((190, yt), (x1, yt)))
    o.append(W((xs, oy + 148), (xs, yb), (x1, yb)))
    o.append(W((x2, yt), (xr, yt))); o.append(W((x2, yb), (xr, yb)))
    o.append(W((xr, yt), (xr, oy + 100))); o.append(zbox_v(xr, oy + 100, oy + 160, "8 Ω")); o.append(W((xr, oy + 160), (xr, yb)))
    if not with_sources:
        o.append(W((x1, yt), (x1, oy + 90))); o.append(coilv(x1, oy + 90, oy + 170, 4, True)); o.append(W((x1, oy + 170), (x1, yb)))
        o.append(W((x2, yt), (x2, oy + 90))); o.append(coilv(x2, oy + 90, oy + 170, 4, False)); o.append(W((x2, oy + 170), (x2, yb)))
        o.append(fk.dot(x1 - 13, oy + 93, 4, PURPLE)); o.append(fk.dot(x2 + 13, oy + 93, 4, PURPLE))
        o.append(T(275, oy + 130, "M", CC, 14, italic=True))
        o.append(T(x1 - 14, oy + 150, "j5 Ω", CC, 12, "end", italic=True))
        o.append(T(x2 + 14, oy + 150, "j8 Ω", CC, 12, "start", italic=True))
        o.append(T(10, oy + 16, "(a) the circuit: ωL1 = 5 Ω, ωL2 = 8 Ω, ωM = 4 Ω, both dots at the top", CC, 12.5, "start", weight="600"))
    else:
        o.append(W((x1, yt), (x1, oy + 70))); o.append(coilv(x1, oy + 70, oy + 130, 3, True)); o.append(W((x1, oy + 130), (x1, oy + 150)))
        o.append(diamond(x1, oy + 165, 15, False, "j4·I2", BLUE, "end", -20)); o.append(W((x1, oy + 180), (x1, yb)))
        o.append(W((x2, yt), (x2, oy + 70))); o.append(coilv(x2, oy + 70, oy + 130, 3, False)); o.append(W((x2, oy + 130), (x2, oy + 150)))
        o.append(diamond(x2, oy + 165, 15, True, "j4·I1", RED, "start", 20)); o.append(W((x2, oy + 180), (x2, yb)))
        o.append(T(x1 - 14, oy + 100, "j5 Ω", CC, 12, "end", italic=True))
        o.append(T(x2 + 14, oy + 100, "j8 Ω", CC, 12, "start", italic=True))
        o.append(T(10, oy + 16, "(b) the same circuit, each mutual voltage drawn as a controlled source", CC, 12.5, "start", weight="600"))
    o.append(loop_arrow(160, oy + 130, 26, "I1", RED))
    o.append(loop_arrow(377, oy + 130, 24, "I2", BLUE))


def fig_mesh():
    o = []
    mesh_panel(o, 0, False)
    mesh_panel(o, 240, True)
    o.append(T(10, 478, "I1 enters the dot of coil 1, so coil 2 gets j4·I1 with + at its dot (top).", RED, 12, "start"))
    o.append(T(10, 498, "I2 leaves the dot of coil 2 (it enters at the bottom), so coil 1 gets j4·I2 with + at its bottom end.", BLUE, 12, "start"))
    write("ec9-mesh", svg(640, 512, "\n".join(o)))


def xfmr_symbol(o, x0, y1, y2, dot2_top=True, ratio="1 : n", cx=None):
    """Ideal transformer: coil 1 at x0 (bulges right), core lines, coil 2 at x0+70 (bulges left)."""
    n = 4 if y2 - y1 >= 70 else 3
    o.append(coilv(x0, y1, y2, n, True)); o.append(coilv(x0 + 70, y1, y2, n, False))
    o.append(fk.cline(x0 + 30, y1 - 4, x0 + 30, y2 + 4, CC, 1.6)); o.append(fk.cline(x0 + 40, y1 - 4, x0 + 40, y2 + 4, CC, 1.6))
    o.append(fk.dot(x0 - 13, y1 + 3, 4, PURPLE))
    o.append(fk.dot(x0 + 83, (y1 + 3) if dot2_top else (y2 - 3), 4, PURPLE))
    if ratio:
        o.append(T(x0 + 35, y1 - 30, ratio, CC, 13, italic=True))


def fig_ideal_core():
    o = []
    o.append(core_ring(180, 50, 460, 270, 220, 90, 420, 230))
    o.append(flux_loop(200, 70, 440, 250))
    o.append(T(320, 150, "φ: the same flux", GREEN, 13))
    o.append(T(320, 168, "in every turn", GREEN, 13))
    w1, s1, e1 = winding(174, 226, 110, 4, "A", "left")
    o.append(w1)
    w2, s2, e2 = winding(414, 466, 98, 6, "B", "right", p=19, s=7)
    o.append(w2)
    # primary source
    o.append(W(s1, (95, s1[1]), (95, 140))); o.append(fk.source(95, 158)); o.append(W((95, 176), (95, e1[1]), e1))
    o.append(T(68, 158, "v1", CC, 13, "end", italic=True)); o.append(T(80, 128, "+", CC, 14))
    o.append(fk.vec(100, s1[1] - 10, 132, s1[1] - 10, RED, 1.8, head=8)); o.append(T(116, s1[1] - 24, "i1", RED, 13, italic=True))
    # secondary load
    o.append(W(s2, (565, s2[1]), (565, 125))); o.append(fk.resistor_v(565, 125, 185)); o.append(W((565, 185), (565, e2[1]), e2))
    o.append(T(582, 155, "load", CC, 12, "start"))
    o.append(T(540, 118, "+", PURPLE, 14)); o.append(T(540, 195, "−", PURPLE, 14)); o.append(T(540, 156, "v2", PURPLE, 13, italic=True))
    o.append(fk.vec(500, s2[1] - 10, 535, s2[1] - 10, BLUE, 1.8, head=8)); o.append(T(518, s2[1] - 24, "i2", BLUE, 13, italic=True))
    o.append(fk.dot(160, s1[1] - 12, 4, PURPLE)); o.append(fk.dot(480, s2[1] - 12, 4, PURPLE))
    o.append(T(200, 288, "primary: N1 turns", CC, 12)); o.append(T(440, 288, "secondary: N2 turns", CC, 12))
    o.append(T(320, 318, "v1 = N1·dφ/dt,   v2 = N2·dφ/dt,   so v2/v1 = N2/N1 = n", PURPLE, 13))
    write("ec9-ideal-core", svg(640, 335, "\n".join(o)))


def fig_xfmr_dots():
    o = []
    for x0, top, title, eq in ((0, True, "(a) both dots at the top", ["V2 = n·V1", "I2 = I1 / n"]),
                               (330, False, "(b) secondary dot moved to the bottom", ["V2 = −n·V1", "I2 = −I1 / n"])):
        o.append(T(x0 + 155, 18, title, GREEN if top else RED, 13, weight="600"))
        xfmr_symbol(o, x0 + 120, 80, 160, top)
        o.append(W((x0 + 120, 80), (x0 + 120, 62), (x0 + 50, 62))); o.append(term(x0 + 47, 62))
        o.append(W((x0 + 120, 160), (x0 + 120, 178), (x0 + 50, 178))); o.append(term(x0 + 47, 178))
        o.append(W((x0 + 190, 80), (x0 + 190, 62), (x0 + 260, 62))); o.append(term(x0 + 263, 62))
        o.append(W((x0 + 190, 160), (x0 + 190, 178), (x0 + 260, 178))); o.append(term(x0 + 263, 178))
        o.append(fk.vec(x0 + 60, 72, x0 + 95, 72, RED, 1.8, head=8)); o.append(T(x0 + 77, 86, "I1", RED, 13, italic=True))
        o.append(fk.vec(x0 + 215, 72, x0 + 250, 72, BLUE, 1.8, head=8)); o.append(T(x0 + 232, 86, "I2", BLUE, 13, italic=True))
        vlabels(o, x0 + 30, 62, 178, "V1", CC, "end")
        vlabels(o, x0 + 282, 62, 178, "V2", CC, "start")
        o.append(fk.lines(x0 + 155, 212, eq, 14, gap=22, color=GREEN if top else RED))
    o.append(T(330, 262, "In both: V1, V2 are + at the top; I1 flows in at the top, I2 flows out at the top.", CC, 11.5))
    write("ec9-xfmr-dots", svg(660, 275, "\n".join(o)))


def src_row(o, y0, src_label, zs_label):
    o.append(fk.source(60, y0 + 85)); o.append(T(42, y0 + 62, "+", CC, 14))
    o.append(T(34, y0 + 87, src_label, RED, 13, "end", italic=True))
    o.append(W((60, y0 + 67), (60, y0 + 40), (95, y0 + 40))); o.append(zbox_h(95, 155, y0 + 40, zs_label, ORANGE))
    o.append(W((60, y0 + 103), (60, y0 + 130)))


def fig_reflect():
    o = []
    # row 1: the real circuit
    y0 = 10
    src_row(o, y0, "Vs", "Zs")
    o.append(W((155, y0 + 40), (210, y0 + 40), (210, y0 + 55)))
    xfmr_symbol(o, 210, y0 + 55, y0 + 115, True, ratio=None)
    o.append(T(245, y0 + 30, "1 : n", CC, 13, italic=True))
    o.append(W((210, y0 + 115), (210, y0 + 130), (60, y0 + 130)))
    o.append(W((280, y0 + 55), (280, y0 + 40), (370, y0 + 40), (370, y0 + 60)))
    o.append(zbox_v(370, y0 + 60, y0 + 110, "ZL", BLUE)); o.append(W((370, y0 + 110), (370, y0 + 130), (280, y0 + 130), (280, y0 + 115)))
    o.append(T(430, y0 + 70, "(a) the real circuit", CC, 13, "start", weight="600"))
    o.append(fk.cline(10, 155, 650, 155, GRAY, 1, dash="4 4"))
    # row 2: seen from the primary
    y0 = 160
    src_row(o, y0, "Vs", "Zs")
    o.append(W((155, y0 + 40), (230, y0 + 40), (230, y0 + 60))); o.append(zbox_v(230, y0 + 60, y0 + 110, "ZL / n²", BLUE))
    o.append(W((230, y0 + 110), (230, y0 + 130), (60, y0 + 130)))
    o.append(T(430, y0 + 62, "(b) seen from the primary:", CC, 13, "start", weight="600"))
    o.append(T(430, y0 + 82, "the load is divided by n²", BLUE, 12, "start"))
    o.append(T(430, y0 + 100, "(the source stays as it is)", CC, 12, "start"))
    o.append(fk.cline(10, 305, 650, 305, GRAY, 1, dash="4 4"))
    # row 3: seen from the secondary
    y0 = 310
    src_row(o, y0, "n·Vs", "n²·Zs")
    o.append(W((155, y0 + 40), (230, y0 + 40), (230, y0 + 60))); o.append(zbox_v(230, y0 + 60, y0 + 110, "ZL", BLUE))
    o.append(W((230, y0 + 110), (230, y0 + 130), (60, y0 + 130)))
    o.append(T(430, y0 + 62, "(c) seen from the secondary:", CC, 13, "start", weight="600"))
    o.append(T(430, y0 + 82, "source voltage × n,", RED, 12, "start"))
    o.append(T(430, y0 + 100, "source impedance × n²", ORANGE, 12, "start"))
    write("ec9-reflect", svg(660, 455, "\n".join(o)))


def fig_max_power():
    o = []
    Rs, RL = 800.0, 8.0
    X, Y, parts = fk.axes(80, 40, 470, 200, 0, 0.4, 0, 1.12, "turns ratio n = N2/N1", "P / Pmax")
    o.extend(parts)

    def f(n):
        x = RL / (n * n)
        return 4 * Rs * x / (Rs + x) ** 2
    o.append(fk.poly(fk.curve(f, 0.012, 0.4, X, Y, 300), BLUE, 2.4))
    o.append(fk.cline(X(0.1), Y(0), X(0.1), Y(1), GREEN, 1.4, dash="5 4"))
    o.append(fk.cline(X(0), Y(1), X(0.1), Y(1), GREEN, 1.2, dash="5 4"))
    o.append(fk.dot(X(0.1), Y(1), 4.5, GREEN))
    for t in (0.1, 0.2, 0.3, 0.4):
        o.append(fk.cline(X(t), Y(0), X(t), Y(0) + 5)); o.append(T(X(t), Y(0) + 17, f"{t:.1f}", CC, 12))
    o.append(T(X(0) - 8, Y(1), "1", CC, 12, "end")); o.append(T(X(0) - 8, Y(0.5), "0.5", CC, 12, "end"))
    o.append(fk.cline(X(0) - 4, Y(0.5), X(0), Y(0.5)))
    o.append(T(X(0.1) + 10, Y(1) - 14, "best: RL/n² = Rs, so n = √(RL/Rs) = 0.1", GREEN, 12.5, "start"))
    o.append(T(X(0.22), Y(0.95), "n too big: the load looks too small", CC, 12, "start"))
    o.append(T(X(0.22), Y(0.85), "to the source (RL/n² below Rs)", CC, 12, "start"))
    o.append(T(X(0.027), Y(0.15), "n too small:", CC, 11.5, "start"))
    o.append(T(X(0.027), Y(0.07), "load looks huge", CC, 11.5, "start"))
    o.append(T(315, 292, "Source: Rs = 800 Ω. Load: RL = 8 Ω. With no transformer (n = 1) the load gets only 0.04 of Pmax.", CC, 11.5))
    write("ec9-max-power", svg(630, 305, "\n".join(o)))


def fig_chain():
    o = []
    yt, yb = 60, 160
    o.append(term(30, yt)); o.append(term(30, yb))
    o.append(fk.vec(35, 35, 75, 35, CC, 1.4, head=7)); o.append(T(55, 22, "Zin", CC, 13, italic=True))
    o.append(W((33, yt), (85, yt))); o.append(fk.cap_h(90, yt)); o.append(W((95, yt), (150, yt), (150, 75)))
    o.append(T(90, 88, "C = 50 µF", ORANGE, 12, italic=True))
    o.append(W((33, yb), (150, yb), (150, 145)))
    xfmr_symbol(o, 150, 75, 145, True, ratio=None); o.append(T(185, 40, "1 : b", CC, 13, italic=True))
    o.append(W((220, 75), (220, yt), (260, yt))); o.append(coilh(260, 320, yt, 4, True)); o.append(W((320, yt), (380, yt), (380, 75)))
    o.append(T(290, 38, "L = 5 mH", ORANGE, 12, italic=True))
    o.append(W((220, 145), (220, yb), (380, yb), (380, 145)))
    xfmr_symbol(o, 380, 75, 145, True, ratio=None); o.append(T(415, 40, "1 : a", CC, 13, italic=True))
    o.append(W((450, 75), (450, yt), (530, yt), (530, 85))); o.append(fk.resistor_v(530, 85, 135)); o.append(W((530, 135), (530, yb), (450, yb), (450, 145)))
    o.append(T(545, 110, "R = 8 Ω", BLUE, 12, "start", italic=True))
    o.append(T(310, 192, "ω = 1000 rad/s. Pick a and b so that Zin is a pure resistance of 2 Ω.", CC, 12))
    write("ec9-chain", svg(640, 205, "\n".join(o)))


def fig_linear():
    o = []
    y0 = 0
    o.append(T(10, 16, "(a) a linear transformer: k below 1, with winding resistance", CC, 12.5, "start", weight="600"))
    o.append(fk.source(60, 110)); o.append(T(42, 86, "+", CC, 14)); o.append(T(34, 112, "Vs", RED, 13, "end", italic=True))
    o.append(W((60, 92), (60, 55), (90, 55))); o.append(zbox_h(90, 140, 55, "R1"))
    o.append(W((140, 55), (210, 55), (210, 70))); o.append(coilv(210, 70, 150, 4, True)); o.append(W((210, 150), (210, 170), (60, 170), (60, 128)))
    o.append(coilv(280, 70, 150, 4, False)); o.append(T(245, 110, "M", CC, 14, italic=True))
    o.append(fk.dot(197, 73, 4, PURPLE)); o.append(fk.dot(293, 73, 4, PURPLE))
    o.append(T(193, 125, "L1", CC, 12, "end", italic=True)); o.append(T(297, 125, "L2", CC, 12, "start", italic=True))
    o.append(W((280, 70), (280, 55), (320, 55))); o.append(zbox_h(320, 370, 55, "R2"))
    o.append(W((370, 55), (420, 55), (420, 85))); o.append(zbox_v(420, 85, 135, "ZL", BLUE)); o.append(W((420, 135), (420, 170), (280, 170), (280, 150)))
    o.append(fk.vec(150, 45, 185, 45, RED, 1.8, head=8)); o.append(T(167, 33, "I1", RED, 13, italic=True))
    o.append(fk.vec(380, 45, 410, 45, BLUE, 1.8, head=8)); o.append(T(395, 33, "I2", BLUE, 13, italic=True))
    o.append(T(470, 80, "primary loop:", CC, 12, "start")); o.append(T(470, 98, "Z11 = R1 + jωL1", RED, 13, "start", italic=True))
    o.append(T(470, 125, "secondary loop:", CC, 12, "start")); o.append(T(470, 143, "Z22 = R2 + jωL2 + ZL", BLUE, 13, "start", italic=True))
    o.append(fk.cline(10, 195, 650, 195, GRAY, 1, dash="4 4"))
    y0 = 200
    o.append(T(10, y0 + 16, "(b) what the source sees: the whole secondary becomes one extra impedance", CC, 12.5, "start", weight="600"))
    o.append(fk.source(60, y0 + 110)); o.append(T(42, y0 + 86, "+", CC, 14)); o.append(T(34, y0 + 112, "Vs", RED, 13, "end", italic=True))
    o.append(W((60, y0 + 92), (60, y0 + 55), (90, y0 + 55))); o.append(zbox_h(90, 170, y0 + 55, "Z11", RED))
    o.append(W((170, y0 + 55), (240, y0 + 55), (240, y0 + 80))); o.append(zbox_v(240, y0 + 80, y0 + 140, "ZR = ω²M² / Z22", PURPLE))
    o.append(W((240, y0 + 140), (240, y0 + 170), (60, y0 + 170), (60, y0 + 128)))
    o.append(T(470, y0 + 100, "Zin = Z11 + ω²M² / Z22", PURPLE, 14, "start", italic=True))
    o.append(T(470, y0 + 125, "(the reflected impedance)", CC, 12, "start"))
    write("ec9-linear", svg(660, 385, "\n".join(o)))


FIGS = {"ec9-dots": fig_dots, "ec9-flux-sharing": fig_flux_sharing, "ec9-dot-winding": fig_dot_winding,
        "ec9-sign-rule": fig_sign_rule, "ec9-parallel": fig_parallel, "ec9-t-equiv": fig_t_equiv, "ec9-mesh": fig_mesh,
        "ec9-ideal-core": fig_ideal_core, "ec9-xfmr-dots": fig_xfmr_dots, "ec9-reflect": fig_reflect,
        "ec9-max-power": fig_max_power, "ec9-chain": fig_chain, "ec9-linear": fig_linear}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
