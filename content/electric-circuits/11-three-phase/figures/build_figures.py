"""Concept figures for Electric Circuits Ch 11 (three phase).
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


def fig_star():
    o = []
    cx, cy, r = 200, 150, 100
    cols = {"VR": RED, "VY": ORANGE, "VB": BLUE}
    pts = {}
    for name, ang in [("VR", 90), ("VY", -30), ("VB", 210)]:
        x, y = pol(cx, cy, r, ang)
        pts[name] = (x, y)
        o.append(vec(cx, cy, x, y, cols[name], 2.4, head=9))
        lx, ly = pol(cx, cy, r + 18, ang)
        o.append(ctext(lx, ly, name, cols[name], 13))
    (xr, yr), (xy, yy) = pts["VR"], pts["VY"]
    o.append(vec(xy, yy, xr, yr, GREEN, 2.4, head=9))
    o.append(ctext((xr + xy) / 2 + 26, (yr + yy) / 2 - 4 + 0 * 1, "VRY", GREEN, 13, anchor="start"))
    o.append(ctext(cx - 10, cy + 16, "N", "currentColor", 12))
    o.append(ctext(470, 60, "star (Y) connection", "currentColor", 13, italic=False, weight="bold"))
    o.append(ctext(470, 86, "line voltage = √3 × phase voltage", GREEN, 13, italic=False))
    o.append(ctext(470, 108, "line voltage leads its phase voltage by 30°", "currentColor", 12, italic=False))
    o.append(ctext(470, 130, "line current = phase current", "currentColor", 12, italic=False))
    o.append(ctext(470, 166, "delta (Δ) connection", "currentColor", 13, italic=False, weight="bold"))
    o.append(ctext(470, 192, "line current = √3 × phase current", GREEN, 13, italic=False))
    o.append(ctext(470, 214, "line voltage = phase voltage", "currentColor", 12, italic=False))
    o.append(ctext(470, 246, "either way: P = √3 VL IL cos φ", BLUE, 13, italic=False))
    write("ec11-star", svg(680, 290, "\n".join(o)))


FIGS = {"ec11-star": fig_star}


# ---------------------------------------------------------------------------
# Concept figures added in the Dec 2026 rewrite (keys ec11-*). They use figkit helpers.
# ---------------------------------------------------------------------------
import re  # noqa: E402

import figkit as fk  # noqa: E402

GRAY = fk.GRAY
TEAL = fk.TEAL
CC = "currentColor"
PH = {"A": RED, "B": ORANGE, "C": BLUE}


def lab(x, y, s, color=CC, size=13, anchor="middle", italic=False, weight=None):
    """Text with simple subscripts: 'V_{AN}' draws AN as a subscript."""
    st = ' font-style="italic"' if italic else ""
    wt = f' font-weight="{weight}"' if weight else ""
    parts = re.split(r"(_\{[^}]*\})", s)
    if anchor != "start" and "_{" in s:
        # some renderers anchor each tspan on its own; place the text from its left end instead
        w = sum(len(p[2:-1]) * 0.72 if p.startswith("_{") else len(p) for p in parts) * size * 0.56
        x = x - (w / 2 if anchor == "middle" else w)
        anchor = "start"
    body, down = "", False
    for p in parts:
        if not p:
            continue
        if p.startswith("_{"):
            body += f'<tspan font-size="{size * 0.72:.0f}" dy="4">{fk.esc(p[2:-1])}</tspan>'
            down = True
        else:
            body += f'<tspan dy="-4">{fk.esc(p)}</tspan>' if down else fk.esc(p)
            down = False
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" dominant-baseline="middle" '
            f'fill="{color}"{st}{wt}>{body}</text>')


def arc(cx, cy, r, a1, a2, color=CC, width=1.4):
    """Arc from angle a1 to a2 (degrees, anticlockwise positive, y up)."""
    x1, y1 = pol(cx, cy, r, a1)
    x2, y2 = pol(cx, cy, r, a2)
    large = 1 if abs(a2 - a1) > 180 else 0
    sweep = 0 if a2 > a1 else 1
    return (f'<path d="M {x1:.1f} {y1:.1f} A {r:.1f} {r:.1f} 0 {large} {sweep} {x2:.1f} {y2:.1f}" '
            f'stroke="{color}" stroke-width="{width}" fill="none"/>')


def zig(x1, y1, x2, y2, n=5, amp=6, color=CC):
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
    return fk.poly(pts, color, 1.6)


def zbranch(x1, y1, x2, y2, color=CC, f1=0.3, f2=0.7):
    """A wire from (x1, y1) to (x2, y2) with an impedance (zig-zag) in its middle part."""
    ax, ay = x1 + (x2 - x1) * f1, y1 + (y2 - y1) * f1
    bx, by = x1 + (x2 - x1) * f2, y1 + (y2 - y1) * f2
    return fk.cline(x1, y1, ax, ay) + zig(ax, ay, bx, by, color=color) + fk.cline(bx, by, x2, y2)


def lamp(x, y, r=11):
    k = r * 0.7
    return fk.circle(x, y, r) + fk.cline(x - k, y - k, x + k, y + k) + fk.cline(x - k, y + k, x + k, y - k)


def mid_arrow(x1, y1, x2, y2, color, frac=0.5, size=9):
    """A small arrow head in the middle of a segment, pointing from 1 to 2."""
    xm, ym = x1 + (x2 - x1) * frac, y1 + (y2 - y1) * frac
    ux, uy = (x2 - x1), (y2 - y1)
    ln = math.hypot(ux, uy)
    ux, uy = ux / ln, uy / ln
    return fk.vec(xm - ux * size, ym - uy * size, xm + ux * 2, ym + uy * 2, color, 2.0, head=size)


# ---------------- lesson 1 ----------------

def fig_three_waves():
    o = []
    X, Y, parts = fk.axes(50, 30, 520, 190, 0, 380, -1.25, 1.25, "ωt (degrees)", "v")
    o += parts
    for name, sh, peak in [("A", 0, 90), ("B", 120, 210), ("C", 240, 330)]:
        o.append(fk.poly(fk.curve(lambda t, s=sh: math.sin(math.radians(t - s)), 0, 380, X, Y), PH[name], 2.2))
        o.append(lab(X(peak), Y(1.0) - 14, f"v_{{{name}}}", PH[name], 14, italic=True))
    for t in (120, 240, 360):
        o.append(fk.cline(X(t), Y(0) - 3, X(t), Y(0) + 3))
        o.append(fk.note(X(t), Y(0) + 14, f"{t}°", 11))
    # one instant: 90 degrees
    o.append(fk.cline(X(90), Y(1.2), X(90), Y(-1.2), GRAY, 1.2, "4 3"))
    for v, c, dy in [(1.0, RED, 0), (-0.5, ORANGE, 0), (-0.5, BLUE, 0)]:
        o.append(fk.dot(X(90), Y(v), 4, c))
    o.append(fk.note(X(90) + 8, Y(1.0) + 14, "+1", 12, "start", RED))
    o.append(fk.note(X(90) + 8, Y(-0.5) + 14, "−0.5 and −0.5", 12, "start"))
    o.append(fk.note(X(90) + 8, Y(-1.1), "sum = 1 − 0.5 − 0.5 = 0", 12, "start", GREEN, weight="bold"))
    o.append(fk.note(310, 262, "three equal waves, each 120° behind the one before; at every instant they add to zero", 12))
    write("ec11-three-waves", svg(640, 280, "\n".join(o)))


def fig_power_smooth():
    o = []
    X, Y, parts = fk.axes(50, 30, 500, 200, 0, 360, 0, 3.4, "ωt (degrees)", "power (in units of V I)")
    o += parts
    for name, sh in [("A", 0), ("B", 120), ("C", 240)]:
        f = (lambda t, s=sh: 1 - math.cos(math.radians(2 * (t - s))))
        o.append(fk.poly(fk.curve(f, 0, 360, X, Y), PH[name], 1.6))
    o.append(fk.poly([(X(0), Y(3)), (X(360), Y(3))], GREEN, 3.2))
    o.append(lab(X(360) + 6, Y(3) - 12, "total p = 3 V I cos φ (flat)", GREEN, 13, "end", weight="bold"))
    o.append(lab(X(90), Y(2) - 12, "p_{A}", RED, 13, italic=True))
    o.append(lab(X(30), Y(2) - 12, "p_{B}", ORANGE, 13, italic=True))
    o.append(lab(X(150), Y(2) - 12, "p_{C}", BLUE, 13, italic=True))
    for t in (90, 180, 270, 360):
        o.append(fk.cline(X(t), Y(0) - 3, X(t), Y(0) + 3))
        o.append(fk.note(X(t), Y(0) + 14, f"{t}°", 11))
    o.append(fk.cline(X(0) - 3, Y(1), X(0) + 3, Y(1)))
    o.append(fk.note(X(0) - 6, Y(1), "1", 11, "end"))
    o.append(fk.note(X(0) - 6, Y(2), "2", 11, "end"))
    o.append(fk.note(X(0) - 6, Y(3), "3", 11, "end"))
    o.append(fk.note(300, 290, "resistive load (cos φ = 1): each phase pulses between 0 and 2 V I at twice the supply frequency;",
                     12))
    o.append(fk.note(300, 306, "the three pulses are shifted so their dips and peaks cancel: the total never moves", 12))
    write("ec11-power-smooth", svg(620, 320, "\n".join(o)))


def _seq_panel(cx, cy, order, title):
    o = []
    r = 85
    for name, ang in zip(order, (0, -120, 120)):
        x, y = pol(cx, cy, r, ang)
        o.append(vec(cx, cy, x, y, PH[name], 2.4))
        lx, ly = pol(cx, cy, r + 18, ang)
        o.append(lab(lx, ly, f"V_{{{name}}}", PH[name], 14, italic=True))
    o.append(arc(cx, cy, 40, 20, 100, GRAY, 1.6))
    ex, ey = pol(cx, cy, 40, 100)
    o.append(vec(ex + 6, ey + 1, ex - 1, ey - 0.5, GRAY, 1.6, head=8))
    o.append(fk.note(cx + 8, cy - 58, "spin", 11, "start", GRAY))
    o.append(fk.dot(cx + r + 50, cy, 5, GREEN))
    o.append(fk.note(cx + r + 50, cy + 18, "fixed watcher", 11, color=GREEN))
    o.append(fk.note(cx + 20, 22, title, 14, weight="bold"))
    seen = ", then ".join(order)
    o.append(fk.note(cx + 20, cy + 112, f"watcher sees {seen}", 12, color=GREEN))
    return o


def fig_sequence():
    o = []
    o += _seq_panel(130, 140, ("A", "B", "C"), "ABC (positive sequence)")
    o += _seq_panel(470, 140, ("A", "C", "B"), "ACB (negative sequence)")
    o.append(fk.note(320, 290, "same three arrows, same spin; only the labels of the two lagging arrows are swapped", 12))
    write("ec11-sequence", svg(660, 305, "\n".join(o)))


def fig_star_circuit():
    o = []
    nx, ny = 130, 150
    term = {"A": pol(nx, ny, 90, 90), "B": pol(nx, ny, 90, -30), "C": pol(nx, ny, 90, 210)}
    for k, (x, y) in term.items():
        o.append(zig(nx, ny, x, y, n=4, color=PH[k]))
        o.append(fk.dot(x, y, 3.5))
    o.append(fk.dot(nx, ny, 4))
    o.append(lab(nx - 14, ny + 2, "N", CC, 13, "end", weight="bold"))
    o.append(fk.note(20, 290, "star-connected source (three windings meet at N)", 12, "start"))
    xa, ya = term["A"]
    xb, yb = term["B"]
    xc, yc = term["C"]
    xe = 600
    o.append(fk.cline(xa, ya, xe, ya))
    o.append(fk.cline(xb, yb, xe, yb))
    o.append(fk.cline(xc, yc, xc, 250) + fk.cline(xc, 250, xe, 250))
    o.append(fk.cline(nx, ny, xe, ny, GRAY, 1.4, "6 4"))
    o.append(fk.note(230, ny + 12, "neutral wire (may be absent)", 11, "start", GRAY))
    for k, yy in (("A", ya), ("B", yb), ("C", 250)):
        o.append(lab(xe + 8, yy, f"line {k}", PH[k], 13, "start"))
    o.append(mid_arrow(200, ya, 240, ya, RED))
    o.append(lab(210, ya - 18, "I_{A}", RED, 13, "start", italic=True))
    o.append(fk.note(240, ya - 18, ": the same current in winding A and in line A", 11, "start"))
    # phase voltage arrow (N to A)
    o.append(vec(420, ny, 420, ya + 4, BLUE, 2.2))
    o.append(lab(428, 92, "V_{AN}", BLUE, 13, "start", italic=True))
    o.append(fk.note(428, 108, "phase voltage", 11, "start", BLUE))
    # line voltage arrow (B to A)
    o.append(vec(540, yb, 540, ya + 4, GREEN, 2.2))
    o.append(lab(548, 92, "V_{AB}", GREEN, 13, "start", italic=True))
    o.append(fk.note(548, 108, "line voltage", 11, "start", GREEN))
    write("ec11-star-circuit", svg(680, 305, "\n".join(o)))


def fig_star_phasor():
    o = []
    cx, cy, r = 170, 190, 130
    a = pol(cx, cy, r, 0)
    b = pol(cx, cy, r, -120)
    c = pol(cx, cy, r, 120)
    nb = pol(cx, cy, r, 60)
    o.append(vec(cx, cy, *c, BLUE, 1.6))
    o.append(lab(c[0] - 10, c[1] - 10, "V_{CN}", BLUE, 13, italic=True))
    o.append(vec(cx, cy, *a, RED, 2.4))
    o.append(lab(a[0] - 6, a[1] + 16, "V_{AN}", RED, 13, italic=True))
    o.append(vec(cx, cy, *b, ORANGE, 2.4))
    o.append(lab(b[0] - 12, b[1] + 8, "V_{BN}", ORANGE, 13, "end", italic=True))
    o.append(vec(cx, cy, *nb, ORANGE, 1.8, dash=True))
    o.append(lab(nb[0] - 8, nb[1] - 12, "−V_{BN}", ORANGE, 13, italic=True))
    tip = (a[0] + nb[0] - cx, a[1] + nb[1] - cy)
    o.append(vec(a[0], a[1], tip[0], tip[1], ORANGE, 1.6, dash=True))
    o.append(vec(cx, cy, tip[0], tip[1], GREEN, 3.0))
    o.append(lab(tip[0] + 8, tip[1] - 4, "V_{AB}", GREEN, 14, "start", italic=True, weight="bold"))
    o.append(arc(cx, cy, 55, 0, 30, PURPLE, 1.6))
    o.append(fk.note(cx + 62, cy - 14, "30°", 12, "start", PURPLE))
    o.append(arc(cx, cy, 34, 30, 60, GRAY, 1.4))
    o.append(fk.note(cx + 26, cy - 40, "30°", 11, "start", GRAY))
    o.append(fk.note(cx, cy + 14, "N", 12))
    tx = 410
    rows = [("V_{AB} = V_{AN} − V_{BN}", CC, "bold"), ("= V_{AN} + (−V_{BN})", CC, None),
            ("two arrows, each of length V_{ph},", CC, None), ("60° apart", CC, None),
            ("the diagonal cuts the 60° in half:", PURPLE, None), ("it is 30° from each", PURPLE, None),
            ("its length = 2 V_{ph} cos 30°", GREEN, None), ("= √3 V_{ph}", GREEN, "bold")]
    for k, (s, col, w) in enumerate(rows):
        o.append(lab(tx, 50 + k * 26, s, col, 13, "start", weight=w))
    o.append(fk.note(330, 335, "sequence ABC: every line voltage is √3 times a phase voltage and 30° ahead of it", 12))
    write("ec11-star-phasor", svg(660, 350, "\n".join(o)))


def fig_delta_circuit():
    o = []
    A, B, C = (330, 60), (440, 250), (220, 250)
    o.append(zbranch(*A, *B))
    o.append(zbranch(*B, *C))
    o.append(zbranch(*C, *A))
    for p in (A, B, C):
        o.append(fk.dot(*p, 4))
    o.append(lab(A[0] + 10, A[1] - 12, "A", RED, 14, weight="bold"))
    o.append(lab(B[0] + 16, B[1] - 6, "B", ORANGE, 14, weight="bold"))
    o.append(lab(C[0] - 4, C[1] - 18, "C", BLUE, 14, weight="bold"))
    # phase currents, drawn just outside each side
    def side_arrow(p, q, text, off, tx, ty):
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        dx, dy = q[0] - p[0], q[1] - p[1]
        ln = math.hypot(dx, dy)
        ux, uy = dx / ln, dy / ln
        nx, ny = uy * off, -ux * off
        s = [vec(mx + nx - ux * 28, my + ny - uy * 28, mx + nx + ux * 28, my + ny + uy * 28, PURPLE, 2.0)]
        s.append(lab(tx, ty, text, PURPLE, 13, italic=True))
        return "".join(s)
    o.append(side_arrow(A, B, "I_{AB}", 22, 425, 135))
    o.append(side_arrow(B, C, "I_{BC}", 22, 330, 288))
    o.append(side_arrow(C, A, "I_{CA}", 22, 232, 135))
    # lines from the supply on the left
    o.append(fk.cline(40, A[1], A[0], A[1]))
    o.append(fk.cline(40, C[1], C[0], C[1]))
    o.append(fk.cline(40, 315, B[0], 315) + fk.cline(B[0], 315, B[0], B[1]))
    o.append(mid_arrow(90, A[1], 150, A[1], RED))
    o.append(lab(120, A[1] - 16, "I_{A}", RED, 13, italic=True))
    o.append(mid_arrow(90, C[1], 150, C[1], BLUE))
    o.append(lab(120, C[1] - 16, "I_{C}", BLUE, 13, italic=True))
    o.append(mid_arrow(90, 315, 150, 315, ORANGE))
    o.append(lab(120, 315 - 16, "I_{B}", ORANGE, 13, italic=True))
    o.append(fk.note(20, A[1], "A", 12, "end"))
    o.append(fk.note(20, C[1], "C", 12, "end"))
    o.append(fk.note(20, 315, "B", 12, "end"))
    tx = 480
    rows = [("each load sits right across", CC, "bold"), ("two lines:", CC, "bold"),
            ("phase voltage = line voltage", GREEN, None), ("", CC, None),
            ("KCL at corner A:", CC, "bold"), ("I_{A} + I_{CA} = I_{AB}", PURPLE, None),
            ("so I_{A} = I_{AB} − I_{CA}", RED, "bold")]
    for k, (s, col, w) in enumerate(rows):
        o.append(lab(tx, 60 + k * 24, s, col, 13, "start", weight=w))
    write("ec11-delta-circuit", svg(700, 340, "\n".join(o)))


def fig_delta_phasor():
    o = []
    cx, cy, r = 170, 170, 110
    ab = pol(cx, cy, r, 0)
    bc = pol(cx, cy, r, -120)
    ca = pol(cx, cy, r, 120)
    nca = pol(cx, cy, r, -60)
    o.append(vec(cx, cy, *bc, PURPLE, 1.6))
    o.append(lab(bc[0] - 10, bc[1] + 10, "I_{BC}", PURPLE, 13, "end", italic=True))
    o.append(vec(cx, cy, *ca, PURPLE, 2.2))
    o.append(lab(ca[0] - 8, ca[1] - 12, "I_{CA}", PURPLE, 13, italic=True))
    o.append(vec(cx, cy, *ab, PURPLE, 2.4))
    o.append(lab(ab[0] + 4, ab[1] - 14, "I_{AB}", PURPLE, 13, italic=True))
    o.append(vec(cx, cy, *nca, PURPLE, 1.6, dash=True))
    o.append(lab(nca[0] - 30, nca[1] + 4, "−I_{CA}", PURPLE, 13, "end", italic=True))
    tip = (ab[0] + nca[0] - cx, ab[1] + nca[1] - cy)
    o.append(vec(ab[0], ab[1], tip[0], tip[1], PURPLE, 1.6, dash=True))
    o.append(vec(cx, cy, tip[0], tip[1], RED, 3.0))
    o.append(lab(tip[0] + 8, tip[1] + 6, "I_{A}", RED, 14, "start", italic=True, weight="bold"))
    o.append(arc(cx, cy, 60, 0, -30, GREEN, 1.6))
    o.append(fk.note(cx + 68, cy + 18, "30°", 12, "start", GREEN))
    tx = 410
    rows = [("I_{A} = I_{AB} − I_{CA} = I_{AB} + (−I_{CA})", CC, "bold"),
            ("two arrows of length I_{ph}, 60° apart", CC, None),
            ("diagonal = 2 I_{ph} cos 30° = √3 I_{ph}", RED, "bold"),
            ("it points 30° behind I_{AB}", GREEN, None),
            ("", CC, None),
            ("line current = √3 × phase current,", CC, None),
            ("lagging its phase current by 30°", CC, None),
            ("(sequence ABC)", GRAY, None)]
    for k, (s, col, w) in enumerate(rows):
        o.append(lab(tx, 60 + k * 26, s, col, 13, "start", weight=w))
    write("ec11-delta-phasor", svg(720, 340, "\n".join(o)))


def fig_per_phase():
    o = []
    A, B, C = (90, 40), (150, 150), (30, 150)
    o.append(zbranch(*A, *B) + zbranch(*B, *C) + zbranch(*C, *A))
    o.append(lab(90, 185, "delta: Z_{Δ} per phase", CC, 13))
    o.append(fk.note(185, 100, "⇒", 26))
    s = (280, 105)
    for ang in (90, -30, 210):
        x, y = pol(*s, 65, ang)
        o.append(zbranch(s[0], s[1], x, y, f1=0.25, f2=0.75))
        o.append(fk.dot(x, y, 3))
    o.append(fk.dot(*s, 4))
    o.append(lab(280, 185, "equal star: Z_{Y} = Z_{Δ}/3", PURPLE, 13, weight="bold"))
    # single-phase equivalent
    x0, x1, yt, yb = 420, 640, 60, 170
    o.append(fk.source(x0, (yt + yb) / 2))
    o.append(fk.cline(x0, yt, x0, (yt + yb) / 2 - 18) + fk.cline(x0, (yt + yb) / 2 + 18, x0, yb))
    o.append(fk.cline(x0, yt, 500, yt) + zig(500, yt, 560, yt) + fk.cline(560, yt, x1, yt))
    o.append(fk.cline(x1, yt, x1, yb))
    o.append(fk.cline(x0, yb, x1, yb, GRAY, 1.6, "6 4"))
    o.append(lab(530, yt - 18, "Z_{Y}", PURPLE, 13, italic=True))
    o.append(lab(x0 - 26, (yt + yb) / 2 - 8, "V_{ph}", BLUE, 13, "end", italic=True))
    o.append(lab(x0 - 26, (yt + yb) / 2 + 10, "= V_{L}/√3", BLUE, 12, "end"))
    o.append(mid_arrow(590, yt, 620, yt, RED))
    o.append(lab(605, yt - 16, "I_{L}", RED, 13, italic=True))
    o.append(fk.note(530, yb + 16, "neutral: carries no current when balanced", 11, color=GRAY))
    o.append(fk.note(530, 210, "solve this one phase; total power = 3 × one phase", 12, weight="bold"))
    write("ec11-per-phase", svg(690, 230, "\n".join(o)))


def _wattmeter(x, y, name):
    return (fk.rbox(x - 30, y - 16, x + 30, y + 16, CC, None, r=4) +
            lab(x, y, name, CC, 13, weight="bold"))


def fig_twowatt_circuit():
    o = []
    ys = {"A": 60, "B": 140, "C": 220}
    for k, y in ys.items():
        o.append(lab(30, y, k, PH[k], 14, "end", weight="bold"))
    # line A with W1
    o.append(fk.cline(40, 60, 200, 60) + fk.cline(260, 60, 520, 60))
    o.append(_wattmeter(230, 60, "W_{1}"))
    o.append(fk.cline(40, 140, 320, 140) + fk.cline(380, 140, 520, 140))
    o.append(_wattmeter(350, 140, "W_{2}"))
    o.append(fk.cline(40, 220, 520, 220))
    # pressure coils to line C
    o.append(fk.cline(240, 76, 240, 220, PURPLE, 1.4, "5 3") + fk.dot(240, 220, 4, PURPLE))
    o.append(fk.cline(360, 156, 360, 220, PURPLE, 1.4, "5 3") + fk.dot(360, 220, 4, PURPLE))
    o.append(fk.note(248, 180, "pressure coil A to C", 11, "start", PURPLE))
    o.append(fk.note(368, 190, "pressure coil B to C", 11, "start", PURPLE))
    o.append(fk.note(230, 36, "current coil in line A", 11, color=RED))
    o.append(fk.note(350, 116, "current coil in line B", 11, color=ORANGE))
    o.append(fk.note(300, 240, "line C: no meter (the common line)", 11, color=BLUE))
    o.append(fk.tbox(520, 40, 640, 240, ["any 3-wire", "load", "(star or delta,", "balanced or not)"], CC, None, 12))
    o.append(fk.note(330, 270, "W1 + W2 = total power taken by the load (Blondel)", 13, weight="bold", color=GREEN))
    write("ec11-twowatt-circuit", svg(660, 290, "\n".join(o)))


def fig_twowatt_phasor():
    o = []
    phi = 50
    cx, cy = 210, 170
    rv, rl, ri = 100, 173, 135
    for name, ang in (("A", 0), ("B", -120), ("C", 120)):
        x, y = pol(cx, cy, rv, ang)
        o.append(vec(cx, cy, x, y, PH[name], 1.4))
        lx, ly = pol(cx, cy, rv + 18, ang)
        o.append(lab(lx, ly, f"V_{{{name}N}}", PH[name], 12, italic=True))
    vac = pol(cx, cy, rl, -30)
    vbc = pol(cx, cy, rl, -90)
    o.append(vec(cx, cy, *vac, GREEN, 2.6))
    o.append(lab(vac[0] + 8, vac[1] + 4, "V_{AC}", GREEN, 14, "start", italic=True, weight="bold"))
    o.append(vec(cx, cy, *vbc, TEAL, 2.6))
    o.append(lab(vbc[0] + 10, vbc[1] - 4, "V_{BC}", TEAL, 14, "start", italic=True, weight="bold"))
    ia = pol(cx, cy, ri, -phi)
    ib = pol(cx, cy, ri, -120 - phi)
    o.append(vec(cx, cy, *ia, RED, 2.6))
    o.append(lab(ia[0] - 10, ia[1] + 10, "I_{A}", RED, 13, "end", italic=True, weight="bold"))
    o.append(vec(cx, cy, *ib, ORANGE, 2.6))
    o.append(lab(ib[0] - 8, ib[1] - 10, "I_{B}", ORANGE, 13, "end", italic=True, weight="bold"))
    o.append(arc(cx, cy, 42, 0, -phi, GRAY, 1.4))
    o.append(fk.note(cx + 48, cy + 14, "φ", 13, "start", GRAY, italic=True))
    o.append(arc(cx, cy, 112, -30, -phi, GREEN, 2.0))
    o.append(fk.note(cx + 108, cy + 128, "φ − 30°", 12, "start", GREEN))
    o.append(arc(cx, cy, 58, -90, -120 - phi, TEAL, 2.0))
    o.append(fk.note(cx - 50, cy + 66, "30° + φ", 12, "end", TEAL))
    tx = 440
    rows = [("lagging load, angle φ, sequence ABC", CC, "bold"),
            ("W_{1} sees V_{AC} and I_{A}:", GREEN, "bold"),
            ("angle between them = φ − 30°", GREEN, None),
            ("W_{1} = V_{L} I_{L} cos(30° − φ)", GREEN, "bold"),
            ("", CC, None),
            ("W_{2} sees V_{BC} and I_{B}:", TEAL, "bold"),
            ("angle between them = 30° + φ", TEAL, None),
            ("W_{2} = V_{L} I_{L} cos(30° + φ)", TEAL, "bold"),
            ("", CC, None),
            ("(cos(φ − 30°) = cos(30° − φ))", GRAY, None)]
    for k, (s, col, w) in enumerate(rows):
        o.append(lab(tx, 50 + k * 24, s, col, 13, "start", weight=w))
    write("ec11-twowatt-phasor", svg(740, 370, "\n".join(o)))


def fig_twowatt_graph():
    o = []
    X, Y, parts = fk.axes(60, 30, 460, 230, 0, 90, -0.6, 1.85, "", "reading as a multiple of VL IL")
    o.append(fk.note(X(90) + 16, Y(0) - 14, "φ", 13, italic=True))
    o += parts
    o.append(fk.rbox(X(60), Y(1.85), X(90), Y(-0.6), RED, RED, op=0.07, width=0))
    o.append(fk.poly(fk.curve(lambda p: math.cos(math.radians(30 - p)), 0, 90, X, Y), GREEN, 2.6))
    o.append(fk.poly(fk.curve(lambda p: math.cos(math.radians(30 + p)), 0, 90, X, Y), TEAL, 2.6))
    o.append(fk.poly(fk.curve(lambda p: math.sqrt(3) * math.cos(math.radians(p)), 0, 90, X, Y), PURPLE, 1.6, "6 4"))
    o.append(lab(X(3), Y(1.36), "W_{1} + W_{2} = √3 cos φ", PURPLE, 12, "start"))
    o.append(lab(X(74), Y(0.72) - 20, "W_{1}", GREEN, 13, "start", weight="bold"))
    o.append(lab(X(36), Y(0.42) + 16, "W_{2}", TEAL, 13, "start", weight="bold"))
    for p, pf in ((0, "1"), (30, "0.866"), (60, "0.5"), (90, "0")):
        o.append(fk.cline(X(p), Y(0) - 3, X(p), Y(0) + 3))
        o.append(fk.note(X(p), Y(-0.6) + 14, f"{p}°", 11))
        o.append(fk.note(X(p), Y(-0.6) + 30, f"pf {pf}", 11, color=GRAY))
    for v in (0.5, 1.0, 1.5):
        o.append(fk.cline(X(0) - 3, Y(v), X(0) + 3, Y(v)))
        o.append(fk.note(X(0) - 6, Y(v), f"{v:g}", 11, "end"))
    o.append(fk.note(X(0) - 6, Y(-0.5), "−0.5", 11, "end"))
    o.append(fk.cline(X(30), Y(1.0), X(30), Y(0.5), GRAY, 1.2, "3 3"))
    o.append(fk.dot(X(30), Y(1.0), 4, GREEN) + fk.dot(X(30), Y(0.5), 4, TEAL))
    o.append(fk.note(X(30) + 6, Y(0.72), "2 : 1", 12, "start"))
    o.append(fk.dot(X(60), Y(0), 5, RED))
    o.append(fk.note(X(60) + 6, Y(0) - 14, "W2 = 0", 12, "start", RED, weight="bold"))
    o.append(fk.note(X(75), Y(1.6), "W2 negative", 12, color=RED, weight="bold"))
    o.append(fk.note(X(75), Y(1.6) + 16, "(pf below 0.5)", 11, color=RED))
    write("ec11-twowatt-graph", svg(620, 330, "\n".join(o)))


# ---------------- lesson 2 ----------------

def fig_star_star():
    o = []
    n1, n2 = (110, 150), (520, 150)
    t1 = {"A": pol(*n1, 80, 90), "B": pol(*n1, 80, -30), "C": pol(*n1, 80, 210)}
    for k, (x, y) in t1.items():
        o.append(zig(*n1, x, y, n=4, color=PH[k]) + fk.dot(x, y, 3.5))
    o.append(fk.dot(*n1, 4) + lab(n1[0] - 12, n1[1] + 2, "N", CC, 13, "end", weight="bold"))
    ys = {"A": 50, "B": 190, "C": 245}
    t2 = {"A": (520, 70), "B": (465, 190), "C": (575, 190)}
    for k in "ABC":
        x2, y2 = t2[k]
        o.append(zbranch(n2[0], n2[1], x2, y2, f1=0.2, f2=0.8))
    o.append(fk.dot(*n2, 4) + lab(n2[0] + 10, n2[1] - 14, "N'", CC, 13, "start", weight="bold"))
    o.append(lab(540, 105, "Z_{A}", RED, 12, "start", italic=True))
    o.append(lab(560, 160, "Z_{C}", BLUE, 12, "start", italic=True))
    o.append(lab(470, 160, "Z_{B}", ORANGE, 12, "end", italic=True))
    # wires
    xa, ya = t1["A"]
    o.append(fk.cline(xa, ya, 520, ya) + fk.cline(520, ya, 520, 70))
    xb, yb = t1["B"]
    o.append(fk.cline(xb, yb, xb, 210) + fk.cline(xb, 210, 465, 210) + fk.cline(465, 210, 465, 190))
    xc, yc = t1["C"]
    o.append(fk.cline(xc, yc, xc, 250) + fk.cline(xc, 250, 575, 250) + fk.cline(575, 250, 575, 190))
    o.append(fk.cline(n1[0], n1[1], 300, n1[1], GRAY, 1.8, "7 4") + fk.cline(300, n1[1], 505, n1[1], GRAY, 1.8, "7 4"))
    o.append(mid_arrow(380, n1[1], 330, n1[1], GREEN))
    o.append(lab(355, n1[1] - 14, "I_{N}", GREEN, 13, italic=True))
    o.append(fk.note(300, n1[1] + 16, "neutral wire (4-wire system)", 11, color=GRAY))
    o.append(fk.note(300, n1[1] + 31, "take it away: 3-wire system", 11, color=GRAY))
    for k, (x, y) in (("A", (300, ya)), ("B", (300, 210)), ("C", (300, 250))):
        o.append(mid_arrow(x - 25, y, x + 15, y, PH[k]))
        o.append(lab(x - 5, y - 14, f"I_{{{k}}}", PH[k], 12, italic=True))
    o.append(fk.note(110, 280, "balanced source", 12))
    o.append(fk.note(520, 280, "unbalanced star load", 12))
    write("ec11-star-star", svg(640, 295, "\n".join(o)))


def fig_neutral_current():
    o = []
    s = 16  # pixels per ampere
    ox, oy = 60, 150
    ia = (10, 0)
    ib = (5 * math.cos(math.radians(-120)), 5 * math.sin(math.radians(-120)))
    ic = (10 * math.cos(math.radians(120)), 10 * math.sin(math.radians(120)))
    P = lambda x, y: (ox + x * s, oy - y * s)  # noqa: E731
    p0 = (0, 0)
    p1 = (ia[0], ia[1])
    p2 = (p1[0] + ib[0], p1[1] + ib[1])
    p3 = (p2[0] + ic[0], p2[1] + ic[1])
    o.append(vec(*P(*p0), *P(*p1), RED, 2.6))
    o.append(lab(P(*p1)[0] + 6, oy - 12, "I_{A} = 10 A at 0°", RED, 12, "start"))
    o.append(vec(*P(*p1), *P(*p2), ORANGE, 2.6))
    o.append(lab(P(*p2)[0] + 30, (P(*p1)[1] + P(*p2)[1]) / 2 + 10, "I_{B} = 5 A at −120°", ORANGE, 12, "start"))
    o.append(vec(*P(*p2), *P(*p3), BLUE, 2.6))
    o.append(lab(P(*p3)[0] + 48, P(*p3)[1] + 22, "I_{C} = 10 A at 120°", BLUE, 12, "start"))
    o.append(vec(*P(*p0), *P(*p3), GREEN, 3.0))
    o.append(lab(20, P(*p3)[1] - 16, "I_{N} = sum = 5 A at 60°", GREEN, 13, "start", weight="bold"))
    o.append(fk.dot(*P(0, 0), 3.5))
    tx = 330
    rows = [("put the three currents head to tail", CC, "bold"),
            ("balanced: the path closes, sum = 0", GRAY, None),
            ("unbalanced: a gap is left", CC, None),
            ("the neutral wire carries that gap", GREEN, "bold")]
    for k, (t, col, w) in enumerate(rows):
        o.append(lab(tx, 60 + k * 24, t, col, 13, "start", weight=w))
    write("ec11-neutral-current", svg(600, 230, "\n".join(o)))


def _triangle_panel(cx, cy, r, shift, labels, title, note_rows):
    """Supply triangle A (0 deg), B (-120), C (120) in units of the phase voltage; N at centre; N' shifted."""
    o = []
    pts = {"A": pol(cx, cy, r, 0), "B": pol(cx, cy, r, -120), "C": pol(cx, cy, r, 120)}
    o.append(fk.polygon([pts["A"], pts["B"], pts["C"]], GRAY, None, width=1.2))
    for k, p in pts.items():
        o.append(fk.cline(cx, cy, p[0], p[1], GRAY, 1.1, "4 3"))
        o.append(fk.dot(*p, 4, PH[k]))
    o.append(lab(pts["A"][0] + 12, pts["A"][1], "A", RED, 14, "start", weight="bold"))
    o.append(lab(pts["B"][0] - 8, pts["B"][1] + 14, "B", ORANGE, 14, weight="bold"))
    o.append(lab(pts["C"][0] - 8, pts["C"][1] - 14, "C", BLUE, 14, weight="bold"))
    sx, sy = cx + shift[0] * r, cy - shift[1] * r
    for k, p in pts.items():
        o.append(fk.cline(sx, sy, p[0], p[1], GREEN, 2.2))
    o.append(vec(cx, cy, sx, sy, PURPLE, 2.0, head=8) if math.hypot(*shift) > 0.05 else "")
    o.append(fk.dot(cx, cy, 4) + lab(cx - 6, cy + 14, "N", CC, 12, "end", weight="bold"))
    o.append(fk.dot(sx, sy, 5, GREEN) + lab(sx - 6, sy - 16, "N'", GREEN, 13, "start", weight="bold"))
    for (x, y, t, col) in labels:
        o.append(lab(x, y, t, col, 12))
    o.append(lab(cx, 22, title, CC, 13, weight="bold"))
    for k, t in enumerate(note_rows):
        o.append(fk.note(cx, cy + r * 0.9 + 26 + k * 16, t, 12))
    return o


def fig_neutral_shift():
    o = []
    cx, cy, r = 160, 150, 110
    # example: Z_A = 10, Z_B = Z_C = 20 ohm, Vph = 100: N'N = 0.25 Vph at 0 deg
    o += _triangle_panel(cx, cy, r, (0.25, 0), [(cx + 78, cy - 14, "75 V", GREEN), (cx - 10, cy + 70, "114.6 V", GREEN),
                                               (cx + 20, cy - 70, "114.6 V", GREEN)],
                         "Z_{A} = 10 Ω, Z_{B} = Z_{C} = 20 Ω", ["N' is pulled towards the heavy phase A"])
    tx = 360
    rows = [("grey dashed: source phase voltages (100 V)", GRAY, None),
            ("green: voltages across the load phases", GREEN, None),
            ("purple: neutral shift V_{N'N} = 25 V", PURPLE, None),
            ("", CC, None),
            ("no neutral wire: N' is free to move", CC, "bold"),
            ("it settles where the three load", CC, None),
            ("currents add to zero (KCL at N')", CC, None)]
    for k, (t, col, w) in enumerate(rows):
        o.append(lab(tx, 70 + k * 24, t, col, 13, "start", weight=w))
    write("ec11-neutral-shift", svg(680, 300, "\n".join(o)))


def fig_open_phase():
    o = []
    cx, cy, r = 170, 150, 110
    o += _triangle_panel(cx, cy, r, (0.25, -0.433),
                         [(cx + 70, cy + 12, "86.6 V", GREEN), (cx - 44, cy + 62, "86.6 V", GREEN),
                          (cx - 52, cy - 14, "150 V", GREEN)],
                         "phase C open, Z_{A} = Z_{B}, no neutral",
                         ["N' sits at the middle of line AB"])
    tx = 370
    rows = [("Z_{A} and Z_{B} are now in series", CC, "bold"),
            ("across the line voltage V_{AB} = 173.2 V", CC, None),
            ("equal Z: each gets half = 86.6 V", GREEN, "bold"),
            ("", CC, None),
            ("not 100 V: the star point has moved", CC, None),
            ("the open gap in phase C sees 150 V", GRAY, None)]
    for k, (t, col, w) in enumerate(rows):
        o.append(lab(tx, 70 + k * 24, t, col, 13, "start", weight=w))
    write("ec11-open-phase", svg(700, 300, "\n".join(o)))


def fig_seq_indicator():
    o = []
    ys = {"A": 60, "B": 130, "C": 200}
    for k, y in ys.items():
        o.append(lab(28, y, k, PH[k], 14, "end", weight="bold"))
        o.append(fk.cline(36, y, 120, y))
    # capacitor on A, lamps on B and C, star point at (250, 200)
    o.append(fk.cline(120, 60, 160, 60) + fk.cap_h(167, 60) + fk.cline(174, 60, 250, 60) + fk.cline(250, 60, 250, 240))
    o.append(fk.cline(120, 130, 168, 130) + lamp(180, 130) + fk.cline(192, 130, 250, 130))
    o.append(fk.cline(120, 200, 168, 200) + lamp(180, 200) + fk.cline(192, 200, 250, 200))
    o.append(fk.dot(250, 130, 3.5) + fk.dot(250, 200, 3.5))
    o.append(fk.cline(250, 240, 250, 240))
    o.append(lab(258, 240, "n' (floating star point)", CC, 11, "start"))
    o.append(lab(167, 38, "capacitor", PURPLE, 12))
    o.append(fk.note(180, 108, "lamp", 11))
    o.append(fk.note(180, 178, "lamp", 11))
    o.append(lab(140, 280, "X_{C} = R of each lamp", PURPLE, 12))
    o += _triangle_panel(500, 140, 100, (-0.2, 0.6),
                         [(560, 222, "B lamp: 1.50 V_{ph}, bright", ORANGE), (390, 110, "C lamp: 0.40 V_{ph}, dim", BLUE)],
                         "where n' goes (sequence ABC)", ["the lamp on the phase after", "the capacitor phase glows bright"])
    write("ec11-seq-indicator", svg(700, 320, "\n".join(o)))


def fig_two_phase():
    o = []
    X, Y, parts = fk.axes(40, 40, 300, 150, 0, 360, -1.3, 1.3, "ωt", "")
    o += parts
    o.append(fk.poly(fk.curve(lambda t: math.sin(math.radians(t)), 0, 360, X, Y), RED, 2.2))
    o.append(fk.poly(fk.curve(lambda t: math.cos(math.radians(t)), 0, 360, X, Y), BLUE, 2.2))
    o.append(lab(X(100), Y(1) - 12, "v_{a} = V_{m} sin ωt", RED, 12, "start", italic=True))
    o.append(lab(X(215), Y(1.1), "v_{b} = V_{m} cos ωt", BLUE, 12, "start", italic=True))
    for t in (90, 180, 270, 360):
        o.append(fk.cline(X(t), Y(0) - 3, X(t), Y(0) + 3) + fk.note(X(t), Y(0) + 13, f"{t}°", 10))
    o.append(fk.note(190, 225, "two equal waves, 90° apart", 12))
    cx, cy, r = 470, 150, 90
    pa = pol(cx, cy, r, 0)
    pb = pol(cx, cy, r, 90)
    o.append(vec(cx, cy, *pa, RED, 2.4) + lab(pa[0] + 6, pa[1] + 14, "I_{a}", RED, 13, italic=True))
    o.append(vec(cx, cy, *pb, BLUE, 2.4) + lab(pb[0] - 16, pb[1] + 4, "I_{b}", BLUE, 13, "end", italic=True))
    sm = (pa[0] + pb[0] - cx, pa[1] + pb[1] - cy)
    o.append(vec(pa[0], pa[1], *sm, BLUE, 1.4, dash=True))
    o.append(vec(cx, cy, *sm, GREEN, 3.0))
    o.append(lab(sm[0] + 8, sm[1] - 6, "I_{a} + I_{b} = √2 I", GREEN, 13, "start", weight="bold"))
    o.append(fk.poly([(cx + 14, cy), (cx + 14, cy - 14), (cx, cy - 14)], GRAY, 1.4))
    o.append(fk.note(cx - 8, cy + 16, "90° apart", 11, "end", GRAY))
    o.append(fk.note(cx + 20, 225, "3-wire: the common wire carries √2 × I", 12, color=GREEN))
    write("ec11-two-phase", svg(680, 245, "\n".join(o)))


def _poly_panel(cx, cy, r, n, title):
    o = []
    for k in range(n):
        x, y = pol(cx, cy, r, 90 - k * 360 / n)
        o.append(vec(cx, cy, x, y, BLUE if k else RED, 2.0))
    p0 = pol(cx, cy, r, 90)
    p1 = pol(cx, cy, r, 90 - 360 / n)
    o.append(fk.cline(*p0, *p1, GREEN, 3.0))
    a = 90 - 180 / n
    o.append(arc(cx, cy, 0.22 * r, 90, 90 - 360 / n, PURPLE, 1.6))
    lx, ly = pol(cx, cy, 0.36 * r, a)
    o.append(fk.note(lx, ly, f"{360 // n}°", 11, color=PURPLE))
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    o.append(fk.note(mx + 10, my - 12, "line", 12, "start", GREEN, weight="bold"))
    o.append(lab(cx, 26, title, CC, 13, weight="bold"))
    return o


def fig_n_phase():
    o = []
    o += _poly_panel(130, 150, 85, 3, "3-phase: line = √3 V_{ph}")
    o += _poly_panel(380, 150, 85, 6, "6-phase: line = V_{ph}")
    tx = 520
    rows = [("n arrows, each V_{ph} long,", CC, None), ("360°/n apart", CC, None),
            ("line voltage = the chord", GREEN, "bold"), ("between two tips", GREEN, None),
            ("= 2 V_{ph} sin(180°/n)", GREEN, "bold")]
    for k, (t, col, w) in enumerate(rows):
        o.append(lab(tx, 90 + k * 24, t, col, 13, "start", weight=w))
    write("ec11-n-phase", svg(720, 270, "\n".join(o)))


FIGS.update({
    "ec11-three-waves": fig_three_waves,
    "ec11-power-smooth": fig_power_smooth,
    "ec11-sequence": fig_sequence,
    "ec11-star-circuit": fig_star_circuit,
    "ec11-star-phasor": fig_star_phasor,
    "ec11-delta-circuit": fig_delta_circuit,
    "ec11-delta-phasor": fig_delta_phasor,
    "ec11-per-phase": fig_per_phase,
    "ec11-twowatt-circuit": fig_twowatt_circuit,
    "ec11-twowatt-phasor": fig_twowatt_phasor,
    "ec11-twowatt-graph": fig_twowatt_graph,
    "ec11-star-star": fig_star_star,
    "ec11-neutral-current": fig_neutral_current,
    "ec11-neutral-shift": fig_neutral_shift,
    "ec11-open-phase": fig_open_phase,
    "ec11-seq-indicator": fig_seq_indicator,
    "ec11-two-phase": fig_two_phase,
    "ec11-n-phase": fig_n_phase,
})


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
