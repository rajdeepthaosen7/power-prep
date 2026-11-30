"""Figures of Measurements Ch 1 (schemdraw + svgkit). Run: python3 build_figures.py
Each question figure follows the original paper's drawing."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import drawing_svg, plot, svg  # noqa: E402

import schemdraw  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))


def write(name, content):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(content)


def save(name, d):
    write(name, drawing_svg(d))


def D():
    return schemdraw.Drawing(show=False, unit=2.6)


def gate2012_q12():
    """Ramp 0 -> 10 V in 0-10 ms, -5 V for 10-12 ms, +5 V for 12-20 ms."""
    pts = [(0, 0), (10, 10), (10, -5), (12, -5), (12, 5), (20, 5), (20, 0)]
    g = plot([pts], xmax=23, ymin=-7, ymax=12, w=360, h=180, xlabel="t (ms)", ylabel="v(t)",
             xticks=[(10, "10"), (12, "12"), (20, "20")], yticks=[(10, "10 V"), (5, "5 V"), (-5, "−5 V")],
             guides=[((0, 10), (10, 10)), ((0, 5), (12, 5)), ((0, -5), (10, -5))], left=46, xtick_y=-6.2)
    write("q-gate2012-q12", svg(360, 180, g))


def gate2014_s2_q19():
    """Saw-tooth: 0 -> 100 V in 20 ms, falls to 0, repeats."""
    pts = [(0, 0), (20, 100), (20, 0), (40, 100), (40, 0)]
    g = plot([pts], xmax=46, ymin=-10, ymax=115, w=280, h=150, xlabel="t (ms)", ylabel="v",
             xticks=[(20, "20"), (40, "40")], yticks=[(100, "100 V")], guides=[((0, 100), (20, 100))], left=50)
    write("q-gate2014-s2-q19", svg(280, 150, g))


def gate2013_q14():
    d = D()
    d += (src := elm.SourceSin().up())
    d += elm.Label().at((src.center[0] - 0.7, src.center[1])).label("14.14 sin(314t) V", halign="right")
    d += elm.Resistor().right().label("1 kΩ", loc="top")
    d += (top := elm.Dot())
    d += elm.Diode().down().toy(src.start).label("ideal", loc="bottom")
    d += elm.Line().left().tox(src.start)
    d += elm.Line().at(top.center).right().length(2.4)
    d += (r := elm.Resistor().down().toy(src.start).label("100 kΩ", loc="bottom"))
    d += elm.Line().left().tox(top.center)
    d += elm.Line().at(r.start).right().length(2.4)
    d += (m := elm.MeterV().down().toy(src.start))
    d += elm.Label().at((m.center[0] + 0.55, m.start[1] - 0.35)).label("−")
    d += elm.Label().at((m.center[0] + 0.55, m.end[1] + 0.35)).label("+")
    d += elm.Label().at((m.center[0] + 0.75, m.center[1])).label("PMMC", halign="left")
    d += elm.Line().left().tox(r.start)
    d += elm.Ground().at((top.center[0], src.start[1]))
    save("q-gate2013-q14", d)


def wheatstone(name, arms, source="V"):
    """Diamond bridge. arms = (top-left, top-right, bottom-left, bottom-right)."""
    d = D()
    d += (a := elm.Resistor().theta(45).label(arms[0], loc="top"))      # left node -> top node
    d += (b := elm.Resistor().theta(-45).label(arms[1], loc="top"))     # top node -> right node
    d += (c := elm.Resistor().at(a.start).theta(-45).label(arms[2], loc="bottom"))  # left -> bottom node
    d += elm.Resistor().endpoints(c.end, b.end).label(arms[3], loc="bottom")
    d += elm.MeterA().endpoints(a.end, c.end).label("G", loc="bottom")
    d += elm.Line().at(a.start).left().length(1.0)
    d += elm.Line().down().toy(c.end[1] - 1.4)
    d += elm.Battery().right().tox(b.end[0] + 1.0).label(source, loc="top")
    d += elm.Line().up().toy(b.end[1])
    d += elm.Line().left().tox(b.end[0])
    save(name, d)


def gate2015_s1_q15():
    wheatstone("q-gate2015-s1-q15", ("R₁", "R₂", "R₃", "Rₓ"))


def gate2015_s2_q17():
    d = D()
    d += (bus := elm.Dot(open=True))
    d += elm.Label().at((bus.center[0], bus.center[1] + 0.45)).label("V_bus")
    d += (c1 := elm.Capacitor().down())
    d += elm.Label().at((c1.center[0] + 0.5, c1.center[1])).label("C₁ = 1 μF ± 10%", halign="left")
    d += (mid := elm.Dot())
    d += (c2 := elm.Capacitor().down())
    d += elm.Label().at((c2.center[0] + 0.5, c2.center[1])).label("C₂ = 9 μF ± 10%", halign="left")
    d += elm.Ground()
    d += elm.Line().at(mid.center).right().length(4.6)
    d += elm.Dot(open=True).label("+", loc="right")
    d += elm.Line().at(c2.end).right().length(4.6)
    d += (o := elm.Dot(open=True).label("−", loc="right"))
    d += elm.Label().at((mid.center[0] + 5.1, (mid.center[1] + c2.end[1]) / 2)).label("V_out", halign="left")
    save("q-gate2015-s2-q17", d)


def note_shunt():
    """Ammeter with a shunt: I splits into Im (meter) and Ish (shunt)."""
    d = D()
    d += elm.Line().right().length(1.2).label("I", loc="top")
    d += (n1 := elm.Dot())
    d += elm.Line().up().length(1.0)
    d += elm.MeterA().right().label("meter: Rm, Im", loc="top")
    d += elm.Line().down().length(1.0)
    d += (n2 := elm.Dot())
    d += elm.Line().right().length(1.2).label("I", loc="top")
    d += elm.Line().at(n1.center).down().length(1.0)
    d += elm.Resistor().right().tox(n2.center).label("shunt: Rsh, Ish", loc="bottom", ofst=0.35)
    d += elm.Line().up().toy(n2.center)
    save("me1-shunt", d)


def note_multiplier():
    d = D()
    d += elm.Dot(open=True).label("+", loc="left")
    d += elm.Resistor().right().label("multiplier Rse", loc="top")
    d += elm.MeterA().right().label("meter: Rm, Ifs", loc="top")
    d += elm.Dot(open=True).label("−", loc="right")
    save("me1-multiplier", d)


def note_damping():
    """Pointer position after switching on: under-damped, critically damped, over-damped."""
    def resp(z, t):
        if z < 1:
            wd = math.sqrt(1 - z * z)
            return 1 - math.exp(-z * t) * (math.cos(wd * t) + z / wd * math.sin(wd * t))
        if z == 1:
            return 1 - math.exp(-t) * (1 + t)
        s1, s2 = -z + math.sqrt(z * z - 1), -z - math.sqrt(z * z - 1)
        return 1 + (s2 * math.exp(s1 * t) - s1 * math.exp(s2 * t)) / (s1 - s2)
    ts = [k * 0.05 for k in range(0, 241)]
    series = [[(t, resp(z, t)) for t in ts] for z in (0.25, 1.0, 3.0)]
    g = plot(series, xmax=12.5, ymin=0, ymax=1.65, w=320, h=170, xlabel="time", ylabel="θ",
             yticks=[(1, "final")], guides=[((0, 1), (12, 1))],
             notes=[(2.2, 1.5, "under-damped", "start"), (4.2, 0.82, "critical", "start"), (7.5, 0.55, "over-damped", "start")],
             label_origin=False, lw=1.6)
    write("me1-damping", svg(320, 170, g))


if __name__ == "__main__":
    gate2012_q12()
    gate2014_s2_q19()
    gate2013_q14()
    gate2015_s1_q15()
    gate2015_s2_q17()
    note_shunt()
    note_multiplier()
    note_damping()
    print("ok")
