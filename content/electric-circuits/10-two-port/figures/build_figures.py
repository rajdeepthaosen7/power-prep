"""Concept figures for Electric Circuits Ch 10 (two-port networks).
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


def fig_box():
    o = []
    o.append(f'<rect x="230" y="40" width="200" height="140" rx="8" stroke="currentColor" fill="{BLUE}" fill-opacity="0.08" stroke-width="1.8"/>')
    o.append(ctext(330, 110, "linear network", "currentColor", 13, italic=False))
    o.append(ctext(330, 130, "(no independent sources)", "currentColor", 11, italic=False))
    for x1, x2, xt in [(110, 230, 100), (430, 550, 560)]:
        o.append(line(x1, 60, x2, 60)); o.append(line(x1, 160, x2, 160))
        o.append(circle(xt + (6 if xt < 300 else -6), 60, 4)); o.append(circle(xt + (6 if xt < 300 else -6), 160, 4))
    o.append(vec(150, 60, 190, 60, RED, 2, head=8)); o.append(ctext(170, 44, "I1", RED, 13))
    o.append(vec(510, 60, 470, 60, RED, 2, head=8)); o.append(ctext(490, 44, "I2", RED, 13))
    o.append(ctext(120, 85, "+", "currentColor", 14, italic=False)); o.append(ctext(120, 140, "−", "currentColor", 14, italic=False)); o.append(ctext(135, 112, "V1", BLUE, 13, anchor="start"))
    o.append(ctext(540, 85, "+", "currentColor", 14, italic=False)); o.append(ctext(540, 140, "−", "currentColor", 14, italic=False)); o.append(ctext(525, 112, "V2", BLUE, 13, anchor="end"))
    o.append(ctext(70, 112, "port 1", "currentColor", 12, italic=False)); o.append(ctext(600, 112, "port 2", "currentColor", 12, italic=False))
    o.append(ctext(330, 215, "both currents flow INTO the network; pick any two of V1, I1, V2, I2 as inputs", "currentColor", 12, italic=False))
    o.append(ctext(330, 237, "Z: V from I; Y: I from V; h: V1, I2 from I1, V2; ABCD: V1, I1 from V2, −I2", BLUE, 12, italic=False))
    write("ec10-box", svg(660, 250, "\n".join(o)))


# ---------------------------------------------------------------------------
# Concept figures added in the Dec 2026 rewrite (two lessons). They use figkit.
# ---------------------------------------------------------------------------
import figkit as fk  # noqa: E402

CC = "currentColor"
GRAY = fk.GRAY


def term(x, y):
    return fk.circle(x, y, 4)


def zh(x1, x2, y, lab, color=CC, ly=-17, w=44):
    """Horizontal impedance drawn as a small box between x1 and x2."""
    cx = (x1 + x2) / 2
    w = min(w, x2 - x1 - 10)
    fill = color if color != CC else None
    return (fk.cline(x1, y, cx - w / 2, y, color) + fk.cline(cx + w / 2, y, x2, y, color) +
            fk.rbox(cx - w / 2, y - 8, cx + w / 2, y + 8, color, fill=fill, op=0.12, r=3) +
            fk.ctext(cx, y + ly, lab, color, 13, italic=True))


def zv(x, y1, y2, lab, color=CC, lx=13, anchor="start", h=40):
    """Vertical impedance drawn as a small box between y1 and y2."""
    cy = (y1 + y2) / 2
    h = min(h, y2 - y1 - 10)
    fill = color if color != CC else None
    return (fk.cline(x, y1, x, cy - h / 2, color) + fk.cline(x, cy + h / 2, x, y2, color) +
            fk.rbox(x - 8, cy - h / 2, x + 8, cy + h / 2, color, fill=fill, op=0.12, r=3) +
            fk.ctext(x + lx, cy, lab, color, 13, anchor=anchor, italic=True))


def rh(x1, x2, y, lab, color=CC, ly=-15):
    """Horizontal resistor (zig-zag) with a value label."""
    cx = (x1 + x2) / 2
    return (fk.cline(x1, y, cx - 20, y, color) + fk.resistor_h(cx - 20, cx + 20, y, color, amp=5) +
            fk.cline(cx + 20, y, x2, y, color) + fk.ctext(cx, y + ly, lab, color, 12))


def rv(x, y1, y2, lab, color=CC, lx=12):
    cy = (y1 + y2) / 2
    return (fk.cline(x, y1, x, cy - 20, color) + fk.resistor_v(x, cy - 20, cy + 20, color, amp=5) +
            fk.cline(x, cy + 20, x, y2, color) + fk.ctext(x + lx, cy, lab, color, 12, anchor="start"))


def tnet(x0, y0, w=230, h=110, labs=("Za", "Zb", "Zc"), cols=(CC, CC, CC)):
    """T network: series arms on the top wire, shunt arm in the middle. Terminals at x0 and x0 + w."""
    yt, yb, xm = y0, y0 + h, x0 + w / 2
    o = [zh(x0, xm, yt, labs[0], cols[0]), zh(xm, x0 + w, yt, labs[1], cols[1]),
         zv(xm, yt, yb, labs[2], cols[2]), fk.cline(x0, yb, x0 + w, yb), fk.dot(xm, yt), fk.dot(xm, yb),
         term(x0 - 4, yt), term(x0 - 4, yb), term(x0 + w + 4, yt), term(x0 + w + 4, yb)]
    return "\n".join(o)


def pinet(x0, y0, w=230, h=110, labs=("Ya", "Yb", "Yc"), cols=(CC, CC, CC)):
    """π network: shunt arms at both ends, series arm on the top wire."""
    yt, yb = y0, y0 + h
    xa, xb = x0 + 45, x0 + w - 45
    o = [fk.cline(x0, yt, xa, yt), zh(xa, xb, yt, labs[2], cols[2]), fk.cline(xb, yt, x0 + w, yt),
         zv(xa, yt, yb, labs[0], cols[0]), zv(xb, yt, yb, labs[1], cols[1]),
         fk.cline(x0, yb, x0 + w, yb)]
    for x in (xa, xb):
        o += [fk.dot(x, yt), fk.dot(x, yb)]
    o += [term(x0 - 4, yt), term(x0 - 4, yb), term(x0 + w + 4, yt), term(x0 + w + 4, yb)]
    return "\n".join(o)


def vmark(x, yt, yb, lab, color=BLUE, side="left"):
    """+ and − marks and a voltage name between two terminals."""
    dx = -14 if side == "left" else 14
    anc = "end" if side == "left" else "start"
    return (fk.ctext(x + dx * 0.6, yt + 18, "+", CC, 14) + fk.ctext(x + dx * 0.6, yb - 18, "−", CC, 14) +
            fk.ctext(x + dx, (yt + yb) / 2, lab, color, 13, anchor=anc, italic=True))


def fig_t_pi():
    o = []
    o.append(fk.ctext(195, 22, "T network (a star)", CC, 14, weight="bold"))
    o.append(tnet(80, 70, labs=("Za", "Zb", "Zc")))
    o.append(vmark(76, 70, 180, "V1")); o.append(vmark(314, 70, 180, "V2", side="right"))
    o.append(fk.vec(30, 70, 62, 70, RED, 2, head=8)); o.append(fk.ctext(44, 56, "I1", RED, 13, italic=True))
    o.append(fk.vec(362, 70, 330, 70, RED, 2, head=8)); o.append(fk.ctext(348, 56, "I2", RED, 13, italic=True))
    o.append(fk.lines(195, 210, ["two series arms Za, Zb on the top wire,", "one shunt arm Zc down the middle"], 12))
    o.append(fk.ctext(535, 22, "π network (a delta)", CC, 14, weight="bold"))
    o.append(pinet(420, 70, labs=("Ya", "Yb", "Yc")))
    o.append(vmark(416, 70, 180, "V1")); o.append(vmark(654, 70, 180, "V2", side="right"))
    o.append(fk.lines(535, 210, ["one series arm Yc on the top wire,", "two shunt arms Ya, Yb at the ends"], 12))
    o.append(fk.ctext(360, 252, "bottom wire is common to both ports; labels are impedances (Z) or admittances (Y)", CC, 12))
    write("ec10-t-pi", svg(720, 270, "\n".join(o)))


def fig_z_tests():
    o = []
    # (a) port 2 open, current I1 pushed into port 1
    x0, y0 = 70, 60
    o.append(tnet(x0, y0, labs=("Za", "Zb", "Zc"), cols=(RED, GRAY, RED)))
    o.append(fk.vec(20, y0, 52, y0, RED, 2, head=8)); o.append(fk.ctext(34, y0 - 14, "I1", RED, 13, italic=True))
    o.append(vmark(66, y0, y0 + 110, "V1"))
    o.append(vmark(304, y0, y0 + 110, "V2", side="right"))
    o.append(fk.ctext(255, y0 + 30, "no current", GRAY, 11))
    o.append(fk.vec(185, y0 + 22, 185, y0 + 88, RED, 1.6, head=7))
    o.append(fk.ctext(185, 22, "(a) port 2 OPEN (I2 = 0), drive port 1", CC, 13, weight="bold"))
    o.append(fk.lines(185, 215, ["Z11 = V1 / I1 = Za + Zc", "Z21 = V2 / I1 = Zc  (V2 is the drop on Zc)"], 12))
    # (b) port 1 open, current I2 pushed into port 2
    x0 = 430
    o.append(tnet(x0, y0, labs=("Za", "Zb", "Zc"), cols=(GRAY, RED, RED)))
    o.append(fk.vec(710, y0, 678, y0, RED, 2, head=8)); o.append(fk.ctext(696, y0 - 14, "I2", RED, 13, italic=True))
    o.append(vmark(426, y0, y0 + 110, "V1"))
    o.append(vmark(664, y0, y0 + 110, "V2", side="right"))
    o.append(fk.ctext(475, y0 + 30, "no current", GRAY, 11))
    o.append(fk.vec(545, y0 + 22, 545, y0 + 88, RED, 1.6, head=7))
    o.append(fk.ctext(545, 22, "(b) port 1 OPEN (I1 = 0), drive port 2", CC, 13, weight="bold"))
    o.append(fk.lines(545, 215, ["Z22 = V2 / I2 = Zb + Zc", "Z12 = V1 / I2 = Zc  (V1 is the drop on Zc)"], 12))
    write("ec10-z-tests", svg(730, 250, "\n".join(o)))


def fig_y_tests():
    o = []
    for k, (x0, title) in enumerate([(80, "(a) port 2 SHORTED (V2 = 0), apply V1"),
                                      (440, "(b) port 1 SHORTED (V1 = 0), apply V2")]):
        y0, w, h = 70, 230, 110
        xa, xb = x0 + 45, x0 + w - 45
        if k == 0:
            cols = (RED, GRAY, RED)
        else:
            cols = (GRAY, RED, RED)
        o.append(pinet(x0, y0, w, h, labs=("Ya", "Yb", "Yc"), cols=cols))
        o.append(fk.ctext(x0 + w / 2, 24, title, CC, 13, weight="bold"))
        if k == 0:
            o.append(vmark(x0 - 4, y0, y0 + h, "V1"))
            o.append(fk.cline(x0 + w + 4, y0 + 4, x0 + w + 4, y0 + h - 4, GREEN, 3))
            o.append(fk.ctext(x0 + w + 12, y0 + h / 2, "short", GREEN, 12, anchor="start"))
            o.append(fk.vec(x0 + 64, y0 + 16, x0 + 120, y0 + 16, RED, 1.6, head=7))
            o.append(fk.ctext(x0 + 92, y0 + 30, "Yc·V1", RED, 11))
            o.append(fk.vec(x0 + w + 40, y0 - 4, x0 + w + 12, y0 - 4, BLUE, 1.6, dash=True, head=7))
            o.append(fk.ctext(x0 + w + 44, y0 - 16, "I2 (counted inward)", BLUE, 11, anchor="end"))
            o.append(fk.ctext(xb + 12, y0 + h - 14, "V = 0", GRAY, 11, anchor="start"))
            o.append(fk.lines(x0 + w / 2, 222, ["Y11 = I1 / V1 = Ya + Yc", "Y21 = I2 / V1 = −Yc  (the current really comes OUT)"], 12))
        else:
            o.append(vmark(x0 + w + 4, y0, y0 + h, "V2", side="right"))
            o.append(fk.cline(x0 - 4, y0 + 4, x0 - 4, y0 + h - 4, GREEN, 3))
            o.append(fk.ctext(x0 - 12, y0 + h / 2, "short", GREEN, 12, anchor="end"))
            o.append(fk.vec(x0 + w - 64, y0 + 16, x0 + w - 120, y0 + 16, RED, 1.6, head=7))
            o.append(fk.ctext(x0 + w - 92, y0 + 30, "Yc·V2", RED, 11))
            o.append(fk.ctext(xa + 12, y0 + h - 14, "V = 0", GRAY, 11, anchor="start"))
            o.append(fk.lines(x0 + w / 2, 222, ["Y22 = I2 / V2 = Yb + Yc", "Y12 = I1 / V2 = −Yc"], 12))
    write("ec10-y-tests", svg(760, 256, "\n".join(o)))


def blackbox(x1, y1, x2, y2, lab="N", color=BLUE):
    return (fk.rbox(x1, y1, x2, y2, CC, fill=color, op=0.08, r=8) +
            fk.ctext((x1 + x2) / 2, (y1 + y2) / 2, lab, CC, 14, weight="bold"))


def isrc(x, yt, yb, lab, color=RED, up=True):
    """Current source between two terminals, arrow pointing up (current into the top terminal)."""
    cy = (yt + yb) / 2
    o = [fk.cline(x, yt, x, cy - 16), fk.cline(x, cy + 16, x, yb), fk.circle(x, cy, 16, color)]
    o.append(fk.vec(x, cy + 10, x, cy - 10, color, 1.8, head=7) if up else fk.vec(x, cy - 10, x, cy + 10, color, 1.8, head=7))
    o.append(fk.ctext(x - 22, cy, lab, color, 13, anchor="end", italic=True))
    return "\n".join(o)


def vmeter(x, yt, yb, lab, color=BLUE):
    cy = (yt + yb) / 2
    return (fk.cline(x, yt, x, cy - 16) + fk.cline(x, cy + 16, x, yb) + fk.circle(x, cy, 16, color) +
            fk.ctext(x, cy, "V", color, 13, weight="bold") + fk.ctext(x + 22, cy, lab, color, 13, anchor="start", italic=True))


def fig_reciprocity():
    o = []
    for k, x0 in enumerate([20, 380]):
        bx1, bx2, yt, yb = x0 + 90, x0 + 230, 70, 170
        o.append(blackbox(bx1, yt - 15, bx2, yb + 15, "R, L, C, M"))
        o.append(fk.ctext((bx1 + bx2) / 2, yb - 10, "no dependent sources", CC, 10))
        for xs, xe in [(x0 + 40, bx1), (bx2, x0 + 280)]:
            o.append(fk.cline(xs, yt, xe, yt)); o.append(fk.cline(xs, yb, xe, yb))
        if k == 0:
            o.append(isrc(x0 + 40, yt, yb, "I"))
            o.append(vmeter(x0 + 280, yt, yb, "reads V"))
            o.append(fk.ctext(x0 + 160, 30, "(a) source at port 1, meter at port 2", CC, 13, weight="bold"))
            o.append(fk.lines(x0 + 160, 222, ["port 2 is open (a meter draws no current)", "V / I = Z21"], 12))
        else:
            o.append(vmeter(x0 + 40, yt, yb, ""))
            o.append(fk.ctext(x0 + 40, yb + 18, "reads V", BLUE, 13, anchor="middle", italic=True))
            o.append(isrc(x0 + 280, yt, yb, ""))
            o.append(fk.ctext(x0 + 304, (yt + yb) / 2, "I", RED, 13, anchor="start", italic=True))
            o.append(fk.ctext(x0 + 160, 30, "(b) swap: source at port 2, meter at port 1", CC, 13, weight="bold"))
            o.append(fk.lines(x0 + 160, 222, ["reciprocity theorem: the SAME V is read", "V / I = Z12, so Z12 = Z21"], 12))
    write("ec10-reciprocity", svg(720, 250, "\n".join(o)))


def mini(x, y, left, right, w=80, h=50):
    """A small two-port box with the state of each port: 'drive', 'open' or 'short'."""
    o = [fk.rbox(x, y, x + w, y + h, CC, fill=BLUE, op=0.08, r=5)]
    for side, state in (("L", left), ("R", right)):
        xe = x - 34 if side == "L" else x + w + 34
        xi = x if side == "L" else x + w
        o.append(fk.cline(xe, y + 10, xi, y + 10)); o.append(fk.cline(xe, y + h - 10, xi, y + h - 10))
        if state == "short":
            o.append(fk.cline(xe, y + 10, xe, y + h - 10, GREEN, 3))
            o.append(fk.ctext(xe + (-6 if side == "L" else 6), y + h / 2, "short", GREEN, 11, anchor="end" if side == "L" else "start"))
        elif state == "open":
            o.append(term(xe, y + 10)); o.append(term(xe, y + h - 10))
            o.append(fk.ctext(xe + (-8 if side == "L" else 8), y + h / 2, "open", ORANGE, 11, anchor="end" if side == "L" else "start"))
        else:
            o.append(fk.cline(xe, y + 10, xe, y + h / 2 - 11)); o.append(fk.cline(xe, y + h / 2 + 11, xe, y + h - 10))
            o.append(fk.circle(xe, y + h / 2, 11, RED))
            o.append(fk.ctext(xe, y + h / 2, "~", RED, 13, weight="bold"))
    return "\n".join(o)


def fig_tests_map():
    o = []
    rows = [("Z", ("drive", "open"), "Z11, Z21", ("open", "drive"), "Z12, Z22"),
            ("Y", ("drive", "short"), "Y11, Y21", ("short", "drive"), "Y12, Y22"),
            ("h", ("drive", "short"), "h11, h21", ("open", "drive"), "h12, h22"),
            ("ABCD", ("drive", "open"), "A, C", ("drive", "short"), "B, D")]
    o.append(fk.ctext(250, 20, "test 1", CC, 13, weight="bold"))
    o.append(fk.ctext(560, 20, "test 2", CC, 13, weight="bold"))
    for k, (name, t1, g1, t2, g2) in enumerate(rows):
        y = 40 + k * 85
        o.append(fk.ctext(40, y + 25, name, PURPLE, 16, weight="bold"))
        o.append(mini(170, y, *t1)); o.append(fk.ctext(210, y + 25, g1, CC, 12, italic=True))
        o.append(mini(480, y, *t2)); o.append(fk.ctext(520, y + 25, g2, CC, 12, italic=True))
        if k < 3:
            o.append(fk.cline(20, y + 70, 680, y + 70, GRAY, 0.8, dash="3 4"))
    o.append(fk.ctext(350, 395, "red ~ = the port we drive;  open = no current (I = 0);  short = no voltage (V = 0)", CC, 12))
    write("ec10-tests-map", svg(700, 412, "\n".join(o)))


# ---- lesson 2 -------------------------------------------------------------

def pins(bx1, bx2, y1, y2):
    """y positions of a box's top and bottom pins."""
    return y1 + 14, y2 - 14


def fig_conn_series():
    o = []
    bx1, bx2 = 220, 360
    A = (40, 120); B = (170, 250)
    o.append(blackbox(bx1, A[0], bx2, A[1], "Na")); o.append(blackbox(bx1, B[0], bx2, B[1], "Nb", ORANGE))
    at, ab = pins(bx1, bx2, *A); bt, bb = pins(bx1, bx2, *B)
    # left side: in series
    o.append(fk.cline(90, at, bx1, at)); o.append(fk.cline(170, ab, bx1, ab)); o.append(fk.cline(170, ab, 170, bt))
    o.append(fk.cline(170, bt, bx1, bt)); o.append(fk.cline(90, bb, bx1, bb))
    o.append(term(86, at)); o.append(term(86, bb))
    o.append(fk.vec(110, at, 150, at, RED, 2, head=8)); o.append(fk.ctext(130, at - 14, "I1", RED, 13, italic=True))
    o.append(fk.ctext(196, (at + ab) / 2, "V1a", BLUE, 12, italic=True)); o.append(fk.ctext(196, (bt + bb) / 2, "V1b", BLUE, 12, italic=True))
    o.append(fk.vec(160, ab + 4, 160, bt - 4, RED, 1.6, head=7))
    o.append(fk.ctext(66, (at + bb) / 2, "V1", BLUE, 14, anchor="end", italic=True))
    o.append(fk.ctext(76, at + 18, "+", CC, 14)); o.append(fk.ctext(76, bb - 18, "−", CC, 14))
    # right side: in series
    o.append(fk.cline(bx2, at, 490, at)); o.append(fk.cline(bx2, ab, 410, ab)); o.append(fk.cline(410, ab, 410, bt))
    o.append(fk.cline(bx2, bt, 410, bt)); o.append(fk.cline(bx2, bb, 490, bb))
    o.append(term(494, at)); o.append(term(494, bb))
    o.append(fk.vec(470, at, 430, at, RED, 2, head=8)); o.append(fk.ctext(450, at - 14, "I2", RED, 13, italic=True))
    o.append(fk.ctext(384, (at + ab) / 2, "V2a", BLUE, 12, italic=True)); o.append(fk.ctext(384, (bt + bb) / 2, "V2b", BLUE, 12, italic=True))
    o.append(fk.ctext(514, (at + bb) / 2, "V2", BLUE, 14, anchor="start", italic=True))
    o.append(fk.ctext(504, at + 18, "+", CC, 14)); o.append(fk.ctext(504, bb - 18, "−", CC, 14))
    o.append(fk.lines(290, 285, ["SERIES–SERIES: one current flows through both boxes at each port,",
                                 "and the port voltages add:  V1 = V1a + V1b,  V2 = V2a + V2b",
                                 "so  Z(whole) = Z(Na) + Z(Nb)   (add the Z matrices)"], 12, gap=17))
    write("ec10-conn-series", svg(580, 340, "\n".join(o)))


def fig_conn_parallel():
    o = []
    bx1, bx2 = 220, 360
    A = (40, 120); B = (170, 250)
    o.append(blackbox(bx1, A[0], bx2, A[1], "Na")); o.append(blackbox(bx1, B[0], bx2, B[1], "Nb", ORANGE))
    at, ab = pins(bx1, bx2, *A); bt, bb = pins(bx1, bx2, *B)
    # left: top rail at x=140, bottom rail at x=180
    o.append(fk.cline(90, at, bx1, at)); o.append(fk.cline(140, at, 140, bt)); o.append(fk.cline(140, bt, bx1, bt))
    o.append(fk.cline(180, ab, bx1, ab)); o.append(fk.cline(180, ab, 180, bb)); o.append(fk.cline(90, bb, bx1, bb))
    o.append(fk.dot(140, at)); o.append(fk.dot(180, bb))
    o.append(term(86, at)); o.append(term(86, bb))
    o.append(fk.vec(96, at, 130, at, RED, 2, head=8)); o.append(fk.ctext(112, at - 14, "I1", RED, 13, italic=True))
    o.append(fk.vec(160, at - 1, 196, at - 1, RED, 1.6, head=7)); o.append(fk.ctext(178, at - 14, "I1a", RED, 11, italic=True))
    o.append(fk.vec(186, bt - 1, 216, bt - 1, RED, 1.6, head=7)); o.append(fk.ctext(201, bt - 14, "I1b", RED, 11, italic=True))
    o.append(fk.ctext(66, (at + bb) / 2, "V1", BLUE, 14, anchor="end", italic=True))
    o.append(fk.ctext(76, at + 18, "+", CC, 14)); o.append(fk.ctext(76, bb - 18, "−", CC, 14))
    # right
    o.append(fk.cline(bx2, at, 490, at)); o.append(fk.cline(440, at, 440, bt)); o.append(fk.cline(bx2, bt, 440, bt))
    o.append(fk.cline(bx2, ab, 400, ab)); o.append(fk.cline(400, ab, 400, bb)); o.append(fk.cline(bx2, bb, 490, bb))
    o.append(fk.dot(440, at)); o.append(fk.dot(400, bb))
    o.append(term(494, at)); o.append(term(494, bb))
    o.append(fk.vec(484, at, 450, at, RED, 2, head=8)); o.append(fk.ctext(468, at - 14, "I2", RED, 13, italic=True))
    o.append(fk.ctext(514, (at + bb) / 2, "V2", BLUE, 14, anchor="start", italic=True))
    o.append(fk.ctext(504, at + 18, "+", CC, 14)); o.append(fk.ctext(504, bb - 18, "−", CC, 14))
    o.append(fk.lines(290, 285, ["PARALLEL–PARALLEL: both boxes see the same V1 and the same V2,",
                                 "and the port currents add:  I1 = I1a + I1b,  I2 = I2a + I2b",
                                 "so  Y(whole) = Y(Na) + Y(Nb)   (add the Y matrices)"], 12, gap=17))
    write("ec10-conn-parallel", svg(580, 340, "\n".join(o)))


def fig_conn_hybrid():
    o = []
    bx1, bx2 = 220, 360
    A = (40, 120); B = (170, 250)
    o.append(blackbox(bx1, A[0], bx2, A[1], "Na")); o.append(blackbox(bx1, B[0], bx2, B[1], "Nb", ORANGE))
    at, ab = pins(bx1, bx2, *A); bt, bb = pins(bx1, bx2, *B)
    # left side series
    o.append(fk.cline(90, at, bx1, at)); o.append(fk.cline(170, ab, bx1, ab)); o.append(fk.cline(170, ab, 170, bt))
    o.append(fk.cline(170, bt, bx1, bt)); o.append(fk.cline(90, bb, bx1, bb))
    o.append(term(86, at)); o.append(term(86, bb))
    o.append(fk.vec(110, at, 150, at, RED, 2, head=8)); o.append(fk.ctext(130, at - 14, "I1", RED, 13, italic=True))
    o.append(fk.ctext(66, (at + bb) / 2, "V1", BLUE, 14, anchor="end", italic=True))
    o.append(fk.ctext(76, at + 18, "+", CC, 14)); o.append(fk.ctext(76, bb - 18, "−", CC, 14))
    o.append(fk.ctext(140, 150, "series", PURPLE, 12))
    # right side parallel
    o.append(fk.cline(bx2, at, 490, at)); o.append(fk.cline(440, at, 440, bt)); o.append(fk.cline(bx2, bt, 440, bt))
    o.append(fk.cline(bx2, ab, 400, ab)); o.append(fk.cline(400, ab, 400, bb)); o.append(fk.cline(bx2, bb, 490, bb))
    o.append(fk.dot(440, at)); o.append(fk.dot(400, bb))
    o.append(term(494, at)); o.append(term(494, bb))
    o.append(fk.vec(484, at, 450, at, RED, 2, head=8)); o.append(fk.ctext(468, at - 14, "I2", RED, 13, italic=True))
    o.append(fk.ctext(514, (at + bb) / 2, "V2", BLUE, 14, anchor="start", italic=True))
    o.append(fk.ctext(504, at + 18, "+", CC, 14)); o.append(fk.ctext(504, bb - 18, "−", CC, 14))
    o.append(fk.ctext(446, 150, "parallel", PURPLE, 12, anchor="start"))
    o.append(fk.lines(290, 285, ["SERIES–PARALLEL: input side shares I1 and adds V1;",
                                 "output side shares V2 and adds I2",
                                 "h takes I1 and V2 as inputs, so  h(whole) = h(Na) + h(Nb)"], 12, gap=17))
    write("ec10-conn-hybrid", svg(580, 340, "\n".join(o)))


def fig_conn_cascade():
    o = []
    yt, yb = 70, 160
    o.append(blackbox(130, yt - 20, 260, yb + 20, "N1")); o.append(blackbox(400, yt - 20, 530, yb + 20, "N2", ORANGE))
    for xs, xe in [(60, 130), (260, 400), (530, 600)]:
        o.append(fk.cline(xs, yt, xe, yt)); o.append(fk.cline(xs, yb, xe, yb))
    o.append(term(56, yt)); o.append(term(56, yb)); o.append(term(604, yt)); o.append(term(604, yb))
    o.append(fk.vec(70, yt, 110, yt, RED, 2, head=8)); o.append(fk.ctext(90, yt - 14, "I1", RED, 13, italic=True))
    o.append(fk.vec(290, yt, 370, yt, RED, 2, head=8))
    o.append(fk.ctext(330, yt - 26, "−I2 of N1", RED, 12, italic=True)); o.append(fk.ctext(330, yt - 12, "= I1 of N2", RED, 12, italic=True))
    o.append(fk.ctext(330, (yt + yb) / 2 + 4, "V2 of N1 = V1 of N2", BLUE, 12, italic=True))
    o.append(fk.vec(545, yt, 590, yt, RED, 2, head=8)); o.append(fk.ctext(568, yt - 14, "−I2", RED, 13, italic=True))
    o.append(fk.ctext(40, (yt + yb) / 2, "V1", BLUE, 14, anchor="end", italic=True))
    o.append(fk.ctext(620, (yt + yb) / 2, "V2", BLUE, 14, anchor="start", italic=True))
    o.append(fk.lines(330, 225, ["CASCADE: the output pair (V2, −I2) of N1 is the input pair of N2",
                                 "so  ABCD(whole) = ABCD(N1) × ABCD(N2)   (multiply in order, source side first)"], 12, gap=17))
    write("ec10-conn-cascade", svg(660, 260, "\n".join(o)))


def fig_bridged_t():
    o = []
    x0, x1, yt, yb = 70, 390, 110, 220
    xn = (x0 + x1) / 2
    o.append(rh(x0, xn, yt, "6 Ω", BLUE)); o.append(rh(xn, x1, yt, "2 Ω", BLUE))
    o.append(rv(xn, yt, yb, "4 Ω", BLUE))
    o.append(fk.cline(x0, yb, x1, yb)); o.append(fk.dot(xn, yt)); o.append(fk.dot(xn, yb))
    # bridge
    o.append(fk.cline(x0 + 20, yt, x0 + 20, 50, ORANGE)); o.append(fk.cline(x1 - 20, yt, x1 - 20, 50, ORANGE))
    o.append(rh(x0 + 20, x1 - 20, 50, "1 Ω (bridge)", ORANGE, ly=-16))
    o.append(fk.dot(x0 + 20, yt)); o.append(fk.dot(x1 - 20, yt))
    o.append(term(x0 - 4, yt)); o.append(term(x0 - 4, yb)); o.append(term(x1 + 4, yt)); o.append(term(x1 + 4, yb))
    o.append(fk.ctext(xn + 4, yt + 16, "N", CC, 12, anchor="start", weight="bold"))
    o.append(vmark(x0 - 4, yt, yb, "V1")); o.append(vmark(x1 + 4, yt, yb, "V2", side="right"))
    o.append(fk.ctext(560, 90, "= blue T network", BLUE, 13, anchor="middle"))
    o.append(fk.ctext(560, 112, "in PARALLEL–PARALLEL with", CC, 12))
    o.append(fk.ctext(560, 134, "the orange series element", ORANGE, 13))
    o.append(fk.ctext(560, 170, "so the Y matrices add", PURPLE, 13, weight="bold"))
    o.append(fk.ctext(330, 262, "both pieces share terminals 1 and 2 and the common bottom wire, so they see the same V1 and V2", CC, 12))
    write("ec10-bridged-t", svg(680, 280, "\n".join(o)))


def fig_terminated():
    o = []
    yt, yb = 70, 170
    # source
    o.append(fk.cline(40, yt, 40, (yt + yb) / 2 - 18)); o.append(fk.cline(40, (yt + yb) / 2 + 18, 40, yb))
    o.append(fk.source(40, (yt + yb) / 2, 18, GREEN)); o.append(fk.ctext(64, (yt + yb) / 2, "Vs", GREEN, 13, italic=True, anchor="start"))
    o.append(zh(40, 150, yt, "Zs", GREEN))
    o.append(fk.cline(40, yb, 220, yb)); o.append(fk.cline(150, yt, 220, yt))
    o.append(blackbox(220, yt - 20, 380, yb + 20, "two-port"))
    o.append(fk.ctext(300, (yt + yb) / 2 + 20, "Z, Y, h or ABCD", CC, 11))
    o.append(fk.cline(380, yt, 520, yt)); o.append(fk.cline(380, yb, 520, yb))
    o.append(zv(520, yt, yb, "ZL", ORANGE))
    o.append(fk.vec(160, yt, 200, yt, RED, 2, head=8)); o.append(fk.ctext(180, yt - 14, "I1", RED, 13, italic=True))
    o.append(fk.vec(450, yt, 410, yt, RED, 2, head=8)); o.append(fk.ctext(430, yt - 14, "I2", RED, 13, italic=True))
    o.append(fk.ctext(200, (yt + yb) / 2 - 22, "+", CC, 14)); o.append(fk.ctext(200, yb - 16, "−", CC, 14))
    o.append(fk.ctext(196, (yt + yb) / 2 + 2, "V1", BLUE, 13, anchor="end", italic=True))
    o.append(fk.ctext(400, (yt + yb) / 2 - 22, "+", CC, 14)); o.append(fk.ctext(400, yb - 16, "−", CC, 14))
    o.append(fk.ctext(404, (yt + yb) / 2 + 2, "V2", BLUE, 13, anchor="start", italic=True))
    # looking-in arrows
    o.append(fk.vec(170, yb + 40, 240, yb + 40, PURPLE, 1.8, head=8)); o.append(fk.ctext(205, yb + 58, "Zin (looking in at port 1)", PURPLE, 12))
    o.append(fk.vec(430, yb + 40, 360, yb + 40, PURPLE, 1.8, head=8)); o.append(fk.ctext(395, yb + 58, "Zout (looking back from port 2)", PURPLE, 12))
    o.append(fk.ctext(300, 26, "load condition at port 2:  V2 = −I2 · ZL   (I2 is counted INTO the box)", CC, 12))
    write("ec10-terminated", svg(600, 250, "\n".join(o)))


def fig_ideal_xfmr():
    o = []
    yt, yb = 60, 170
    o.append(fk.cline(60, yt, 200, yt)); o.append(fk.cline(60, yb, 200, yb))
    o.append(fk.cline(200, yt, 200, 80)); o.append(fk.coil_v(200, 80, 150, 4)); o.append(fk.cline(200, 150, 200, yb))
    o.append(fk.cline(280, yt, 280, 80))
    o.append(fk.path("M 280 80 " + "".join("a 8.75 8.75 0 0 0 0 17.5 " for _ in range(4))))
    o.append(fk.cline(280, 150, 280, yb))
    # flip the secondary coil to face the primary: draw a mirrored one instead
    o.append(fk.cline(232, 75, 232, 155, CC, 1.6)); o.append(fk.cline(248, 75, 248, 155, CC, 1.6))
    o.append(fk.cline(280, yt, 420, yt)); o.append(fk.cline(280, yb, 420, yb))
    o.append(fk.dot(188, 84, 4)); o.append(fk.dot(304, 84, 4))
    o.append(fk.ctext(240, 36, "n : 1", PURPLE, 14, weight="bold"))
    o.append(term(56, yt)); o.append(term(56, yb)); o.append(term(424, yt)); o.append(term(424, yb))
    o.append(fk.vec(80, yt, 120, yt, RED, 2, head=8)); o.append(fk.ctext(100, yt - 14, "I1", RED, 13, italic=True))
    o.append(fk.vec(400, yt, 360, yt, RED, 2, head=8)); o.append(fk.ctext(380, yt - 14, "I2", RED, 13, italic=True))
    o.append(vmark(56, yt, yb, "V1")); o.append(vmark(424, yt, yb, "V2", side="right"))
    o.append(fk.lines(240, 205, ["V1 = n·V2  and  I1 = −I2 / n   (both currents counted INTO the dots)",
                                 "A = n, B = 0, C = 0, D = 1/n;  AD − BC = 1;  Z and Y do not exist"], 12, gap=18))
    write("ec10-ideal-xfmr", svg(480, 250, "\n".join(o)))


FIGS = {"ec10-box": fig_box,
        "ec10-t-pi": fig_t_pi, "ec10-z-tests": fig_z_tests, "ec10-y-tests": fig_y_tests,
        "ec10-reciprocity": fig_reciprocity, "ec10-tests-map": fig_tests_map,
        "ec10-conn-series": fig_conn_series, "ec10-conn-parallel": fig_conn_parallel,
        "ec10-conn-hybrid": fig_conn_hybrid, "ec10-conn-cascade": fig_conn_cascade,
        "ec10-bridged-t": fig_bridged_t, "ec10-terminated": fig_terminated, "ec10-ideal-xfmr": fig_ideal_xfmr}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
