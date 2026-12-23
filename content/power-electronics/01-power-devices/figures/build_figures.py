"""Concept figures for power devices.
Run: python3 build_figures.py [keys]. Lines and text use currentColor (day and night mode).
"""
import math
import os
import re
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


def subs(s, size):
    """a_b or a_{b c} -> b as a subscript (dy shifts, which every SVG renderer follows)."""
    out, cur, pos, d = [], 0, 0, round(size * 0.3)
    for m in re.finditer(r"_\{([^}]*)\}|_([A-Za-z0-9]+)", s):
        seg = s[pos:m.start()]
        if seg:
            out.append(f'<tspan dy="{-cur}">{seg}</tspan>' if cur else seg)
            cur = 0
        out.append(f'<tspan dy="{d - cur}" font-size="{size - 3}">{m.group(1) or m.group(2)}</tspan>')
        cur = d
        pos = m.end()
    seg = s[pos:]
    if seg:
        out.append(f'<tspan dy="{-cur}">{seg}</tspan>' if cur else seg)
    return "".join(out)


def ctext(x, y, s, color, size=13, anchor="middle", italic=True, weight=None):
    st = ' font-style="italic"' if italic else ""
    wt = f' font-weight="{weight}"' if weight else ""
    if anchor != "start" and "_" in s:
        # some renderers misplace subscripts in centred or right-aligned text: place it from its left end instead
        main = re.sub(r"_\{([^}]*)\}|_([A-Za-z0-9]+)", "", s)
        small = "".join(a or b for a, b in re.findall(r"_\{([^}]*)\}|_([A-Za-z0-9]+)", s))
        wdt = 0.56 * size * len(main) + 0.56 * (size - 3) * len(small)
        x = x - (wdt if anchor == "end" else wdt / 2)
        anchor = "start"
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    # a_b or a_{b c}: b as a subscript
    s = subs(s, size)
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


def cplot(cser, **kw):
    """plot() axes plus coloured series. cser: [(points, colour, dashed?)]"""
    g = plot([], **kw)
    xmin = kw.get("xmin", 0.0); xmax = kw["xmax"]; ymin = kw["ymin"]; ymax = kw["ymax"]
    w = kw.get("w", 240); h = kw.get("h", 130); ox = kw.get("ox", 0); oy = kw.get("oy", 0)
    Lm = kw.get("left", 40); Rm = 26 + 7.5 * len(kw.get("xlabel", "t") or ""); T, B = 18, 26
    pw, ph = w - Lm - Rm, h - T - B
    X = lambda x: ox + Lm + (x - xmin) / (xmax - xmin) * pw
    Y = lambda y: oy + T + (ymax - y) / (ymax - ymin) * ph
    out = [g]
    for pts, col, d in cser:
        p = " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in pts)
        extra = ' stroke-dasharray="5 4" opacity="0.8"' if d else ""
        out.append(f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="{1.3 if d else 2.2}" stroke-linejoin="round"{extra}/>')
    return "\n".join(out), X, Y


def rng(a, b, n=200):
    return [a + (b - a) * i / n for i in range(n + 1)]


PI = math.pi
def pe1():
    g, X, Y = cplot([
        ([(0, 0), (3, 0.35)], BLUE, False), ([(3, 0.35), (0.5, 1.3)], BLUE, True), ([(0.5, 1.3), (0.8, 3.8)], BLUE, False),
        ([(0, 0), (1.5, 0.22)], GREEN, False), ([(1.5, 0.22), (0.5, 1.3)], GREEN, True),
        ([(0, 0), (-3, -0.2), (-3.3, -1.5)], RED, False)],
        xmin=-4, xmax=4, ymin=-1.7, ymax=4, w=560, h=300, ox=20, oy=10, xlabel="anode voltage", ylabel="anode current", label_origin=False)
    o = [g]
    o.append(ctext(X(3) + 6, Y(0.35) - 6, "breakover V_BO (gate open)", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(X(1.6), Y(0) + 18, "with gate current it turns on earlier", GREEN, 12, italic=False))
    o.append(ctext(X(0.5) + 10, Y(1.3), "holding current I_H", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(X(0.85) + 8, Y(3.3), "on state (about 1 to 2 V drop)", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(X(-1.5), Y(-0.2) - 12, "reverse blocking", RED, 12, italic=False))
    o.append(ctext(X(-3.3) + 8, Y(-1.3), "reverse breakdown", RED, 12, anchor="start", italic=False))
    write("pe1-scr", svg(640, 320, "\n".join(o)))



# ---------------------------------------------------------------- device cross-sections (23 Dec 2026)
GREY = "#8a8f98"


def layer(x, y, w, h, kind, lab=None, size=12, lx=None):
    """One doped region. n = blue, p = red; '+' heavy, '-' light doping. lab is written in the middle."""
    col = BLUE if kind.startswith("n") else RED
    op = 0.40 if "+" in kind else (0.10 if "-" in kind else 0.22)
    o = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{col}" fill-opacity="{op}" '
         f'stroke="currentColor" stroke-width="1"/>']
    if lab:
        o.append(ctext(lx if lx is not None else x + w / 2, y + h / 2, lab, "currentColor", size, italic=False))
    return "".join(o)


def metal(x, y, w, h, lab=None, size=12):
    o = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{GREY}" stroke="currentColor" stroke-width="1"/>']
    if lab:
        o.append(ctext(x + w / 2, y + h / 2, lab, "#111", size, italic=False, weight="bold"))
    return "".join(o)


def oxide(x, y, w, h):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="#d0d4da" stroke="currentColor" stroke-width="1"/>'


def brace_v(x, y1, y2, s, color="currentColor", size=12):
    """A square bracket on the right of a region, with a note."""
    return (line(x, y1, x + 6, y1) + line(x + 6, y1, x + 6, y2) + line(x, y2, x + 6, y2)
            + ctext(x + 12, (y1 + y2) / 2, s, color, size, anchor="start", italic=False))


def small_diode_v(x, y1, y2, size=10, color="currentColor"):
    """Diode symbol on a vertical wire, anode at y1 (top), cathode at y2."""
    m = (y1 + y2) / 2
    return (f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{m - size / 2}" stroke="{color}" stroke-width="1.5"/>'
            f'<polygon points="{x - size / 1.6},{m - size / 2} {x + size / 1.6},{m - size / 2} {x},{m + size / 2}" fill="{color}"/>'
            f'<line x1="{x - size / 1.6}" y1="{m + size / 2}" x2="{x + size / 1.6}" y2="{m + size / 2}" stroke="{color}" stroke-width="1.8"/>'
            f'<line x1="{x}" y1="{m + size / 2}" x2="{x}" y2="{y2}" stroke="{color}" stroke-width="1.5"/>')


def diode_layers():
    o = []
    x, w = 70, 170
    o.append(metal(x, 30, w, 14, "anode (A)"))
    o.append(layer(x, 44, w, 26, "p+", "p⁺ (heavily doped)"))
    o.append(layer(x, 70, w, 120, "n-", "n⁻ drift layer"))
    o.append(ctext(x + w / 2, 150, "thick, lightly doped", "currentColor", 12, italic=False))
    o.append(layer(x, 190, w, 26, "n+", "n⁺ (heavily doped)"))
    o.append(metal(x, 216, w, 14, "cathode (K)"))
    o.append(brace_v(x + w + 8, 70, 190, ""))
    o.append(ctext(x + w + 26, 104, "OFF: the depletion layer spreads", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(x + w + 26, 121, "wide into this layer and holds", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(x + w + 26, 138, "the reverse voltage", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(x + w + 26, 162, "ON: holes and electrons flood it,", GREEN, 12, anchor="start", italic=False))
    o.append(ctext(x + w + 26, 179, "so its resistance falls", GREEN, 12, anchor="start", italic=False))
    o.append(ctext(x + w + 26, 196, "(conductivity modulation)", GREEN, 12, anchor="start", italic=False))
    # symbol
    sx = 560
    o.append(ctext(sx, 40, "A", "currentColor", 13, italic=False, weight="bold"))
    o.append(small_diode_v(sx, 52, 208, size=18))
    o.append(ctext(sx, 222, "K", "currentColor", 13, italic=False, weight="bold"))
    write("pe1-diode-layers", svg(620, 250, "\n".join(o)))


def diode_rr():
    ta, tb = 1.0, 0.7
    t0 = 2.0  # current crosses zero here
    IF, IRR = 2.0, 1.2
    sl = IRR / ta  # slope
    te = t0 + ta + tb
    cur = [(0, IF), (t0 - IF / sl, IF), (t0, 0), (t0 + ta, -IRR), (te, -0.12 * IRR), (te + 0.6, 0), (5.8, 0)]
    vol = [(0, 0.15), (t0 + ta, 0.15), (t0 + ta + 0.25, -2.0), (t0 + ta + 0.5, -1.55), (5.8, -1.55)]
    g, X, Y = cplot([(cur, RED, False), (vol, BLUE, True)], xmax=6.0, ymin=-2.6, ymax=2.6, w=620, h=330, ox=10, oy=8,
                    xlabel="t", ylabel="", label_origin=False)
    o = [g]
    pts = [(t0, 0), (t0 + ta, -IRR), (te, -0.12 * IRR), (te + 0.6, 0)]
    p = " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in pts)
    o.append(f'<polygon points="{p}" fill="{RED}" fill-opacity="0.18" stroke="none"/>')
    o.append(ctext(X(t0 + ta * 0.75), Y(-0.38), "Q_RR", RED, 13, italic=False, weight="bold"))
    o.append(ctext(X(0.1), Y(IF) - 12, "forward current I_F", RED, 12, anchor="start", italic=False))
    o.append(ctext(X(1.05), Y(1.45), "falls at a steady di/dt", RED, 12, anchor="start", italic=False))
    o.append(ctext(X(t0 + ta) - 8, Y(-IRR) + 6, "peak reverse current I_RR", RED, 12, anchor="end", italic=False))
    o.append(ctext(X(5.8), Y(-1.55) + 14, "then the full reverse voltage", BLUE, 12, anchor="end", italic=False))
    o.append(ctext(X(0.1), Y(-0.4), "diode voltage stays about 1 V", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(X(0.1), Y(-0.75), "(the diode is still ON)", BLUE, 12, anchor="start", italic=False))
    yb = Y(0.75)
    for a in (t0, t0 + ta, te):
        o.append(line(X(a), yb - 8, X(a), Y(-2.35) + 6, DASH))
    def span(a, b, yy, lab, dy):
        return (vec(X(a) + 2, yy, X(b) - 2, yy, "currentColor", 1.3, head=6) + vec(X(b) - 2, yy, X(a) + 2, yy, "currentColor", 1.3, head=6)
                + ctext(X((a + b) / 2), yy + dy, lab, "currentColor", 13))
    o.append(span(t0, t0 + ta, yb, "t_a", -11))
    o.append(span(t0 + ta, te, yb, "t_b", -11))
    o.append(span(t0, te, Y(-2.35), "t_rr = t_a + t_b", 13))
    o.append(ctext(X(0.1), Y(2.55), "diode current (red, solid) and diode voltage (blue, dashed)", "currentColor", 12, anchor="start", italic=False))
    write("pe1-diode-rr", svg(660, 350, "\n".join(o)))


def scr_layers():
    o = []
    x, w = 90, 150
    ys = [40, 80, 160, 200, 240]
    o.append(metal(x, 26, w, 14, "anode (A)"))
    o.append(layer(x, 40, w, 40, "p+", "p₁"))
    o.append(layer(x, 80, w, 80, "n-", "n₁ (thick, lightly doped)", size=11))
    o.append(layer(x, 160, w, 40, "p", "p₂"))
    o.append(layer(x, 200, w, 40, "n+", "n₂"))
    o.append(metal(x, 240, w, 14, "cathode (K)"))
    # gate on p2
    o.append(metal(x - 34, 172, 34, 14))
    o.append(line(x - 34, 179, x - 60, 179))
    o.append(ctext(x - 66, 179, "G", "currentColor", 13, anchor="end", italic=False, weight="bold"))
    for yy, nm in ((80, "J₁"), (160, "J₂"), (200, "J₃")):
        o.append(line(x + w, yy, x + w + 14, yy, DASH))
        o.append(ctext(x + w + 20, yy, nm, "currentColor", 13, anchor="start", italic=False, weight="bold"))
    tx = 300
    o.append(ctext(tx, 70, "Anode positive, no gate pulse:", "currentColor", 12, anchor="start", italic=False, weight="bold"))
    o.append(ctext(tx, 88, "J₁ and J₃ forward biased,", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(tx, 105, "J₂ reverse biased: forward blocking", RED, 12, anchor="start", italic=False))
    o.append(ctext(tx, 135, "Anode negative:", "currentColor", 12, anchor="start", italic=False, weight="bold"))
    o.append(ctext(tx, 153, "J₁ and J₃ reverse biased: reverse blocking", RED, 12, anchor="start", italic=False))
    o.append(ctext(tx, 183, "Conducting (ON):", "currentColor", 12, anchor="start", italic=False, weight="bold"))
    o.append(ctext(tx, 201, "J₂ flooded with carriers,", GREEN, 12, anchor="start", italic=False))
    o.append(ctext(tx, 218, "all three junctions forward biased", GREEN, 12, anchor="start", italic=False))
    write("pe1-scr-layers", svg(620, 270, "\n".join(o)))


def scr_2t():
    """The four layers cut into two transistors that feed each other."""
    o = []
    # left column: p1 n1 p2 (Q1, pnp)
    x1, x2, w = 80, 210, 110
    o.append(metal(x1, 26, w, 12, "A"))
    o.append(layer(x1, 38, w, 40, "p+", "p₁ (emitter)", size=11))
    o.append(layer(x1, 78, w, 50, "n-", "n₁ (base)", size=11))
    o.append(layer(x1, 128, w, 40, "p", "p₂ (collector)", size=11))
    # right column shifted down: n1 p2 n2 (Q2, npn)
    o.append(layer(x2 + 30, 78, w, 50, "n-", "n₁ (collector)", size=11))
    o.append(layer(x2 + 30, 128, w, 40, "p", "p₂ (base)", size=11))
    o.append(layer(x2 + 30, 168, w, 40, "n+", "n₂ (emitter)", size=11))
    o.append(metal(x2 + 30, 208, w, 12, "K"))
    o.append(line(x1 + w, 103, x2 + 30, 103, DASH))
    o.append(line(x1 + w, 148, x2 + 30, 148, DASH))
    o.append(ctext(x1 + w / 2, 186, "Q₁: p-n-p", BLUE, 13, italic=False, weight="bold"))
    o.append(ctext(x2 + 30 + w / 2, 60, "Q₂: n-p-n", BLUE, 13, italic=False, weight="bold"))
    o.append(metal(x2 + 30 + w, 140, 22, 14))
    o.append(line(x2 + 52 + w, 147, x2 + 70 + w, 147))
    o.append(ctext(x2 + 76 + w, 147, "G", "currentColor", 13, anchor="start", italic=False, weight="bold"))
    tx = 420
    o.append(ctext(tx, 70, "The collector of Q₁ (layer p₂)", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(tx, 87, "is the base of Q₂.", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(tx, 112, "The collector of Q₂ (layer n₁)", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(tx, 129, "is the base of Q₁.", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(tx, 160, "Each one feeds the other:", GREEN, 12, anchor="start", italic=False, weight="bold"))
    o.append(ctext(tx, 177, "positive feedback, so it latches", GREEN, 12, anchor="start", italic=False))
    write("pe1-scr-2t", svg(660, 236, "\n".join(o)))


def bjt_layers():
    o = []
    x, w = 60, 300
    # top: emitter fingers (n+) inside p base, base contacts between
    o.append(layer(x, 60, w, 50, "p", None))
    o.append(ctext(x + 95, 98, "p base (thin)", "currentColor", 12, italic=False))
    for k in range(3):
        ex = x + 20 + k * 100
        o.append(layer(ex, 60, 50, 22, "n+", "n⁺", size=11))
        o.append(metal(ex + 5, 46, 40, 14))
        o.append(metal(ex + 62, 46, 26, 14))
    o.append(ctext(x + 45, 32, "E", "currentColor", 13, italic=False, weight="bold"))
    o.append(ctext(x + 155, 32, "E", "currentColor", 13, italic=False, weight="bold"))
    o.append(ctext(x + 255, 32, "E", "currentColor", 13, italic=False, weight="bold"))
    o.append(ctext(x + 95, 32, "B", "currentColor", 13, italic=False, weight="bold"))
    o.append(ctext(x + 195, 32, "B", "currentColor", 13, italic=False, weight="bold"))
    o.append(ctext(x + 295, 32, "B", "currentColor", 13, italic=False, weight="bold"))
    o.append(layer(x, 110, w, 100, "n-", None))
    o.append(ctext(x + w / 2, 190, "n⁻ collector drift layer (thick)", "currentColor", 12, italic=False))
    o.append(layer(x, 210, w, 26, "n+", "n⁺ substrate"))
    o.append(metal(x, 236, w, 14, "collector (C)"))
    for k in range(3):
        ex = x + 45 + k * 100
        o.append(vec(ex, 86, ex, 168, GREEN, 2.0, head=8))
    tx = x + w + 24
    o.append(ctext(tx, 66, "Emitter: many narrow n⁺ fingers,", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(tx, 83, "with base contacts between them", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(tx, 130, "Electrons (green) go from the emitter", GREEN, 12, anchor="start", italic=False))
    o.append(ctext(tx, 147, "through the thin base, down", GREEN, 12, anchor="start", italic=False))
    o.append(ctext(tx, 164, "to the collector", GREEN, 12, anchor="start", italic=False))
    o.append(ctext(tx, 196, "The thick n⁻ layer holds", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(tx, 213, "the high V_CE when OFF", "currentColor", 12, anchor="start", italic=False))
    write("pe1-bjt-layers", svg(640, 262, "\n".join(o)))


def bjt_curves():
    def ic(v, ib):
        return 2.0 * ib * (1 - math.exp(-v / 0.35)) + 0.04 * ib * v
    ser = []
    for ib in (1, 2, 3, 4):
        ser.append(([(v, ic(v, ib)) for v in rng(0, 10, 120)], "currentColor", False))
    ser.append(([(0, 0.06), (10, 0.06)], "currentColor", False))
    g, X, Y = cplot(ser, xmax=10.5, ymin=0, ymax=10.5, w=600, h=340, ox=10, oy=6, xlabel="", ylabel="", label_origin=True)
    o = [g, ctext(X(10.5) + 22, Y(0), "V_CE", "currentColor", 13, anchor="start"), ctext(X(0) + 8, Y(10.5) - 8, "I_C", "currentColor", 13, anchor="start")]
    # load line from (V_CC, 0) to (0, 9.5)
    o.append(line(X(10), Y(0), X(0), Y(9.5), f'stroke="{ORANGE}" stroke-width="1.8" fill="none"'))
    o.append(ctext(X(5.6), Y(4.95) - 4, "load line", ORANGE, 12, anchor="start", italic=False))
    for ib in (1, 2, 3, 4):
        o.append(ctext(X(10.1), Y(ic(10, ib)), f"I_B{ib}", "currentColor", 11, anchor="start", italic=False))
    # saturation band
    o.append(f'<rect x="{X(0):.1f}" y="{Y(10.2):.1f}" width="{X(0.9) - X(0):.1f}" height="{Y(0) - Y(10.2):.1f}" fill="{GREEN}" fill-opacity="0.12"/>')
    o.append(ctext(X(1.0), Y(0.9), "← saturation region: switch ON", GREEN, 12, anchor="start", italic=False, weight="bold"))
    o.append(f'<circle cx="{X(0.55):.1f}" cy="{Y(8.98):.1f}" r="5" fill="{GREEN}"/>')
    o.append(ctext(X(0.55) + 10, Y(8.98) - 10, "ON point: small V_CE(sat)", GREEN, 12, anchor="start", italic=False))
    o.append(f'<circle cx="{X(10):.1f}" cy="{Y(0):.1f}" r="5" fill="{RED}"/>')
    o.append(ctext(X(9.9), Y(0) + 16, "OFF point (cut-off, I_B = 0): V_CE = V_CC", RED, 12, anchor="end", italic=False))
    o.append(ctext(X(3.4), Y(3.65), "active region (amplifier):", "currentColor", 12, italic=False))
    o.append(ctext(X(3.4), Y(3.1), "I_C = β I_B, both v and i large", "currentColor", 12, italic=False))
    write("pe1-bjt-curves", svg(680, 370, "\n".join(o)))


def darlington():
    with schemdraw.Drawing(show=False) as d:
        d.config(unit=2.4)
        q1 = elm.BjtNpn(circle=True).label("Q₁", loc="right", ofst=0.1)
        d += q1
        q2 = elm.BjtNpn(circle=True).anchor("base").at((q1.emitter[0] + 0.6, q1.emitter[1] - 0.9)).label("Q₂", loc="right", ofst=0.1)
        d += q2
        d += elm.Line().at(q1.emitter).to((q1.emitter[0], q2.base[1])).linewidth(1.5)
        d += elm.Line().at((q1.emitter[0], q2.base[1])).to(q2.base)
        d += elm.Line().at(q1.base).left(1.0)
        d += elm.Dot(open=True).label("B", loc="left")
        top = q2.collector[1] + 1.8
        d += elm.Line().at(q1.collector).to((q1.collector[0], top))
        d += elm.Line().at(q2.collector).to((q2.collector[0], top))
        d += elm.Line().at((q1.collector[0], top)).to((q2.collector[0], top))
        d += elm.Dot().at((q2.collector[0], top))
        d += elm.Line().at((q2.collector[0], top)).up(0.7)
        d += elm.Dot(open=True).label("C", loc="top")
        d += elm.Line().at(q2.emitter).down(0.8)
        d += elm.Dot(open=True).label("E", loc="bottom")
    write("pe1-darlington", drawing_svg(d))


def vertical_mos(igbt):
    """Vertical (DMOS) power MOSFET, or the IGBT (same top, p+ layer at the bottom)."""
    o = []
    x0, x1 = 50, 410
    top, dbot = 100, 236
    o.append(layer(x0, top, x1 - x0, dbot - top, "n-", None))
    o.append(layer(x0, top, 165, 62, "p", None))           # left p body
    o.append(layer(x1 - 165, top, 165, 62, "p", None))     # right p body
    o.append(ctext(x0 + 52, top + 44, "p body", "currentColor", 12, italic=False))
    o.append(ctext(x1 - 52, top + 44, "p body", "currentColor", 12, italic=False))
    o.append(layer(x0 + 105, top, 42, 24, "n+", "n⁺", size=11, lx=x0 + 118))
    o.append(layer(x1 - 147, top, 42, 24, "n+", "n⁺", size=11, lx=x1 - 118))
    # channels: p-body surface between n+ and the drift
    o.append(f'<rect x="{x0 + 147}" y="{top}" width="18" height="6" fill="{GREEN}"/>')
    o.append(f'<rect x="{x1 - 165}" y="{top}" width="18" height="6" fill="{GREEN}"/>')
    # oxide and gate
    o.append(oxide(x0 + 130, top - 10, x1 - x0 - 260, 10))
    o.append(metal(x0 + 136, top - 30, x1 - x0 - 272, 20, "gate (G)"))
    # source / emitter pads
    nm = "emitter (E)" if igbt else "source (S)"
    o.append(metal(x0, top - 14, 122, 14))
    o.append(metal(x1 - 122, top - 14, 122, 14))
    o.append(ctext(x0 + 61, top - 26, nm, "currentColor", 12, italic=False, weight="bold"))
    o.append(ctext(x1 - 61, top - 26, nm, "currentColor", 12, italic=False, weight="bold"))
    o.append(ctext((x0 + x1) / 2, 30, "the two pads are one terminal", "currentColor", 11, italic=False))
    o.append(line((x0 + x1) / 2 - 95, 40, x0 + 61, top - 36, DASH))
    o.append(line((x0 + x1) / 2 + 95, 40, x1 - 61, top - 36, DASH))
    if igbt:
        o.append(layer(x0, dbot, x1 - x0, 14, "n+", "n⁺ buffer", size=10))
        o.append(layer(x0, dbot + 14, x1 - x0, 30, "p+", "p⁺ collector layer (the extra layer)", size=12))
        o.append(metal(x0, dbot + 44, x1 - x0, 14, "collector (C)"))
        o.append(ctext((x0 + x1) / 2, 185, "n⁻ drift layer", "currentColor", 12, italic=False))
    else:
        o.append(layer(x0, dbot, x1 - x0, 30, "n+", "n⁺ substrate"))
        o.append(metal(x0, dbot + 30, x1 - x0, 14, "drain (D)"))
        o.append(ctext((x0 + x1) / 2, 205, "n⁻ drift layer (thick for high voltage)", "currentColor", 12, italic=False))
    # electron path: n+ -> channel -> down through the drift
    cx = (x0 + x1) / 2
    o.append(vec(x0 + 136, top + 12, x0 + 162, top + 12, GREEN, 2, head=7))
    o.append(vec(x1 - 136, top + 12, x1 - 162, top + 12, GREEN, 2, head=7))
    o.append(vec(cx, top + 8, cx, 168, GREEN, 2.2, head=8))
    tx = x1 + 22
    if igbt:
        for hx in (cx - 60, cx + 60):
            o.append(vec(hx, dbot + 12, hx, 150, RED, 2.0, head=8))
        o.append(ctext(tx, 70, "Gate ON: electrons (green) flow", GREEN, 12, anchor="start", italic=False))
        o.append(ctext(tx, 87, "through the channel into the n⁻ layer.", GREEN, 12, anchor="start", italic=False))
        o.append(ctext(tx, 115, "They make the p⁺ layer inject holes", RED, 12, anchor="start", italic=False))
        o.append(ctext(tx, 132, "(red) up into the n⁻ layer:", RED, 12, anchor="start", italic=False))
        o.append(ctext(tx, 149, "conductivity modulation, low drop.", RED, 12, anchor="start", italic=False))
        o.append(ctext(tx, 185, "p⁺ / n⁻ / p body / n⁺ is a hidden", "currentColor", 12, anchor="start", italic=False))
        o.append(ctext(tx, 202, "four-layer thyristor (latch-up).", "currentColor", 12, anchor="start", italic=False))
        write("pe1-igbt-layers", svg(700, 316, "\n".join(o)))
    else:
        # body diode drawn outside, from the p body (source) to the drain
        bx = x1 + 36
        o.append(line(x1 - 20, top + 40, bx, top + 40, DASH))
        o.append(small_diode_v(bx, top + 40, dbot + 37, size=14, color=PURPLE))
        o.append(line(bx, dbot + 37, x1, dbot + 37, DASH))
        o.append(ctext(bx + 14, top + 92, "body diode:", PURPLE, 12, anchor="start", italic=False, weight="bold"))
        o.append(ctext(bx + 14, top + 109, "p body (source side) to", PURPLE, 12, anchor="start", italic=False))
        o.append(ctext(bx + 14, top + 126, "n⁻ drift (drain side)", PURPLE, 12, anchor="start", italic=False))
        o.append(ctext(tx + 20, 56, "Gate positive: electrons gather", GREEN, 12, anchor="start", italic=False))
        o.append(ctext(tx + 20, 73, "at the p-body surface under the", GREEN, 12, anchor="start", italic=False))
        o.append(ctext(tx + 20, 90, "gate (the green channel) and", GREEN, 12, anchor="start", italic=False))
        o.append(ctext(tx + 20, 107, "flow down to the drain", GREEN, 12, anchor="start", italic=False))
        write("pe1-mosfet-layers", svg(680, 300, "\n".join(o)))


def mosfet_layers():
    vertical_mos(False)


def igbt_layers():
    vertical_mos(True)


def mosfet_curves():
    vt, k = 3.0, 0.25

    def idf(v, g):
        ov = g - vt
        return k * (2 * ov * v - v * v) if v < ov else k * ov * ov
    ser = []
    for gv in (5, 6, 7, 8):
        ser.append(([(v, idf(v, gv)) for v in rng(0, 10, 200)], "currentColor", False))
    ser.append(([(0, 0.05), (10, 0.05)], "currentColor", False))
    ser.append(([(v, k * v * v) for v in rng(0, 4.9, 60)], "currentColor", True))
    g, X, Y = cplot(ser, xmax=10.5, ymin=0, ymax=7.8, w=600, h=340, ox=10, oy=6, xlabel="", ylabel="", label_origin=True)
    o = [g, ctext(X(10.5) + 22, Y(0), "V_DS", "currentColor", 13, anchor="start"),
         ctext(X(0) + 8, Y(7.8) - 8, "I_D", "currentColor", 13, anchor="start")]
    for gv in (5, 6, 7, 8):
        o.append(ctext(X(10.1), Y(idf(10, gv)), f"V_GS = {gv} V", "currentColor", 11, anchor="start", italic=False))
    o.append(ctext(X(0.4), Y(7.55), "ohmic (linear) region: switch ON,", GREEN, 12, anchor="start", italic=False, weight="bold"))
    o.append(ctext(X(0.4), Y(7.1), "the channel acts as a resistor R_DS(on)", GREEN, 12, anchor="start", italic=False))
    o.append(ctext(X(7.0), Y(5.35), "saturation (active) region:", "currentColor", 12, italic=False))
    o.append(ctext(X(7.0), Y(4.85), "amplifier, not a switch", "currentColor", 12, italic=False))
    o.append(ctext(X(9.9), Y(0) + 16, "cut-off (V_GS below V_GS(th)): switch OFF", RED, 12, anchor="end", italic=False))
    o.append(ctext(X(3.9), Y(3.1), "boundary", "currentColor", 11, anchor="start", italic=False))
    write("pe1-mosfet-curves", svg(700, 370, "\n".join(o)))


def igbt_curves():
    o = []
    # left: on-state i-v
    g1, X1, Y1 = cplot([([(0, 0), (0.7, 0.0), (1.0, 1.5), (1.6, 5.2), (2.0, 7.2)], RED, False),
                        ([(0, 0), (4.0, 6.0)], BLUE, False)],
                       xmax=4.4, ymin=0, ymax=7.6, w=320, h=260, ox=0, oy=20, xlabel="", ylabel="", label_origin=True)
    o += [g1, ctext(X1(4.4) + 18, Y1(0), "v", "currentColor", 13, anchor="start"), ctext(X1(0) + 8, Y1(7.6) - 8, "i", "currentColor", 13, anchor="start")]
    o.append(ctext(X1(1.95) + 6, Y1(7.0), "IGBT", RED, 12, anchor="start", italic=False, weight="bold"))
    o.append(ctext(X1(0.75), Y1(0) + 16, "0.7 V knee", RED, 12, italic=False))
    o.append(ctext(X1(2.3), Y1(2.6), "high-voltage MOSFET:", BLUE, 12, anchor="start", italic=False, weight="bold"))
    o.append(ctext(X1(2.3), Y1(2.0), "a resistor, slope 1/R_DS(on)", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(X1(0) + 4, 12, "On state at the same high current", "currentColor", 12, anchor="start", italic=False, weight="bold"))
    # right: turn-off current
    ox = 360
    g2, X2, Y2 = cplot([([(0, 5), (1.0, 5), (1.3, 0.0), (4.6, 0.0)], BLUE, False),
                        ([(0, 5), (1.0, 5), (1.35, 1.6)] + [(1.35 + t, 1.6 * math.exp(-t / 0.7)) for t in rng(0, 3.2, 40)], RED, False)],
                       xmax=4.8, ymin=0, ymax=6, w=330, h=260, ox=ox, oy=20, xlabel="", ylabel="", label_origin=False)
    o += [g2, ctext(X2(4.8) + 18, Y2(0), "t", "currentColor", 13, anchor="start"), ctext(X2(0) + 8, Y2(6) - 8, "i", "currentColor", 13, anchor="start")]
    o.append(ctext(X2(0) + 4, 12, "Turn-off current", "currentColor", 12, anchor="start", italic=False, weight="bold"))
    o.append(ctext(X2(1.0), Y2(5) - 12, "gate turned off here", "currentColor", 11, italic=False))
    o.append(line(X2(1.0), Y2(5) - 4, X2(1.0), Y2(0), DASH))
    o.append(ctext(X2(1.35) - 4, Y2(0.3), "MOSFET", BLUE, 12, anchor="end", italic=False, weight="bold"))
    o.append(ctext(X2(1.9), Y2(1.9), "IGBT: tail current", RED, 12, anchor="start", italic=False, weight="bold"))
    o.append(ctext(X2(1.9), Y2(1.35), "(stored holes dying away)", RED, 12, anchor="start", italic=False))
    write("pe1-igbt-curves", svg(720, 290, "\n".join(o)))


def switching_loss():
    V, I = 1.0, 1.0
    t1, t2, t3 = 1.0, 2.0, 3.0
    v = [(0, V), (t2, V), (t3, 0.04), (4.6, 0.04)]
    i = [(0, 0.02), (t1, 0.02), (t2, I), (4.6, I)]
    g, X, Y = cplot([(v, BLUE, False), (i, RED, False)], xmax=4.8, ymin=0, ymax=1.35, w=600, h=230, ox=10, oy=8,
                    xlabel="", ylabel="", label_origin=False)
    o = [g, ctext(X(4.8) + 22, Y(0), "t", "currentColor", 13, anchor="start")]
    o.append(ctext(X(0.1), Y(V) - 12, "v (switch voltage)", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(X(4.5), Y(I) - 12, "i (switch current)", RED, 12, anchor="end", italic=False))
    for a in (t1, t2, t3):
        o.append(line(X(a), Y(1.3), X(a), Y(0) + 70, DASH))
    o.append(ctext(X(1.5), Y(1.25), "i rises, v stays at V", "currentColor", 11, italic=False))
    o.append(ctext(X(2.5), Y(1.25), "v falls, i stays at I", "currentColor", 11, italic=False))
    # power below: a second plot
    p = [(0, 0), (t1, 0), (t2, 1.0), (t3, 0), (4.6, 0)]
    g2, X2, Y2 = cplot([(p, ORANGE, False)], xmax=4.8, ymin=0, ymax=1.3, w=600, h=150, ox=10, oy=225,
                       xlabel="", ylabel="", label_origin=False)
    o.append(g2)
    pts = " ".join(f"{X2(a):.1f},{Y2(b):.1f}" for a, b in p)
    o.append(f'<polygon points="{pts}" fill="{ORANGE}" fill-opacity="0.22" stroke="none"/>')
    o.append(ctext(X2(4.8) + 22, Y2(0), "t", "currentColor", 13, anchor="start"))
    o.append(ctext(X2(2.12), Y2(1.0) - 4, "p = v × i, peak VI", ORANGE, 12, anchor="start", italic=False))
    o.append(ctext(X2(3.2), Y2(0.45), "energy lost = shaded area", ORANGE, 12, anchor="start", italic=False, weight="bold"))
    write("pe1-switching-loss", svg(660, 385, "\n".join(o)))


def gto_layers():
    o = []
    x0, w = 50, 360
    # cathode side on top: n+ fingers with gate metal between them on the p base
    o.append(layer(x0, 70, w, 46, "p", None))
    for k in range(3):
        fx = x0 + 40 + k * 110
        o.append(layer(fx, 70, 60, 22, "n+", "n⁺", size=11))
        o.append(metal(fx + 5, 56, 50, 14))
        o.append(ctext(fx + 30, 44, "K", "currentColor", 13, italic=False, weight="bold"))
    for gx in (x0 + 6, x0 + 112, x0 + 222, x0 + 330):
        o.append(metal(gx, 56, 24, 14))
        o.append(ctext(gx + 12, 44, "G", RED, 13, italic=False, weight="bold"))
    o.append(ctext(x0 + 235, 104, "p base", "currentColor", 12, italic=False))
    o.append(layer(x0, 116, w, 84, "n-", None))
    o.append(ctext(x0 + w / 2, 176, "n⁻ base (thick)", "currentColor", 12, italic=False))
    o.append(layer(x0, 200, w, 28, "p+", None))
    for ax in (x0 + 60, x0 + 170, x0 + 280):
        o.append(layer(ax, 210, 24, 18, "n+", None))
    o.append(ctext(x0 + 30, 214, "p⁺", "currentColor", 11, italic=False))
    o.append(metal(x0, 228, w, 14, "anode (A)"))
    # holes pulled out sideways to the gate during turn-off
    for k in range(3):
        fx = x0 + 40 + k * 110
        o.append(vec(fx + 22, 100, fx - 2, 76, RED, 1.8, head=7))
        o.append(vec(fx + 38, 100, fx + 62, 76, RED, 1.8, head=7))
    tx = x0 + w + 24
    o.append(ctext(tx, 60, "Many narrow cathode fingers (n⁺),", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(tx, 77, "each with gate metal right beside it", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(tx, 108, "Turn-off: a negative gate current", RED, 12, anchor="start", italic=False, weight="bold"))
    o.append(ctext(tx, 125, "pulls holes out of the p base", RED, 12, anchor="start", italic=False))
    o.append(ctext(tx, 142, "sideways to the gate (red arrows)", RED, 12, anchor="start", italic=False))
    o.append(ctext(tx, 190, "n⁺ islands in the anode (anode shorts):", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(tx, 207, "faster turn-off, little reverse blocking", "currentColor", 12, anchor="start", italic=False))
    write("pe1-gto-layers", svg(720, 260, "\n".join(o)))


def gto_turnoff():
    o = []
    ts0, ts1, tf1, tt1 = 1.0, 1.8, 2.2, 3.8
    ia = [(0, 4), (ts1, 4), (tf1, 0.8)] + [(tf1 + u, 0.8 * math.exp(-u / 0.5)) for u in rng(0, tt1 - tf1, 30)] + [(5, 0)]
    g1, X, Y = cplot([(ia, RED, False)], xmax=5.2, ymin=0, ymax=4.8, w=620, h=150, ox=10, oy=6, xlabel="", ylabel="", label_origin=False)
    o += [g1, ctext(X(0) + 8, Y(4.8) - 8, "i_A", RED, 13, anchor="start")]
    va = [(0, 0.1), (tf1 - 0.15, 0.25), (tf1 + 0.2, 4.2), (tf1 + 0.5, 3.2), (5, 3.2)]
    g2, X2, Y2 = cplot([(va, BLUE, False)], xmax=5.2, ymin=0, ymax=4.8, w=620, h=130, ox=10, oy=150, xlabel="", ylabel="", label_origin=False)
    o += [g2, ctext(X2(0) + 8, Y2(4.8) - 8, "v_AK", BLUE, 13, anchor="start")]
    ig = [(0, 0), (ts0, 0), (ts0 + 0.4, -3.6), (tf1, -3.0), (tf1 + 0.4, -0.6), (3.0, -0.3), (5, -0.3)]
    g3, X3, Y3 = cplot([(ig, PURPLE, False)], xmax=5.2, ymin=-4.2, ymax=0.8, w=620, h=140, ox=10, oy=275, xlabel="t", ylabel="", label_origin=False)
    o += [g3, ctext(X3(0) + 8, Y3(0.8) - 8, "i_G", PURPLE, 13, anchor="start")]
    for a in (ts0, ts1, tf1, tt1):
        o.append(line(X(a), 20, X(a), 405, DASH))
    o.append(ctext((X(ts0) + X(ts1)) / 2, 18, "t_s", "currentColor", 13))
    o.append(ctext((X(ts1) + X(tf1)) / 2, 18, "t_f", "currentColor", 13))
    o.append(ctext((X(tf1) + X(tt1)) / 2, 18, "tail t_t", "currentColor", 13))
    o.append(ctext(X(0.08), Y(4) + 14, "anode current I_A", RED, 12, anchor="start", italic=False))
    o.append(ctext(X(2.9), Y(1.4), "tail: stored charge dies away", RED, 12, anchor="start", italic=False))
    o.append(ctext(X2(2.75), Y2(4.2), "voltage spike: the snubber keeps it small", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(X3(2.6), Y3(-1.6), "large negative gate current, peak I_GQ", PURPLE, 12, anchor="start", italic=False))
    write("pe1-gto-turnoff", svg(680, 420, "\n".join(o)))


def triac_layers():
    o = []
    x0, w = 60, 340
    o.append(metal(x0, 30, w, 14, "MT2"))
    o.append(layer(x0, 44, w, 40, "p", None))
    o.append(layer(x0 + w - 130, 44, 130, 22, "n+", "n₄", size=11))
    o.append(ctext(x0 + 60, 64, "p₁", "currentColor", 12, italic=False))
    o.append(layer(x0, 84, w, 70, "n-", None))
    o.append(ctext(x0 + w / 2, 119, "n₁", "currentColor", 12, italic=False))
    o.append(layer(x0, 154, w, 40, "p", None))
    o.append(ctext(x0 + w - 150, 168, "p₂", "currentColor", 12, italic=False))
    o.append(layer(x0, 172, 130, 22, "n+", "n₂", size=11, lx=x0 + 30))
    o.append(layer(x0 + w - 44, 172, 44, 22, "n+", "n₃", size=11))
    o.append(metal(x0, 194, w - 70, 14, "MT1"))
    o.append(metal(x0 + w - 60, 194, 60, 14, "gate"))
    # the two paths
    o.append(vec(x0 + 70, 50, x0 + 70, 188, RED, 2.2, head=8))
    o.append(vec(x0 + 220, 188, x0 + 220, 50, BLUE, 2.2, head=8))
    tx = x0 + w + 24
    o.append(ctext(tx, 66, "MT2 positive (red path):", RED, 12, anchor="start", italic=False, weight="bold"))
    o.append(ctext(tx, 83, "p₁ n₁ p₂ n₂ acts as one SCR", RED, 12, anchor="start", italic=False))
    o.append(ctext(tx, 118, "MT1 positive (blue path):", BLUE, 12, anchor="start", italic=False, weight="bold"))
    o.append(ctext(tx, 135, "p₂ n₁ p₁ n₄ acts as the other SCR", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(tx, 170, "One gate (on p₂ and n₃, next to MT1)", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(tx, 187, "starts either path", "currentColor", 12, anchor="start", italic=False))
    write("pe1-triac-layers", svg(720, 225, "\n".join(o)))


def triac_vi():
    g, X, Y = cplot([
        ([(0, 0), (3, 0.3)], BLUE, False), ([(3, 0.3), (0.5, 1.2)], BLUE, True), ([(0.5, 1.2), (0.8, 3.6)], BLUE, False),
        ([(0, 0), (-3, -0.3)], RED, False), ([(-3, -0.3), (-0.5, -1.2)], RED, True), ([(-0.5, -1.2), (-0.8, -3.6)], RED, False)],
        xmin=-4, xmax=4, ymin=-4, ymax=4, w=600, h=340, ox=20, oy=6, xlabel="", ylabel="", label_origin=False)
    o = [g, ctext(X(4) + 22, Y(0), "v (MT2 to MT1)", "currentColor", 12, anchor="start"), ctext(X(0) + 8, Y(4) - 8, "i", "currentColor", 13, anchor="start")]
    o.append(ctext(X(3) + 6, Y(0.3) - 8, "breakover", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(X(0.85) + 8, Y(3.2), "quadrant I: MT2 positive, ON", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(X(-3) - 6, Y(-0.3) + 10, "breakover", RED, 12, anchor="end", italic=False))
    o.append(ctext(X(-0.85) - 8, Y(-3.2), "quadrant III: MT2 negative, ON", RED, 12, anchor="end", italic=False))
    o.append(ctext(X(1.0), Y(-1.6), "A gate pulse (either polarity)", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(X(1.0), Y(-2.05), "fires it at a low voltage,", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(X(1.0), Y(-2.5), "in either direction", "currentColor", 12, anchor="start", italic=False))
    write("pe1-triac-vi", svg(700, 352, "\n".join(o)))


def triac_modes():
    o = []
    cx, cy, a = 280, 175, 120
    o.append(vec(cx - a - 20, cy, cx + a + 24, cy, "currentColor", 1.3))
    o.append(vec(cx, cy + a + 20, cx, cy - a - 24, "currentColor", 1.3))
    o.append(ctext(cx + a + 30, cy, "gate current I_G", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(cx + 8, cy - a - 30, "MT2 voltage (with respect to MT1)", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(cx + a + 16, cy + 14, "+", "currentColor", 14, italic=False))
    o.append(ctext(cx - a - 16, cy + 14, "−", "currentColor", 14, italic=False))
    o.append(ctext(cx - 12, cy - a - 10, "+", "currentColor", 14, italic=False))
    o.append(ctext(cx - 12, cy + a + 10, "−", "currentColor", 14, italic=False))
    boxes = [
        (cx + 10, cy - 100, "I+  (MT2 +, gate +)", "most sensitive", GREEN),
        (cx - 210, cy - 100, "I−  (MT2 +, gate −)", "less sensitive", ORANGE),
        (cx - 210, cy + 20, "III−  (MT2 −, gate −)", "less sensitive", ORANGE),
        (cx + 10, cy + 20, "III+  (MT2 −, gate +)", "least sensitive: avoid", RED),
    ]
    for bx, by, t1, t2, col in boxes:
        o.append(f'<rect x="{bx}" y="{by}" width="200" height="72" rx="8" fill="{col}" fill-opacity="0.12" stroke="{col}" stroke-width="1.4"/>')
        o.append(ctext(bx + 100, by + 26, t1, "currentColor", 13, italic=False, weight="bold"))
        o.append(ctext(bx + 100, by + 48, t2, col, 12, italic=False))
    write("pe1-triac-modes", svg(580, 340, "\n".join(o)))


def diac():
    o = []
    # left: structure, three layers with no gate
    x0 = 40
    o.append(metal(x0, 40, 120, 14, "T1"))
    o.append(layer(x0, 54, 120, 40, "p", "p"))
    o.append(layer(x0, 94, 120, 40, "n", "n (no terminal)", size=11))
    o.append(layer(x0, 134, 120, 40, "p", "p"))
    o.append(metal(x0, 174, 120, 14, "T2"))
    o.append(ctext(x0 + 60, 214, "two terminals, no gate,", "currentColor", 12, italic=False))
    o.append(ctext(x0 + 60, 231, "same both ways", "currentColor", 12, italic=False))
    # right: V-I
    vb = 3.0
    rgt = [(0, 0), (vb, 0.25), (2.2, 1.2), (2.35, 3.6)]
    lft = [(-a, -b) for a, b in rgt]
    g, X, Y = cplot([(rgt, BLUE, False), (lft, BLUE, False)], xmin=-4, xmax=4, ymin=-4, ymax=4, w=450, h=270, ox=200, oy=6,
                    xlabel="", ylabel="", label_origin=False)
    o += [g, ctext(X(4) + 20, Y(0), "v", "currentColor", 13, anchor="start"), ctext(X(0) + 8, Y(4) - 8, "i", "currentColor", 13, anchor="start")]
    o.append(ctext(X(vb) - 20, Y(0) + 18, "+V_BO (about 30 V)", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(X(-vb) - 4, Y(-0.25) - 14, "−V_BO", BLUE, 12, anchor="end", italic=False))
    o.append(ctext(X(2.5) + 6, Y(2.0), "voltage drops back", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(X(2.5) + 6, Y(1.55), "as current rises", BLUE, 12, anchor="start", italic=False))
    write("pe1-diac", svg(720, 285, "\n".join(o)))


def triac_sym(x, y1, y2, gate_dir=1):
    """TRIAC on a vertical wire from y1 to y2; returns (svg, gate end point)."""
    m = (y1 + y2) / 2
    h, wd = 14, 12
    o = [line(x, y1, x, m - h), line(x, m + h, x, y2),
         line(x - 2 * wd, m - h, x + 2 * wd, m - h), line(x - 2 * wd, m + h, x + 2 * wd, m + h),
         f'<polygon points="{x - 2 * wd},{m - h} {x},{m - h} {x - wd},{m + h}" fill="none" stroke="currentColor" stroke-width="1.6"/>',
         f'<polygon points="{x},{m + h} {x + 2 * wd},{m + h} {x + wd},{m - h}" fill="none" stroke="currentColor" stroke-width="1.6"/>']
    gx, gy = x + 2 * wd * gate_dir, m + h + 16
    o.append(line(x + wd * gate_dir, m + h, gx, gy))
    return "".join(o), (gx, gy)


def diac_sym(x1, x2, y):
    """DIAC on a horizontal wire from x1 to x2."""
    m = (x1 + x2) / 2
    h, wd = 12, 11
    return "".join([line(x1, y, m - h, y), line(m + h, y, x2, y),
                    line(m - h, y - 2 * wd, m - h, y + 2 * wd), line(m + h, y - 2 * wd, m + h, y + 2 * wd),
                    f'<polygon points="{m - h},{y - 2 * wd} {m - h},{y} {m + h},{y - wd}" fill="none" stroke="currentColor" stroke-width="1.6"/>',
                    f'<polygon points="{m + h},{y} {m + h},{y + 2 * wd} {m - h},{y + wd}" fill="none" stroke="currentColor" stroke-width="1.6"/>'])


def zig_v(x, y1, y2, n=6, amp=7):
    pts = [(x, y1), (x, y1 + 8)]
    L = (y2 - y1 - 16)
    for i in range(1, 2 * n):
        pts.append((x + (amp if i % 2 else -amp), y1 + 8 + L * i / (2 * n)))
    pts += [(x, y2 - 8), (x, y2)]
    return '<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '" fill="none" stroke="currentColor" stroke-width="1.6"/>'


def cap_vert(x, y1, y2, gap=7, wd=16):
    m = (y1 + y2) / 2
    return "".join([line(x, y1, x, m - gap), line(x, m + gap, x, y2),
                    line(x - wd, m - gap, x + wd, m - gap, 'stroke="currentColor" stroke-width="2.2"'),
                    line(x - wd, m + gap, x + wd, m + gap, 'stroke="currentColor" stroke-width="2.2"')])


def ac_source(x, y, r=22):
    return (circle(x, y, r) + f'<path d="M{x - 12},{y} q6,-12 12,0 t12,0" fill="none" stroke="currentColor" stroke-width="1.6"/>')


def dot_(x, y):
    return f'<circle cx="{x}" cy="{y}" r="3.2" fill="currentColor"/>'


def dimmer():
    o = []
    xs, xt, xr, yt, yb = 60, 260, 430, 40, 250
    o.append(line(xs, yt, xs, 123) + ac_source(xs, 145) + line(xs, 167, xs, yb))
    o.append(ctext(xs + 30, 145, "ac supply", "currentColor", 12, anchor="start", italic=False))
    o.append(line(xs, yt, 136, yt) + circle(150, yt, 14) + line(140, yt - 10, 160, yt + 10) + line(140, yt + 10, 160, yt - 10) + line(164, yt, xr, yt))
    o.append(ctext(150, yt - 24, "lamp (load)", "currentColor", 12, italic=False))
    t, (gx, gy) = triac_sym(xt, yt, yb)
    o.append(t + dot_(xt, yt) + dot_(xt, yb))
    o.append(ctext(xt - 32, 145, "TRIAC", "currentColor", 12, anchor="end", italic=False, weight="bold"))
    o.append(ctext(xt - 32, 105, "MT2", "currentColor", 11, anchor="end", italic=False))
    o.append(ctext(xt - 32, 190, "MT1", "currentColor", 11, anchor="end", italic=False))
    yn = 175
    o.append(zig_v(xr, yt, yn) + vec(xr - 22, 125, xr + 22, 90, "currentColor", 1.3, head=7))
    o.append(ctext(xr + 26, 108, "R (the knob)", "currentColor", 12, anchor="start", italic=False))
    o.append(cap_vert(xr, yn, yb) + dot_(xr, yn))
    o.append(ctext(xr + 24, (yn + yb) / 2, "C", "currentColor", 13, anchor="start", italic=False))
    o.append(line(xs, yb, xr, yb))
    o.append(line(gx, gy, gx, yn) + line(gx, yn, 320, yn) + diac_sym(320, 400, yn) + line(400, yn, xr, yn))
    o.append(ctext(360, yn + 34, "DIAC", "currentColor", 12, italic=False, weight="bold"))
    o.append(ctext(gx + 6, gy - 4, "G", "currentColor", 11, anchor="start", italic=False))
    write("pe1-dimmer", svg(560, 275, "\n".join(o)))


def ujt():
    """UJT: the n-type bar with a p emitter, and its equivalent circuit."""
    o = []
    bx, bw, ytop, ybot = 90, 50, 40, 250
    o.append(metal(bx, ytop - 14, bw, 14, "B2"))
    o.append(layer(bx, ytop, bw, ybot - ytop, "n-", None))
    o.append(ctext(bx + bw / 2, 200, "n", "currentColor", 13, italic=False))
    o.append(metal(bx, ybot, bw, 14, "B1"))
    o.append(layer(bx - 18, 92, 22, 30, "p+", "p", size=11))
    o.append(line(bx - 18, 107, bx - 46, 107))
    o.append(ctext(bx - 52, 107, "E", "currentColor", 13, anchor="end", italic=False, weight="bold"))
    o.append(ctext(bx + bw / 2, 300, "lightly doped n bar,", "currentColor", 12, italic=False))
    o.append(ctext(bx + bw / 2, 317, "p emitter nearer B2", "currentColor", 12, italic=False))
    # equivalent circuit
    ex = 400
    o.append(ctext(ex, 22, "B2", "currentColor", 13, italic=False, weight="bold"))
    o.append(line(ex, 32, ex, 50) + zig_v(ex, 50, 130))
    o.append(ctext(ex + 16, 90, "r_B2 (fixed)", "currentColor", 12, anchor="start", italic=False))
    o.append(dot_(ex, 140) + line(ex, 130, ex, 150))
    o.append(zig_v(ex, 150, 240) + vec(ex - 20, 222, ex + 20, 168, "currentColor", 1.3, head=7))
    o.append(ctext(ex + 22, 196, "r_B1 (falls when", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(ex + 22, 213, "holes flood it)", "currentColor", 12, anchor="start", italic=False))
    o.append(line(ex, 240, ex, 262))
    o.append(ctext(ex, 276, "B1", "currentColor", 13, italic=False, weight="bold"))
    # emitter diode from E to the node
    o.append(line(270, 140, 345, 140))
    o.append(f'<polygon points="345,130 345,150 365,140" fill="currentColor"/>' + line(365, 128, 365, 152, 'stroke="currentColor" stroke-width="2"') + line(365, 140, ex, 140))
    o.append(ctext(264, 140, "E", "currentColor", 13, anchor="end", italic=False, weight="bold"))
    o.append(ctext(ex - 8, 162, "node at ηV_BB", BLUE, 12, anchor="end", italic=False))
    o.append(ctext(400, 304, "η = r_B1 / (r_B1 + r_B2), about 0.5 to 0.8", "currentColor", 12, italic=False))
    write("pe1-ujt", svg(560, 330, "\n".join(o)))


def ujt_vi():
    vp, ip, vv, iv = 6.0, 0.6, 2.0, 5.0
    cur = [(0.0, 0.05), (vp, ip)] + [(vp - (vp - vv) * u, ip + (iv - ip) * u ** 0.8) for u in rng(0, 1, 30)] + [(vv + 0.4, 9.5)]
    pts = [(i, v) for v, i in cur]  # plot V_E (vertical) against I_E (horizontal)
    g, X, Y = cplot([(pts, BLUE, False)], xmax=10, ymin=0, ymax=7.5, w=560, h=300, ox=10, oy=6, xlabel="", ylabel="", label_origin=True)
    o = [g, ctext(X(10) + 22, Y(0), "I_E", "currentColor", 13, anchor="start"), ctext(X(0) + 8, Y(7.5) - 8, "V_E", "currentColor", 13, anchor="start")]
    o.append(f'<circle cx="{X(ip):.1f}" cy="{Y(vp):.1f}" r="4.5" fill="{RED}"/>')
    o.append(ctext(X(ip) + 10, Y(vp) - 12, "peak point (I_P, V_P): it fires here", RED, 12, anchor="start", italic=False))
    o.append(f'<circle cx="{X(iv):.1f}" cy="{Y(vv):.1f}" r="4.5" fill="{GREEN}"/>')
    o.append(ctext(X(iv) + 8, Y(vv) + 16, "valley point (I_V, V_V)", GREEN, 12, anchor="start", italic=False))
    o.append(ctext(X(4.3), Y(5.0), "negative resistance:", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(X(4.3), Y(4.5), "more current, less voltage", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(X(7.2), Y(2.9), "saturation", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(X(0.55), Y(3.0), "← cut-off: the emitter diode", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(X(0.55) + 16, Y(2.55), "is reverse biased", "currentColor", 12, anchor="start", italic=False))
    o.append(line(X(0), Y(vp), X(ip), Y(vp), DASH))
    write("pe1-ujt-vi", svg(640, 320, "\n".join(o)))


def ujt_osc():
    o = []
    # circuit (left)
    xl, xr, yt, yb = 50, 250, 40, 250
    o.append(line(xl, yt, xr, yt) + line(xl, yb, xr, yb))
    o.append(line(xl, yt, xl, 128) + line(xl - 14, 128, xl + 14, 128, 'stroke="currentColor" stroke-width="2.2"')
             + line(xl - 8, 138, xl + 8, 138, 'stroke="currentColor" stroke-width="2.2"') + line(xl, 138, xl, yb))
    o.append(ctext(xl - 18, 122, "+", "currentColor", 13, italic=False))
    o.append(ctext(xl + 18, 133, "V_BB", "currentColor", 12, anchor="start", italic=False))
    xc = 130
    o.append(zig_v(xc, yt, 130) + ctext(xc - 14, 85, "R", "currentColor", 13, anchor="end", italic=False))
    o.append(dot_(xc, 150) + line(xc, 130, xc, 150) + cap_vert(xc, 150, yb) + ctext(xc - 22, 200, "C", "currentColor", 13, anchor="end", italic=False))
    o.append(ctext(xc - 14, 150, "v_C", BLUE, 12, anchor="end"))
    xu = 210
    o.append(zig_v(xr, yt, 100, n=4) + ctext(xr + 12, 70, "R2", "currentColor", 12, anchor="start", italic=False))
    # UJT symbol: a bar with an angled emitter arrow
    o.append(circle(xu + 22, 140, 26))
    o.append(line(xu + 30, 118, xu + 30, 162, 'stroke="currentColor" stroke-width="3"'))
    o.append(line(xr, 100, xr, 112) + line(xr, 112, xu + 30, 122))
    o.append(line(xu + 30, 158, xr, 168) + line(xr, 168, xr, 180))
    o.append(line(xc, 150, xu + 2, 150) + vec(xu + 2, 150, xu + 29, 140, "currentColor", 1.6, head=8))
    o.append(ctext(xu + 2, 166, "E", "currentColor", 11, italic=False))
    o.append(ctext(xr + 6, 112, "B2", "currentColor", 11, anchor="start", italic=False))
    o.append(ctext(xr + 6, 172, "B1", "currentColor", 11, anchor="start", italic=False))
    o.append(zig_v(xr, 180, yb, n=3) + ctext(xr + 12, 214, "R1", "currentColor", 12, anchor="start", italic=False))
    o.append(dot_(xr, 190) + line(xr, 190, xr + 50, 190) + ctext(xr + 54, 190, "to SCR gate", RED, 12, anchor="start", italic=False))
    # waveforms (right)
    tau = 1.0
    vb, vp, vv = 10.0, 6.3, 1.5
    tch = -tau * math.log((vb - vp) / (vb - vv))
    seg = []
    t0 = 0.0
    seg += [(u, vb * (1 - math.exp(-u / tau))) for u in rng(0, -tau * math.log((vb - vp) / vb), 40)]
    t0 = seg[-1][0]
    for k in range(3):
        seg.append((t0 + 0.04, vv))
        t0 += 0.04
        seg += [(t0 + u, vb - (vb - vv) * math.exp(-u / tau)) for u in rng(0, tch, 40)]
        t0 = seg[-1][0]
    seg = [p for p in seg if p[0] <= 4.6]
    g, X, Y = cplot([(seg, BLUE, False)], xmax=4.8, ymin=0, ymax=8, w=380, h=150, ox=380, oy=10, xlabel="", ylabel="", label_origin=False)
    o += [g, ctext(X(0) + 8, Y(8) - 8, "v_C", BLUE, 13, anchor="start"), ctext(X(4.8) + 18, Y(0), "t", "currentColor", 13, anchor="start")]
    o.append(line(X(0), Y(vp), X(4.6), Y(vp), DASH) + ctext(X(4.6) + 4, Y(vp), "V_P", "currentColor", 11, anchor="start"))
    o.append(line(X(0), Y(vv), X(4.6), Y(vv), DASH) + ctext(X(4.6) + 4, Y(vv), "V_V", "currentColor", 11, anchor="start"))
    fires = [p[0] for p in seg if abs(p[1] - vv) < 1e-9]
    pul = [(0, 0)]
    for f in fires:
        pul += [(f - 0.04, 0), (f - 0.04, 5), (f + 0.06, 0.4), (f + 0.14, 0)]
    pul.append((4.6, 0))
    g2, X2, Y2 = cplot([(pul, RED, False)], xmax=4.8, ymin=0, ymax=6, w=380, h=110, ox=380, oy=160, xlabel="", ylabel="", label_origin=False)
    o += [g2, ctext(X2(0) + 8, Y2(6) - 8, "v_R1", RED, 13, anchor="start"), ctext(X2(4.8) + 18, Y2(0), "t", "currentColor", 13, anchor="start")]
    o.append(ctext(X2(0.15), 292, "C charges through R; at V_P the UJT fires and C", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(X2(0.15), 309, "dumps its charge through R1: a sharp gate pulse", "currentColor", 12, anchor="start", italic=False))
    write("pe1-ujt-osc", svg(800, 325, "\n".join(o)))


def device_map():
    """Where each device sits: power rating against switching frequency (log scales, rough)."""
    o = []
    x0, y0, W, H = 90, 290, 520, 250
    fx = lambda d: x0 + (d - 1) / 5 * W      # 10^1 .. 10^6 Hz
    py = lambda d: y0 - (d - 2) / 7 * H      # 10^2 .. 10^9 VA
    o.append(vec(x0, y0, x0 + W + 20, y0, "currentColor", 1.3) + vec(x0, y0, x0, y0 - H - 20, "currentColor", 1.3))
    for d, lab in ((1, "10 Hz"), (2, "100 Hz"), (3, "1 kHz"), (4, "10 kHz"), (5, "100 kHz"), (6, "1 MHz")):
        o.append(line(fx(d), y0, fx(d), y0 + 5) + ctext(fx(d), y0 + 17, lab, "currentColor", 11, italic=False))
    for d, lab in ((3, "1 kVA"), (6, "1 MVA"), (9, "1 GVA")):
        o.append(line(x0 - 5, py(d), x0, py(d)) + ctext(x0 - 8, py(d), lab, "currentColor", 11, anchor="end", italic=False))
    o.append(ctext(x0 + W / 2, y0 + 38, "switching frequency (log scale)", "currentColor", 12, italic=False))
    o.append(ctext(x0 + 6, y0 - H - 22, "power the device can handle (log scale)", "currentColor", 12, anchor="start", italic=False))
    regions = [
        (1.2, 3.1, 5.5, 8.9, PURPLE, "SCR (thyristor)", "kV and kA, mains frequency"),
        (1.9, 3.6, 5.0, 7.6, RED, "GTO", ""),
        (2.6, 4.75, 3.2, 6.9, ORANGE, "IGBT", "motor drives, UPS, inverters"),
        (3.9, 6.0, 2.0, 4.6, BLUE, "MOSFET", "SMPS, chargers"),
    ]
    for a, b, c, d, col, t1, t2 in regions:
        o.append(f'<rect x="{fx(a):.1f}" y="{py(d):.1f}" width="{fx(b) - fx(a):.1f}" height="{py(c) - py(d):.1f}" rx="14" '
                 f'fill="{col}" fill-opacity="0.13" stroke="{col}" stroke-width="1.5"/>')
    o.append(ctext(fx(1.3), py(8.55), "SCR (thyristor)", PURPLE, 13, anchor="start", italic=False, weight="bold"))
    o.append(ctext(fx(1.3), py(8.15), "kV and kA, 50 Hz", PURPLE, 11, anchor="start", italic=False))
    o.append(ctext(fx(3.5), py(7.3), "GTO", RED, 13, anchor="end", italic=False, weight="bold"))
    o.append(ctext(fx(4.65), py(6.55), "IGBT", ORANGE, 13, anchor="end", italic=False, weight="bold"))
    o.append(ctext(fx(4.65), py(6.15), "drives, UPS", ORANGE, 11, anchor="end", italic=False))
    o.append(ctext(fx(5.9), py(4.25), "MOSFET", BLUE, 13, anchor="end", italic=False, weight="bold"))
    o.append(ctext(fx(5.9), py(3.85), "SMPS, chargers", BLUE, 11, anchor="end", italic=False))
    write("pe1-device-map", svg(660, 345, "\n".join(o)))


FIGS = {"pe1-scr": pe1, "pe1-diode-layers": diode_layers, "pe1-diode-rr": diode_rr, "pe1-scr-layers": scr_layers,
        "pe1-scr-2t": scr_2t, "pe1-bjt-layers": bjt_layers,
        "pe1-bjt-curves": bjt_curves, "pe1-darlington": darlington,
        "pe1-mosfet-layers": mosfet_layers, "pe1-igbt-layers": igbt_layers, "pe1-mosfet-curves": mosfet_curves,
        "pe1-igbt-curves": igbt_curves, "pe1-switching-loss": switching_loss,
        "pe1-gto-layers": gto_layers, "pe1-gto-turnoff": gto_turnoff, "pe1-triac-layers": triac_layers, "pe1-triac-vi": triac_vi,
        "pe1-triac-modes": triac_modes, "pe1-diac": diac, "pe1-dimmer": dimmer,
        "pe1-ujt": ujt, "pe1-ujt-vi": ujt_vi, "pe1-ujt-osc": ujt_osc, "pe1-device-map": device_map}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
