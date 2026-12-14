"""Figures of GATE EE 1994 (SVG). Run: python3 build_1994.py (writes .svg files next to this script).
Each figure follows the original paper's drawing (GATE solved-paper copy)."""
import math  # noqa: F401
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from svgkit import svg  # noqa: E402
from handkit import (ln, poly, path, dot, odot, coil, label, zig, bumps, gnd, arrowto, box, diode, battery_v,  # noqa: E402,F401
                     battery_h, csrc, vsrc, nmos, opamp, switch, scr, cap_h, cap_v, npn, and_right, or_right)

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d)


def q1_10():
    """R(s) through a gain block 3 to a summing point; the sum goes through 1/s to C(s), fed back (negative, unity)."""
    from bdkit import Diagram
    d = Diagram(440, 120)
    y = 45
    d.text(26, y - 14, "R(s)")
    g = d.block(95, y, "3", w=46)
    d.wire([(14, y), g["l"]])
    s = d.sum(175, y, {"l": "+", "b": "−"})
    d.wire([g["r"], s["l"]])
    p = d.block(270, y, "1/s", w=56)
    d.wire([s["r"], p["l"]])
    d.wire([p["r"], (410, y)])
    d.text(410, y - 14, "C(s)")
    d.dot(355, y)
    d.wire([(355, y), (355, 98), (175, 98), s["b"]])
    save("q-gate1994-1-10", d.svg())


def q1_17():
    """+10 V through 47 k to the base of an npn; collector to +20 V through 10 k; emitter grounded."""
    t, p = npn(170, 120)
    xc = p["c"][0]
    g = [t, odot(40, 120), label(40, 102, "+10 V"), ln(43.5, 120, 70, 120), zig(70, 120, 130, 120), label(100, 102, "47 kΩ"),
         ln(130, 120, *p["b"]), ln(*p["c"], xc, 82), zig(xc, 82, xc, 40), label(xc - 12, 61, "10 kΩ", anchor="end"),
         ln(xc, 40, xc, 24), odot(xc, 20.5), label(xc + 10, 20, "+20 V", anchor="start"),
         ln(*p["e"], xc, 165), gnd(xc, 165)]
    save("q-gate1994-1-17", svg(260, 195, *g))


def q4_1():
    """A source Vs drives 17.32 ohm and j10 ohm in series; V_L marked across the inductor (+ on the left)."""
    xl, xr, yt, yb = 40, 300, 60, 160
    g = [ln(xl, yt, 70, yt), zig(70, yt, 130, yt), label(100, yt + 22, "17.32 Ω"), ln(130, yt, 180, yt),
         bumps(180, yt, 250, n=4), label(215, yt + 22, "j10 Ω"), ln(250, yt, xr, yt), ln(xr, yt, xr, yb),
         ln(xl, yt, xl, yb), ln(xl, yb, 155, yb), vsrc(170, yb), ln(185, yb, xr, yb),
         label(170, yb + 32, "V_s", italic=True),
         ln(180, 22, 180, 40, w=1.1), ln(250, 22, 250, 40, w=1.1), arrowto(215, 32, 182, 32, size=5), arrowto(215, 32, 248, 32, size=5),
         label(215, 18, "V_L", italic=True), label(186, yt - 12, "+", size=12)]
    save("q-gate1994-4-1", svg(340, 205, *g))


def q4_2():
    """400 V 3-phase lines R, Y, B to an unbalanced delta: 100 ohm between R and Y, j50 between R and B, -j50 between
    Y and B."""
    xt, yt, xa, xb, yv, yB = 230, 40, 170, 290, 150, 195
    L = math.hypot(xb - xt, yv - yt)
    ang = -math.degrees(math.atan2(xb - xt, yv - yt))
    cx, cy = (xt + xb) / 2, (yt + yv) / 2
    g = [odot(40, yt), label(28, yt, "R", anchor="end"), ln(43.5, yt, xt, yt), dot(xt, yt),
         odot(40, yv), label(28, yv, "Y", anchor="end"), ln(43.5, yv, xa, yv), dot(xa, yv),
         odot(40, yB), label(28, yB, "B", anchor="end"), ln(43.5, yB, xb, yB), ln(xb, yB, xb, yv), dot(xb, yv),
         label(70, 90, "400 V", anchor="start"), label(70, 108, "3-phase", anchor="start"),
         zig(xt, yt, xa, yv, n=6, amp=6), label(186, 88, "100 Ω", anchor="end"),
         f'<g transform="rotate({ang:.2f} {cx} {cy})">' + ln(cx, cy - L / 2, cx, cy - 30) + coil(cx, cy - 30, cy + 30, turns=4, side=1)
         + ln(cx, cy + 30, cx, cy + L / 2) + "</g>",
         label(276, 88, "j50 Ω", anchor="start"),
         cap_h(xa, xb, yv), label(230, yv - 20, "−j50 Ω")]
    save("q-gate1994-4-2", svg(340, 215, *g))


def q1_1():
    """Left: dc network with resistors ab, bc and a top arc resistor ac, a voltage source ad (+ at a), current sources
    bd and cd. Right: its graph (nodes a, b, c, d)."""
    ya, yd = 50, 170
    xa, xb, xc, xd = 30, 120, 210, 120
    g = [path(f"M {xa} {ya} Q {xb} {ya - 55} {xc} {ya}", w=1.5), zig(100, 23, 140, 23, n=5, amp=5, lead=0.1),
         zig(xa, ya, xb, ya, n=5, amp=5, lead=0.25), zig(xb, ya, xc, ya, n=5, amp=5, lead=0.25),
         dot(xa, ya), dot(xb, ya), dot(xc, ya), label(xa - 10, ya + 4, "a"), label(xb, ya - 10, "b"), label(xc + 10, ya + 4, "c"),
         # voltage source a-d
         ln(xa, ya, xa + 20, ya + 40), f'<circle cx="{xa + 30}" cy="{ya + 60}" r="15" fill="none" stroke="currentColor" stroke-width="1.5"/>',
         label(xa + 30, ya + 56, "+", size=11), label(xa + 30, ya + 72, "−", size=12), ln(xa + 40, ya + 72, xd, yd),
         # current source b-d (arrow up)
         ln(xb, ya, xb, ya + 45), csrc(xb, ya + 60, r=15, up=True), ln(xb, ya + 75, xb, yd),
         # current source c-d
         ln(xc, ya, xc - 20, ya + 40), csrc(xc - 30, ya + 60, r=15, up=True), ln(xc - 40, ya + 72, xd, yd),
         dot(xd, yd), label(xd, yd + 18, "d")]
    o = 280
    g += [path(f"M {o + xa} {ya} Q {o + xb} {ya - 55} {o + xc} {ya}", w=1.5), ln(o + xa, ya, o + xc, ya),
          ln(o + xa, ya, o + xd, yd), ln(o + xb, ya, o + xd, yd), ln(o + xc, ya, o + xd, yd)]
    for x, y, n, dx, dy in [(xa, ya, "a", -10, 4), (xb, ya, "b", 0, -10), (xc, ya, "c", 10, 4), (xd, yd, "d", 0, 18)]:
        g += [dot(o + x, y), label(o + x + dx, y + dy, n)]
    save("q-gate1994-1-1", svg(520, 200, *g))


if __name__ == "__main__":
    q1_10()
    q1_17()
    q4_1()
    q4_2()
