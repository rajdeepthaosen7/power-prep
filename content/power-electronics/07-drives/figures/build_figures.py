"""Concept figures for electric drives.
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


def ctext(x, y, s, color, size=13, anchor="middle", italic=True, weight=None):
    st = ' font-style="italic"' if italic else ""
    wt = f' font-weight="{weight}"' if weight else ""
    if "_" in s and anchor != "start":
        wdt = 0.56 * size * len(re.sub(r"_\{([^}]*)\}|_([A-Za-z0-9]+)", lambda m: m.group(1) or m.group(2), s))
        x, anchor = (x - wdt / 2 if anchor == "middle" else x - wdt), "start"
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"_\{([^}]*)\}|_([A-Za-z0-9]+)", lambda m: f'<tspan baseline-shift="sub" font-size="{size - 3}">{m.group(1) or m.group(2)}</tspan>', s)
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


def im_torque(n, sm=0.2, tm=1.0):
    """Induction motor torque (per unit of peak) at per-unit speed n (1 = synchronous)."""
    sl = 1 - n
    if sl <= 1e-9:
        return 0.0
    return 2 * tm / (sl / sm + sm / sl)


def pe7():
    o = []
    cx, cy = 310, 170
    o.append(vec(cx - 210, cy, cx + 210, cy, "currentColor", 1.4, head=8))
    o.append(vec(cx, cy + 140, cx, cy - 145, "currentColor", 1.4, head=8))
    o.append(ctext(cx + 216, cy + 4, "torque T", "currentColor", 13, anchor="start"))
    o.append(ctext(cx + 8, cy - 142, "speed ω", "currentColor", 13, anchor="start"))
    q = [(cx + 105, cy - 95, "I: forward motoring", "T +, ω +, power +", "hoist raising a load", BLUE),
         (cx - 105, cy - 95, "II: forward braking", "T −, ω +, power −", "train braking forward", RED),
         (cx - 105, cy + 65, "III: reverse motoring", "T −, ω −, power +", "empty hook driven down", BLUE),
         (cx + 105, cy + 65, "IV: reverse braking", "T +, ω −, power −", "hoist lowering a heavy load", RED)]
    for x, y, a, b, c, col in q:
        o.append(ctext(x, y - 8, a, col, 13, italic=False, weight="600"))
        o.append(ctext(x, y + 10, b, col, 12, italic=False))
        o.append(ctext(x, y + 28, c, "currentColor", 12, italic=False))
    o.append(ctext(cx, cy + 168, "motoring: T and ω the same sign (power into the load); braking: opposite signs (power comes back)", "currentColor", 12, italic=False))
    write("pe7-quad", svg(640, 350, "\n".join(o)))


def pe7_loads():
    xs = rng(0.02, 1.0, 200)
    ser = [([(x, 0.55) for x in xs], BLUE, False), ([(x, 0.8 * x) for x in xs], GREEN, False),
           ([(x, 0.9 * x * x) for x in xs], RED, False), ([(x, min(1.15, 0.14 / x)) for x in xs if 0.14 / x <= 1.15], PURPLE, False)]
    g, X, Y = cplot(ser, xmax=1.05, ymin=0, ymax=1.2, w=520, h=300, ox=10, oy=10, xlabel="speed ω", ylabel="load torque", label_origin=True, left=40)
    leg = [("constant: hoist, conveyor", BLUE), ("T = kω: viscous friction", GREEN), ("T = kω²: fan, pump", RED),
           ("T = k/ω: winder, lathe (constant power)", PURPLE)]
    o = [g]
    for i, (t, c) in enumerate(leg):
        o += [f'<line x1="{X(0.42):.1f}" y1="{Y(1.16 - 0.08 * i):.1f}" x2="{X(0.48):.1f}" y2="{Y(1.16 - 0.08 * i):.1f}" stroke="{c}" stroke-width="3"/>',
              ctext(X(0.5), Y(1.16 - 0.08 * i), t, c, 12, anchor="start", italic=False)]
    write("pe7-loads", svg(560, 320, "\n".join(o)))


def pe7_stable():
    """Motor curve falling then rising? Use: (a) falling motor + rising load: stable; (b) rising motor steeper than load: unstable."""
    xs = rng(0.05, 1.0, 200)
    m1 = [(x, 1.0 - 0.6 * x) for x in xs]
    l1 = [(x, 0.15 + 0.7 * x) for x in xs]
    g1, X1, Y1 = cplot([(m1, BLUE, False), (l1, RED, False)], xmax=1.05, ymin=0, ymax=1.1, w=330, h=230, ox=0, oy=20, xlabel="ω", ylabel="T", label_origin=False, left=30)
    x0 = 0.85 / 1.3
    o = [g1, ctext(X1(0.12), Y1(1.0 - 0.6 * 0.12) - 12, "motor T", BLUE, 12, anchor="start", italic=False),
         ctext(X1(0.95), Y1(0.15 + 0.7 * 0.95) - 12, "load T_L", RED, 12, anchor="end", italic=False),
         f'<circle cx="{X1(x0):.1f}" cy="{Y1(1 - 0.6 * x0):.1f}" r="4" fill="{GREEN}"/>',
         vec(X1(x0 + 0.25), Y1(0.18), X1(x0 + 0.05), Y1(0.18), GREEN, 2), vec(X1(x0 - 0.25), Y1(0.18), X1(x0 - 0.05), Y1(0.18), GREEN, 2),
         ctext(X1(x0 + 0.27), Y1(0.08), "T_L > T: slows", "currentColor", 11, anchor="middle", italic=False),
         ctext(X1(x0 - 0.27), Y1(0.08), "T > T_L: speeds up", "currentColor", 11, anchor="middle", italic=False),
         ctext(165, 14, "(a) stable: both arrows point back", "currentColor", 12, italic=False)]
    m2 = [(x, 0.1 + 0.9 * x) for x in xs]
    l2 = [(x, 0.35 + 0.4 * x) for x in xs]
    g2, X2, Y2 = cplot([(m2, BLUE, False), (l2, RED, False)], xmax=1.05, ymin=0, ymax=1.1, w=330, h=230, ox=350, oy=20, xlabel="ω", ylabel="T", label_origin=False, left=30)
    x1 = 0.25 / 0.5
    o += [g2, ctext(X2(0.98), Y2(0.1 + 0.9 * 0.98) + 14, "motor T", BLUE, 12, anchor="end", italic=False),
          ctext(X2(0.08), Y2(0.35 + 0.4 * 0.08) - 26, "load T_L", RED, 12, anchor="start", italic=False),
          f'<circle cx="{X2(x1):.1f}" cy="{Y2(0.1 + 0.9 * x1):.1f}" r="4" fill="{RED}"/>',
          vec(X2(x1 + 0.05), Y2(0.12), X2(x1 + 0.3), Y2(0.12), RED, 2), vec(X2(x1 - 0.05), Y2(0.12), X2(x1 - 0.3), Y2(0.12), RED, 2),
          ctext(X2(x1 + 0.3), Y2(0.03), "T > T_L: runs away", "currentColor", 11, italic=False),
          ctext(X2(x1 - 0.28), Y2(0.03), "T_L > T: stalls", "currentColor", 11, italic=False),
          ctext(515, 14, "(b) unstable: both arrows point away", "currentColor", 12, italic=False)]
    o.append(ctext(340, 268, "stable when dT_L/dω > dT/dω at the crossing", "currentColor", 13, italic=False))
    write("pe7-stable", svg(690, 285, "\n".join(o)))


def pe7_four_cases():
    xs = rng(0.05, 1.0, 120)
    cases = [("A", lambda x: 1.0 - 0.6 * x, lambda x: 0.15 + 0.6 * x, True),
             ("B", lambda x: 0.05 + 0.9 * x, lambda x: 0.3 + 0.4 * x, False),
             ("C", lambda x: 0.95 * (1 - (1 - x) ** 2) + 0.05, lambda x: 0.008 + 1.4 * x, True),
             ("D", lambda x: 1.1 - 1.0 * x, lambda x: 0.8 - 0.4 * x, True)]
    o = []
    for i, (nm, fm, fl, stab) in enumerate(cases):
        ox = 10 + i * 172
        ser = [([(x, fm(x)) for x in xs], BLUE, False), ([(x, fl(x)) for x in xs if -0.05 <= fl(x) <= 1.15], RED, False)]
        g, X, Y = cplot(ser, xmax=1.05, ymin=0, ymax=1.15, w=170, h=170, ox=ox, oy=20, xlabel="ω", ylabel="", label_origin=False, left=18)
        # crossing
        lo, hi = 0.05, 1.0
        for _ in range(60):
            mid = (lo + hi) / 2
            if (fm(lo) - fl(lo)) * (fm(mid) - fl(mid)) <= 0:
                hi = mid
            else:
                lo = mid
        xc = (lo + hi) / 2
        col = GREEN if stab else RED
        o += [g, f'<circle cx="{X(xc):.1f}" cy="{Y(fm(xc)):.1f}" r="4" fill="{col}"/>',
              ctext(X(xc) + 8, Y(fm(xc)) - 12, nm, "currentColor", 13, anchor="start", italic=False, weight="600"),
              ctext(ox + 95, 205, "stable" if stab else "unstable", col, 12, italic=False)]
    o += [ctext(350, 12, "blue: motor torque T_e; red: load torque T_L", "currentColor", 12, italic=False)]
    write("pe7-four-cases", svg(700, 220, "\n".join(o)))


def pe7_im_stable():
    xs = rng(0.0, 1.0, 400)
    mot = [(x, im_torque(x)) for x in xs]
    tl = 0.6
    load = [(x, tl) for x in xs]
    g, X, Y = cplot([(mot, BLUE, False), (load, RED, False)], xmax=1.08, ymin=0, ymax=1.15, w=520, h=290, ox=10, oy=10,
                    xlabel="speed", ylabel="torque", label_origin=True, left=40, xticks=[(1.0, "synchronous")])
    # crossings
    def cross(lo, hi):
        for _ in range(60):
            mid = (lo + hi) / 2
            if (im_torque(lo) - tl) * (im_torque(mid) - tl) <= 0:
                hi = mid
            else:
                lo = mid
        return (lo + hi) / 2
    xu, xs_ = cross(0.0, 0.8), cross(0.8, 0.999)
    o = [g, f'<circle cx="{X(xu):.1f}" cy="{Y(tl):.1f}" r="4.5" fill="{RED}"/>', f'<circle cx="{X(xs_):.1f}" cy="{Y(tl):.1f}" r="4.5" fill="{GREEN}"/>',
         ctext(X(xu), Y(tl) + 16, "U (unstable)", RED, 12, italic=False), ctext(X(xs_) - 6, Y(tl) + 16, "S (stable)", GREEN, 12, anchor="end", italic=False),
         ctext(X(0.8), Y(1.0) - 12, "peak (breakdown) torque", BLUE, 12, italic=False),
         ctext(X(0.02), Y(tl) - 10, "constant load T_L", RED, 12, anchor="start", italic=False),
         ctext(X(0.02), Y(im_torque(0.0)) + 14, "starting torque", BLUE, 12, anchor="start", italic=False),
         ctext(X(0.35), Y(0.15), "rising part: unstable", "currentColor", 12, italic=False),
         ctext(X(0.93), Y(0.15), "falling part:", "currentColor", 12, anchor="end", italic=False),
         ctext(X(0.93), Y(0.07), "stable", "currentColor", 12, anchor="end", italic=False)]
    write("pe7-im-stable", svg(560, 310, "\n".join(o)))


def pe7_base_speed():
    xs = rng(0.0, 2.0, 200)
    T = [(x, 1.0 if x <= 1 else 1 / x) for x in xs]
    P = [(x, x if x <= 1 else 1.0) for x in xs]
    g, X, Y = cplot([(T, BLUE, False), (P, RED, True)], xmax=2.05, ymin=0, ymax=1.3, w=540, h=280, ox=10, oy=10,
                    xlabel="speed", ylabel="", label_origin=True, left=40, xticks=[(1.0, "base speed")])
    o = [g, ctext(X(0.5), Y(1.0) - 12, "torque: constant", BLUE, 12, italic=False),
         ctext(X(1.55), Y(1 / 1.55) - 14, "torque falls as 1/ω", BLUE, 12, italic=False),
         ctext(X(0.55), Y(0.55) + 16, "power rises with ω", RED, 12, anchor="start", italic=False),
         ctext(X(1.5), Y(1.0) - 12, "power: constant", RED, 12, italic=False),
         ctext(X(0.5), Y(1.22), "armature voltage control (full field)", "currentColor", 12, italic=False),
         ctext(X(1.5), Y(1.22), "field weakening (rated V_a)", "currentColor", 12, italic=False),
         f'<line x1="{X(1):.1f}" y1="{Y(1.28):.1f}" x2="{X(1):.1f}" y2="{Y(0):.1f}" stroke="currentColor" stroke-width="1" stroke-dasharray="4 3"/>']
    write("pe7-base-speed", svg(580, 300, "\n".join(o)))


def pe7_ts_lines():
    o = []
    g, X, Y = cplot([], xmax=1.05, ymin=0, ymax=1.15, w=520, h=300, ox=10, oy=10, xlabel="torque T", ylabel="speed ω", label_origin=True, left=40)
    o.append(g)
    for al, col in ((0, BLUE), (30, GREEN), (60, PURPLE), (75, ORANGE)):
        w0 = math.cos(math.radians(al))
        pts = [(t, w0 - 0.18 * t) for t in rng(0.12, 1.0, 60)]
        dcm = [(t, w0 - 0.18 * t + 0.35 * (0.12 - t) ** 2 / 0.0144 * 0.12 * (1 - w0 * 0.3)) for t in rng(0.0, 0.12, 20)]
        o.append('<polyline points="' + " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in pts) + f'" fill="none" stroke="{col}" stroke-width="2.2"/>')
        o.append('<polyline points="' + " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in dcm) + f'" fill="none" stroke="{col}" stroke-width="1.4" stroke-dasharray="5 4"/>')
        o.append(ctext(X(1.0) + 4, Y(w0 - 0.18), f"α = {al}°", col, 12, anchor="start", italic=False))
    o.append(ctext(X(0.55), Y(1.1), "smaller α: higher line; same slope −R_a/(Kφ)²", "currentColor", 12, italic=False))
    o.append(ctext(X(0.02), Y(0.08), "dashed: discontinuous current at light load (speed rises)", "currentColor", 11, anchor="start", italic=False))
    write("pe7-ts-lines", svg(600, 320, "\n".join(o)))


def pe7_1ph_wave():
    al = PI / 3
    xs = rng(0, 2.25, 700)
    def va(x):
        t = x * PI
        tt = (t - al) % PI
        k = math.floor((t - al) / PI)
        base = al + k * PI
        return abs(math.sin(base + tt)) * (1 if math.sin(base + 0.01) >= 0 else 1) if False else (math.sin(t) if (k % 2 == 0) else -math.sin(t))
    vs = [(x, math.sin(PI * x)) for x in xs]
    v = [(x, va(x)) for x in xs if x * PI >= al - 1e-9]
    vavg = 2 / PI * math.cos(al)
    g1, X1, Y1 = cplot([(vs, "currentColor", True), (v, BLUE, False)], xmax=2.3, ymin=-1.1, ymax=1.25, w=600, h=200, ox=10, oy=10,
                       xlabel="ωt", label_origin=False, left=40, xticks=[(1 / 3, "α"), (1, "π"), (4 / 3, "π+α"), (2, "2π")])
    o = [g1, f'<line x1="{X1(1/3):.1f}" y1="{Y1(vavg):.1f}" x2="{X1(2.25):.1f}" y2="{Y1(vavg):.1f}" stroke="{GREEN}" stroke-width="1.4" stroke-dasharray="6 4"/>',
         ctext(X1(2.27), Y1(vavg), "V_a", GREEN, 12, anchor="start"), ctext(X1(0.62), Y1(1.12), "v_a", BLUE, 13),
         ctext(X1(0.98), Y1(-0.55), "π to π+α: T_1, T_2 still on, v_a < 0", "currentColor", 11, anchor="end", italic=False)]
    ia = [(x, 0.55 + 0.06 * math.sin(2 * PI * x - 0.6)) for x in rng(1 / 3, 2.25, 300)]
    g2, X2, Y2 = cplot([(ia, RED, False)], xmax=2.3, ymin=0, ymax=0.8, w=600, h=120, ox=10, oy=215, xlabel="ωt", label_origin=False, left=40,
                       xticks=[(1 / 3, "α"), (1, "π"), (4 / 3, "π+α"), (2, "2π")])
    o += [g2, ctext(X2(0.6), Y2(0.7), "i_a (nearly flat, continuous)", RED, 12, anchor="start", italic=False),
          ctext(320, 350, "T_1 T_2 conduct from α to π + α, then T_3 T_4 take over; average V_a = (2V_m/π) cos α", "currentColor", 12, italic=False)]
    write("pe7-1ph-wave", svg(660, 365, "\n".join(o)))


def pe7_chop_wave():
    D = 0.6
    xs = rng(0, 3.0, 900)
    def va(x):
        return 1.0 if (x % 1) < D else 0.0
    def ia(x):
        f = x % 1
        lo, hi = 0.45, 0.65
        return lo + (hi - lo) * f / D if f < D else hi - (hi - lo) * (f - D) / (1 - D)
    g1, X1, Y1 = cplot([([(x, va(x)) for x in xs], BLUE, False)], xmax=3.1, ymin=0, ymax=1.3, w=600, h=150, ox=10, oy=10, xlabel="t",
                       label_origin=False, left=40, xticks=[(D, ""), (1, "T"), (2, "2T")], yticks=[(1, "")])
    o = [g1, ctext(X1(D), Y1(0) + 13, "t_on", "currentColor", 12, italic=False), ctext(X1(0) - 6, Y1(1), "V_s", "currentColor", 12, anchor="end", italic=False), f'<line x1="{X1(0):.1f}" y1="{Y1(D):.1f}" x2="{X1(3):.1f}" y2="{Y1(D):.1f}" stroke="{GREEN}" stroke-width="1.4" stroke-dasharray="6 4"/>',
         ctext(X1(3.02), Y1(D) - 8, "DV_s", GREEN, 12, anchor="start"), ctext(X1(0.3), Y1(1.17), "v_a", BLUE, 13)]
    g2, X2, Y2 = cplot([([(x, ia(x)) for x in xs], RED, False)], xmax=3.1, ymin=0, ymax=0.8, w=600, h=130, ox=10, oy=165, xlabel="t",
                       label_origin=False, left=40, xticks=[(D, ""), (1, "T"), (2, "2T")])
    o += [g2, ctext(X2(D), Y2(0) + 13, "t_on", "currentColor", 12, italic=False), ctext(X2(1.2), Y2(0.74), "i_a rises while S is on, falls while D free-wheels", RED, 12, anchor="start", italic=False)]
    write("pe7-chop-wave", svg(660, 305, "\n".join(o)))


def pe7_chop_dcm():
    tr, tf = 0.35, 0.3
    E = 0.45
    xs = rng(0, 2.0, 800)
    def va(x):
        f = x % 1
        return 1.0 if f < tr else (0.0 if f < tr + tf else E)
    def ia(x):
        f = x % 1
        if f < tr:
            return 0.6 * f / tr
        if f < tr + tf:
            return 0.6 * (1 - (f - tr) / tf)
        return 0.0
    tk0 = [(tr / 2, "t_r"), (tr + tf / 2, "t_f"), (tr + tf + (1 - tr - tf) / 2, "t_0")]
    tk = [(a, "") for a, _ in tk0]
    g1, X1, Y1 = cplot([([(x, va(x)) for x in xs], BLUE, False)], xmax=2.1, ymin=0, ymax=1.3, w=600, h=150, ox=10, oy=10, xlabel="t",
                       label_origin=False, left=40, yticks=[(1, ""), (E, "E")], xticks=tk)
    o = [g1, ctext(X1(0) - 6, Y1(1), "V_s", "currentColor", 12, anchor="end", italic=False)] + [ctext(X1(a), Y1(0) + 13, t, "currentColor", 12, italic=False) for a, t in tk0] + [ ctext(X1(0.17), Y1(1.17), "v_a", BLUE, 13), ctext(X1(tr + tf / 2), Y1(0.2), "D on: 0", "currentColor", 11, italic=False),
         ctext(X1(tr + tf + 0.17), Y1(E) - 12, "nothing on: E", "currentColor", 11, italic=False)]
    g2, X2, Y2 = cplot([([(x, ia(x)) for x in xs], RED, False)], xmax=2.1, ymin=0, ymax=0.8, w=600, h=130, ox=10, oy=165, xlabel="t",
                       label_origin=False, left=40, xticks=tk)
    o += [ctext(X2(a), Y2(0) + 13, t, "currentColor", 12, italic=False) for a, t in tk0]
    o += [g2, ctext(X2(1.2), Y2(0.72), "i_a reaches zero and stays there for t_0", RED, 12, anchor="start", italic=False)]
    write("pe7-chop-dcm", svg(660, 305, "\n".join(o)))


def pe7_vf_curves():
    o = []
    g, X, Y = cplot([], xmax=1.55, ymin=0, ymax=1.15, w=600, h=300, ox=10, oy=10, xlabel="speed", ylabel="torque", label_origin=True, left=40,
                    xticks=[(0.4, "20 Hz"), (0.7, "35 Hz"), (1.0, "50 Hz"), (1.4, "70 Hz")])
    o.append(g)
    sm = 0.12
    for ns, col, pk in ((0.4, GREEN, 1.0), (0.7, PURPLE, 1.0), (1.0, BLUE, 1.0), (1.4, ORANGE, (1.0 / 1.4) ** 2)):
        pts = []
        for x in rng(0, ns, 300):
            sl = (ns - x) / 1.0  # slip speed in pu of base synchronous speed
            if sl <= 1e-9:
                t = 0.0
            else:
                t = 2 * pk / (sl / sm + sm / sl)
            pts.append((x, t))
        o.append('<polyline points="' + " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in pts) + f'" fill="none" stroke="{col}" stroke-width="2.2"/>')
    o.append(ctext(X(0.55), Y(1.07), "constant V/f: same peak torque, curve shifts", "currentColor", 12, italic=False))
    o.append(ctext(X(1.33), Y(0.62), "above base: V fixed,", ORANGE, 12, anchor="start", italic=False))
    o.append(ctext(X(1.33), Y(0.55), "peak torque falls", ORANGE, 12, anchor="start", italic=False))
    write("pe7-vf-curves", svg(660, 320, "\n".join(o)))


def pe7_stator_v():
    xs = rng(0.0, 1.0, 400)
    sm = 0.3
    ser = []
    for v, col in ((1.0, BLUE), (0.8, PURPLE), (0.6, GREEN)):
        ser.append(([(x, v * v * im_torque(x, sm=sm)) for x in xs], col, False))
    fan = [(x, 0.9 * x * x) for x in xs]
    ser.append((fan, RED, False))
    g, X, Y = cplot(ser, xmax=1.08, ymin=0, ymax=1.15, w=540, h=300, ox=10, oy=10, xlabel="speed", ylabel="torque", label_origin=True, left=40,
                    xticks=[(1.0, "synchronous")])
    o = [g, ctext(X(0.72), Y(1.04), "V = 1.0", BLUE, 12, italic=False), ctext(X(0.70), Y(0.68), "0.8", PURPLE, 12, italic=False),
         ctext(X(0.70), Y(0.40), "0.6", GREEN, 12, italic=False), ctext(X(1.0) + 6, Y(0.9), "fan: T = kN²", RED, 12, anchor="start", italic=False),
         ctext(X(0.02), Y(1.1), "torque falls as V²; synchronous speed stays; the fan settles lower", "currentColor", 12, anchor="start", italic=False)]
    write("pe7-stator-v", svg(580, 320, "\n".join(o)))


def pe7_slip_freq():
    """Torque against slip frequency at constant air-gap flux: one curve for every supply frequency (peak at f_r = 20 Hz)."""
    fp = 20.0

    def t(fr):
        u = fr / fp
        return 2 * u / (1 + u * u)
    pts = [(x, t(x)) for x in rng(0.0, 45.0, 300)]
    line_pts = [(x, 2 * x / fp) for x in rng(0.0, 11.0, 20)]
    g, X, Y = cplot([(pts, BLUE, False), (line_pts, RED, True)], xmax=46, ymin=0, ymax=1.2, w=620, h=290, ox=10, oy=10,
                    xlabel="slip frequency (Hz)", ylabel="torque", label_origin=True, left=40,
                    xticks=[(2, "2"), (4, "4"), (10, "10"), (20, "20"), (30, "30"), (40, "40")])
    o = [g]
    for fr, lab, dx, dy in ((2.0, "rated torque (f_r = 2 Hz)", 30, 12), (4.0, "twice rated (f_r = 4 Hz)", 16, 8)):
        o.append(line(X(fr), Y(0), X(fr), Y(t(fr)), DASH))
        o.append(circle(X(fr), Y(t(fr)), 3.5, f'fill="{GREEN}" stroke="{GREEN}"'))
        o.append(ctext(X(fr) + dx, Y(t(fr)) + dy, lab, GREEN, 12, anchor="start", italic=False))
    o.append(ctext(X(21), Y(1.1), "peak: rotor reactance at f_r equals R_2", BLUE, 12, anchor="start", italic=False))
    o.append(ctext(X(25), Y(0.62), "the same curve at 50 Hz, 25 Hz or 5 Hz,", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(X(25), Y(0.54), "as long as the flux is held constant", "currentColor", 12, anchor="start", italic=False))
    o.append(ctext(X(10), Y(0.40), "dashed: the straight line at small f_r", RED, 12, anchor="start", italic=False))
    write("pe7-slip-freq", svg(680, 310, "\n".join(o)))


def pe7_vf_start():
    """Constant V/f, stator resistance neglected: R2' = 1, X = Xs + Xr' = 3 ohm at 50 Hz (GATE 2008 Q60 numbers)."""
    r2, x50, ns50 = 1.0, 3.0, 1500.0
    def curve(f):
        k = f / 50.0
        ns = ns50 * k
        x = x50 * k
        out = []
        for n in rng(0.0, ns, 300):
            s = (ns - n) / ns
            if s <= 1e-9:
                out.append((n, 0.0))
                continue
            rs = r2 / s
            v = k            # V in per unit of rated
            ws = k           # field speed in per unit
            out.append((n, v * v / ws * rs / (rs * rs + x * x)))
        return out
    tmax = 1.0 / (2 * x50)
    ser = []
    for f, col in ((50.0, BLUE), (33.3, PURPLE), (16.67, GREEN)):
        ser.append(([(a, b / tmax) for a, b in curve(f)], col, False))
    g, X, Y = cplot(ser, xmax=1600, ymin=0, ymax=1.2, w=620, h=300, ox=10, oy=34, xlabel="speed (rpm)", ylabel="torque", label_origin=True,
                    left=40, xticks=[(500, "500"), (1000, "1000"), (1500, "1500")])
    o = [g, line(X(0), Y(1.0), X(1500), Y(1.0), DASH),
         ctext(X(1080), Y(1.08), "50 Hz", BLUE, 12, italic=False), ctext(X(560), Y(1.08), "33.3 Hz", PURPLE, 12, italic=False),
         ctext(X(10), Y(1.15), "16.7 Hz: peak at N = 0", GREEN, 12, anchor="start", italic=False),
         ctext(330, 14, "same peak torque at every frequency; each peak sits 500 rpm below its own synchronous speed", "currentColor",
               12, italic=False)]
    write("pe7-vf-start", svg(660, 345, "\n".join(o)))


FIGS = {"pe7-quad": pe7, "pe7-loads": pe7_loads, "pe7-stable": pe7_stable, "pe7-four-cases": pe7_four_cases,
        "pe7-im-stable": pe7_im_stable, "pe7-base-speed": pe7_base_speed, "pe7-ts-lines": pe7_ts_lines, "pe7-1ph-wave": pe7_1ph_wave,
        "pe7-chop-wave": pe7_chop_wave, "pe7-chop-dcm": pe7_chop_dcm, "pe7-vf-curves": pe7_vf_curves, "pe7-stator-v": pe7_stator_v,
        "pe7-slip-freq": pe7_slip_freq, "pe7-vf-start": pe7_vf_start}


if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
