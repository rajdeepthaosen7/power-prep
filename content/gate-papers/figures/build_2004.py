"""Figures of GATE EE 2004 (schemdraw, SVG). Run: python3 build_2004.py (writes .svg files next to this script).
Each figure follows the original paper's drawing (gatehelp copy of the paper)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from svgkit import drawing_svg, plot, svg, text, arrow_head  # noqa: E402,F401
from handkit import ln, poly, path, dot, odot, coil, label, or_down, or_right, and_right  # noqa: E402,F401

import schemdraw  # noqa: E402
import schemdraw.elements as elm  # noqa: E402
import schemdraw.logic as logic  # noqa: E402,F401

OUT = os.path.dirname(os.path.abspath(__file__))


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(d if isinstance(d, str) else drawing_svg(d).replace("fill:white", "fill:none"))


def D():
    return schemdraw.Drawing(show=False, unit=2.6)


def q1():
    """Sine source, 5 ohm in series, then 2 H in parallel with Z."""
    d = D()
    d += (s := elm.SourceSin().up())
    d += elm.Resistor().right().label("5 Ω")
    d += (n := elm.Dot())
    d += elm.Inductor2().down().label("2 H", loc="bottom")
    d += elm.Line().left().tox(s.start)
    d += elm.Line().right().at(n.center).length(2.2)
    d += elm.ResistorIEC().down().label("Z", loc="bottom")
    d += elm.Line().left().tox(n.center)
    save("q-gate2004-1", d)


def q16():
    """10 V source, 2.2 k series; Zener branch (Rz = 0.1 k, Vz = 3.3 V) in parallel with R1 showing 3.5 V."""
    d = D()
    d += (b := elm.Battery().up().reverse().label("10 V", loc="top"))
    d += elm.Resistor().right().length(3.4).label("2.2 kΩ")
    d += (n := elm.Dot())
    d += elm.Resistor().down().length(1.6).label("$R_Z$ = 0.1 kΩ", loc="bottom")
    d += elm.Zener().down().reverse().length(1.6).label("$V_Z$ = 3.3 V", loc="bottom")
    d += (g := elm.Dot())
    d += elm.Line().left().tox(b.start)
    d += elm.Line().up().toy(b.start)
    d += elm.Line().right().at(n.center).length(3.6)
    d += (r := elm.Resistor().down().toy(g.center).label("$R_1$", loc="top").label(("+", "3.5 V", "−"), loc="bottom"))
    d += elm.Line().left().tox(g.center)
    d += elm.Arrow().down().at((n.center[0] - 0.7, n.center[1] - 0.9)).length(0.9).label("$I_Z$", loc="top")
    save("q-gate2004-16", d)


def q18():
    """CE amplifier: current source with R_S, coupling C to base, R_B base to ground, R_F collector to base,
    R_C to Vcc, R_E bypassed, load R_1 coupled from collector through C."""
    d = D()
    d += (src := elm.SourceI().up())
    top = src.end
    d += elm.Line().right().length(1.4)
    d += (ns := elm.Dot())
    d += elm.Resistor().down().toy(src.start).label("$R_S$", loc="bottom")
    d += elm.Capacitor().right().at(ns.center).length(2.0).label("C = ∞")
    d += (nb := elm.Dot())
    d += elm.Resistor().down().toy(src.start).label("$R_B$", loc="bottom")
    d += elm.Line().right().at(nb.center).length(1.0)
    d += (q := elm.BjtNpn(circle=False).right().anchor("base"))
    d += elm.Line().up().at(q.collector).length(0.6)
    d += (nc := elm.Dot())
    d += elm.Resistor().up().label("$R_C$", loc="bottom")
    d += elm.Vdd().label("$V_{CC}$")
    d += elm.Line().left().at(nc.center).length(0.3)
    d += elm.Resistor().left().tox(nb.center).label("$R_F$", loc="bottom")
    d += elm.Line().down().toy(nb.center)
    d += elm.Capacitor().right().at(nc.center).length(3.4).label("C = ∞")
    d += elm.Resistor().down().toy(src.start).label("$R_1$", loc="bottom")
    d += (ne := elm.Dot().at(q.emitter))
    d += (re := elm.Resistor().down().toy(src.start).label("$R_E$", loc="top"))
    d += elm.Line().right().at(ne.center).length(1.3)
    d += elm.Capacitor().down().toy(src.start).label("C = ∞", loc="bottom")
    d += elm.Line().left().at((ne.center[0] + 1.3, src.start[1])).tox(src.start)
    d += elm.Line().right().at((ne.center[0] + 1.3, src.start[1])).length(3.4 - 1.3 + (nc.center[0] - ne.center[0]))
    d += elm.Ground().at((nb.center[0] + 1.3, src.start[1]))
    save("q-gate2004-18", d)


def q34():
    """Current source I feeding Y_R, Y_L and Y_C in parallel; E = 10∠0° V across them."""
    d = D()
    d += (s := elm.SourceI().up().label("I", loc="top"))
    d += elm.Line().right().length(1.6)
    d += (a := elm.Dot())
    d += elm.Resistor().down().toy(s.start).label("$Y_R$", loc="top")
    d += elm.Line().left().tox(s.start)
    d += elm.Line().right().at(a.center).length(1.6)
    d += (b := elm.Dot())
    d += elm.Inductor2().down().toy(s.start).label("$Y_L$", loc="top")
    d += elm.Line().left().tox(a.center)
    d += elm.Line().right().at(b.center).length(1.6)
    d += (c := elm.Capacitor().down().toy(s.start).label("$Y_C$", loc="top"))
    d += elm.Line().left().tox(b.center)
    d += elm.Gap().down().at((b.center[0] + 3.1, b.center[1])).toy(s.start).label(("+", "E = 10∠0° V", "−"), loc="bottom")
    save("q-gate2004-34", d)


def q36():
    """100 V source, switch S, 2 ohm and a 0.5 F capacitor (+ plate at the top) in one loop."""
    d = D()
    d += (s := elm.SourceV().up().label("100 V", loc="top"))
    d += elm.Switch().right().label("S", loc="bottom")
    d += elm.Resistor().right().label("2 Ω")
    d += elm.Capacitor(polar=True).down().toy(s.start).label("0.5 F", loc="bottom")
    d += elm.Line().left().tox(s.start)
    save("q-gate2004-36", d)


def q42():
    """Auto-transformer: N1 (lower) and N2 (upper) in series on one core; V_in = 3300 V across N1, V_out across both."""
    def coil(x, y0, y1, turns=4):
        h = (y0 - y1) / turns
        p = f"M {x} {y0} "
        for i in range(turns):
            ya = y0 - i * h
            p += f"C {x - 12} {ya - h * 0.1}, {x - 12} {ya - h * 0.9}, {x} {ya - h} "
        return f'<path d="{p}" fill="none" stroke="currentColor" stroke-width="1.6"/>'

    def ln(x1, y1, x2, y2, w=1.5):
        return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="currentColor" stroke-width="{w}"/>'

    def dot(x, y, r=3):
        return f'<circle cx="{x}" cy="{y}" r="{r}" fill="currentColor"/>'

    def odot(x, y):
        return f'<circle cx="{x}" cy="{y}" r="3.5" fill="none" stroke="currentColor" stroke-width="1.5"/>'

    cx, top, mid, bot = 150, 30, 95, 160
    g = [coil(cx, mid, top), coil(cx, bot, mid),
         ln(cx + 10, top + 4, cx + 10, bot - 4, 1.3), ln(cx + 15, top + 4, cx + 15, bot - 4, 1.3),
         text(cx + 32, top + 18, "N₂"), text(cx + 32, bot - 14, "N₁"),
         dot(cx - 18, top + 12, 2.6), dot(cx - 18, mid + 12, 2.6),
         ln(cx, top, 290, top), odot(292, top), ln(cx, bot, 290, bot), odot(292, bot),
         ln(cx, mid, 70, mid), odot(68, mid), ln(cx, bot, 70, bot), odot(68, bot), dot(cx, mid),
         ln(80, mid + 8, 80, bot - 8, 1.1), arrow_head(80, mid + 5, "up"), label(74, (mid + bot) / 2, "V_in = 3300 V", anchor="end"),
         ln(270, top + 8, 270, bot - 8, 1.1), arrow_head(270, top + 5, "up"), label(262, (top + bot) / 2, "V_out", anchor="end")]
    save("q-gate2004-42", svg(370, 190, '<g transform="translate(62,0)">', *g, "</g>"))


def q61():
    """5 V source, 1 k to node X; D1 from X to ground; 1 k to D2, whose cathode meets an 8 V battery (+ grounded)."""
    d = D()
    d += (b := elm.Battery().up().reverse().label("5 V", loc="top"))
    d += elm.Resistor().right().label("1 kΩ")
    d += (x := elm.Dot())
    d += elm.Diode().down().toy(b.start).label("$D_1$", loc="bottom")
    d += (g := elm.Dot())
    d += elm.Ground()
    d += elm.Line().left().at(g.center).tox(b.start)
    d += elm.Resistor().right().at(x.center).label("1 kΩ")
    d += elm.Diode().down().length(1.4).label("$D_2$", loc="bottom")
    d += elm.Battery().down().reverse().toy(b.start).label(("−", "8 V", "+"), loc="bottom")
    d += elm.Line().left().tox(g.center)
    save("q-gate2004-61", d)


def q63():
    """PMOS: source at +4 V, gate grounded, drain to ground through R carrying 1 mA; V_T = -1 V."""
    d = D()
    d += (m := elm.PFet().right().reverse().label("$V_T$ = −1 V", loc="right", ofst=(0.2, 0)))
    d += elm.Line().up().at(m.source).length(0.5)
    d += elm.Vdd().label("+4 V")
    d += elm.Line().left().at(m.gate).length(0.8)
    d += elm.Line().down().length(0.6)
    d += elm.Ground()
    d += elm.Resistor().down().at(m.drain).label("R", loc="top").label("1 mA ↓", loc="bottom")
    d += elm.Ground()
    save("q-gate2004-63", d)


def q64():
    """Op-amp, + input grounded; two 1 nF in series from - input to output, their junction to ground via R2;
    R1 = 200 k from - input to output."""
    d = D()
    d += (op := elm.Opamp(leads=True))
    d += elm.Line().left().at(op.in2).length(0.4)
    d += elm.Ground()
    d += elm.Line().left().at(op.in1).length(0.6)
    d += (a := elm.Line().up().length(2.6))
    d += (c1 := elm.Capacitor().right().length(2.2).label("1 nF"))
    d += (j := elm.Dot())
    d += elm.Capacitor().right().length(2.2).label("1 nF")
    d += (o := elm.Dot())
    d += elm.Line().down().toy(op.out)
    d += elm.Line().left().tox(op.out)
    d += elm.Resistor().down().at(j.center).length(1.3).label("$R_2$", loc="top")
    d += elm.Ground()
    d += elm.Line().up().at(a.end).length(1.0)
    d += elm.Resistor().right().tox(o.center).label("$R_1$ = 200 kΩ")
    d += elm.Line().down().toy(o.center)
    save("q-gate2004-64", d)


def q65():
    """Non-inverting amp: 10 k from - input to ground, 100 k from output to - input; v_x drives + input,
    which is also joined to the output through 1 M; i_x flows in."""
    d = D()
    d += (op := elm.Opamp(leads=True))
    d += elm.Line().left().at(op.in1).length(0.4)
    d += elm.Line().up().length(1.6)
    d += (n := elm.Dot())
    d += elm.Resistor().left().label("10 kΩ")
    d += elm.Ground()
    d += elm.Resistor().right().at(n.center).tox(op.out[0] + 0.8).label("100 kΩ")
    d += elm.Line().down().toy(op.out)
    d += (o := elm.Dot())
    d += elm.Line().left().tox(op.out)
    d += elm.Dot(open=True).at((op.out[0] + 1.4, op.out[1])).label("$v_y$", loc="right")
    d += elm.Line().right().at(o.center).length(0.6)
    d += elm.Line().left().at(op.in2).length(0.4)
    d += elm.Line().down().length(1.6)
    d += (p := elm.Dot())
    d += elm.Resistor().right().tox(op.out[0] + 0.8).label("1 MΩ", loc="bottom")
    d += elm.Line().up().toy(op.out)
    d += elm.Line().left().at(p.center).length(2.0)
    d += elm.Dot(open=True).label("$v_x$", loc="left")
    d += elm.Arrow().right().at((p.center[0] - 1.6, p.center[1] - 0.35)).length(0.9).label("$i_x$", loc="bottom")
    save("q-gate2004-65", d)


def q67():
    """Four XOR gates compare A_i with B_i (i = 3..0); their outputs go into a 4-input NOR gate giving Y."""
    g = []
    xs = [45, 115, 185, 255]
    for x, k in zip(xs, [3, 2, 1, 0]):
        g += [ln(x - 7, 22, x - 7, 46), ln(x + 7, 22, x + 7, 46), label(x - 7, 13, f"B_{k}", size=12),
              label(x + 9, 13, f"A_{k}", size=12, anchor="start"), or_down(x, 46, xor=True)]
    ins = [144, 148, 152, 156]
    ys = [112, 106, 106, 112]
    for x, xi, y in zip(xs, ins, ys):
        g += [poly([(x, 86), (x, y), (xi, y), (xi, 150)], w=1.5)]
    g += [or_down(150, 150, w=40, h=42, bubble=True), ln(150, 200, 150, 214), label(150, 224, "Y", italic=True)]
    save("q-gate2004-67", svg(300, 236, *g))


def q74():
    """Unity summing junction, forward block K/(s(s+2)), feedback block 1 + sP from the output, negative."""
    from bdkit import Diagram
    d = Diagram(440, 150)
    d.text(26, 50, "R(s)")
    s = d.sum(90, 50, {"l": "+", "b": "−"})
    d.wire([(48, 50), s["l"]])
    g = d.block(220, 50, "K / s(s + 2)", w=130)
    d.wire([s["r"], g["l"]])
    d.wire([g["r"], (390, 50)])
    d.text(418, 50, "C(s)")
    d.dot(340, 50)
    h = d.block(220, 115, "1 + sP", w=80)
    d.wire([(340, 50), (340, 115), h["r"]])
    d.wire([h["l"], (90, 115), s["b"]])
    save("q-gate2004-74", d.svg())


def q78():
    """10 V rms, 100 kHz source; 100 k in series, 100 k across P-Q; terminals P, Q go to the CRO probe."""
    d = D()
    d += (s := elm.SourceSin().up().label(("", "10 V rms\n100 kHz", ""), loc="top"))
    d += elm.Resistor().right().label("100 kΩ")
    d += (n := elm.Dot())
    d += elm.Resistor().down().toy(s.start).label("100 kΩ", loc="bottom")
    d += (m := elm.Dot())
    d += elm.Line().left().tox(s.start)
    d += elm.Line().right().at(n.center).length(3.4)
    d += elm.Dot(open=True).label("P", loc="right")
    d += elm.Line().right().at(m.center).length(3.4)
    d += (q := elm.Dot(open=True).label("Q", loc="right"))
    d += elm.Gap().up().at(q.center).toy(n.center).label("To CRO\nthrough probe", loc="bottom", ofst=1.3)
    save("q-gate2004-78", d)


def q82():
    """Lines R, Y, B, N; wattmeter current coil in R, pressure coil from B to N; load Z between R and Y."""
    g = []
    yR, yY, yB, yN = 30, 150, 170, 190
    g += [label(28, yR, "R", anchor="end"), label(28, yY, "Y", anchor="end"),
          label(28, yB, "B", anchor="end"), label(28, yN, "N", anchor="end")]
    # current coil in line R
    g += [ln(34, yR, 118, yR)]
    cp = f"M 118 {yR} " + " ".join(f"c 2 -9, 9 -9, 11 0" for _ in range(4))
    g += [path(cp, w=1.6), ln(162, yR, 270, yR)]
    # pressure coil (zigzag) between B and N
    zz = [(115, 66)] + [(121 + 6 * i, 60 if i % 2 == 0 else 72) for i in range(7)] + [(163, 66)]
    g += [poly(zz, w=1.6), ln(103, 66, 115, 66), ln(163, 66, 177, 66)]
    g += [ln(103, 66, 103, yB), ln(34, yB, 103, yB), ln(177, 66, 177, yN), ln(34, yN, 177, yN)]
    g += [f'<ellipse cx="140" cy="48" rx="46" ry="38" fill="none" stroke="currentColor" stroke-width="1.3" stroke-dasharray="4 3"/>',
          label(190, 14, "W", italic=False)]
    # load Z between R and Y
    g += [ln(270, yR, 270, 72), f'<rect x="258" y="72" width="24" height="32" fill="none" stroke="currentColor" stroke-width="1.6"/>',
          label(270, 89, "Z"), ln(270, 104, 270, yY), ln(34, yY, 270, yY),
          label(290, 80, "100 Ω", anchor="start", size=12), label(290, 97, "0.8 pf lag", anchor="start", size=12)]
    save("q-gate2004-82", svg(370, 205, *[f'<g transform="translate(12,0)">'] + g + ["</g>"]))


def q87():
    """Chopper: switch S (thyristor) from +100 V to node; diode D from the negative rail up to the node;
    L and 10 ohm in series from the node back to the negative rail."""
    d = D()
    d += (top := elm.Dot(open=True).label("+", loc="left"))
    d += elm.SCR().right().label("S")
    d += (n := elm.Dot())
    d += elm.Inductor2().right().label("$L$")
    d += elm.Resistor().down().length(3.2).label("10 Ω", loc="bottom")
    d += (b := elm.Line().left().length(5.2))
    d += elm.Dot(open=True).label("−", loc="left")
    d += elm.Diode().up().at((n.center[0], b.end[1])).toy(n.center).label("D", loc="bottom")
    d += elm.Gap().down().at(top.center).toy(b.end).label("100 V", loc="bottom")
    save("q-gate2004-87", d)


if __name__ == "__main__":
    for f in [q1, q16, q18, q34, q36, q42, q61, q63, q64, q65, q67, q74, q78, q82, q87]:
        f()
