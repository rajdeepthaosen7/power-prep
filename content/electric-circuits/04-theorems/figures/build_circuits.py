"""Circuit figures for Electric Circuits Ch 4 (network theorems), drawn with schemdraw.
Run: python3 build_circuits.py [keys]. Lines and text use currentColor (day and night mode);
colours carry meaning: blue = first source / open-circuit step, orange = second source / short-circuit step,
green = total or final answer, gray = a switched-off source, red = the thing removed or the trap, purple = test source.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import drawing_svg  # noqa: E402

import schemdraw  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))
BLUE = "#2f6bff"
RED = "#e5484d"
GREEN = "#1f9d55"
PURPLE = "#8e4ec6"
ORANGE = "#d9822b"
GRAY = "#8a8f98"
U = 2.6  # one unit of wire


def save(name, d):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(drawing_svg(d).replace("fill:white", "fill:none"))


def D():
    return schemdraw.Drawing(show=False, unit=U)


def lab(d, x, y, s, color=None, halign="center", size=None):
    e = elm.Label().at((x, y)).right().label(s, halign=halign, color=color, fontsize=size)
    d.add(e)


def title(d, x, y, s, color=None):
    lab(d, x, y, s, color=color, size=13)


def varrow(d, x, y1, y2, s, color, side="left"):
    """Current arrow drawn beside a vertical branch, from y1 to y2, with its value."""
    d.add(elm.Arrow().at((x, y1)).to((x, y2)).color(color).linewidth(1.6))
    dx = -0.25 if side == "left" else 0.25
    lab(d, x + dx, (y1 + y2) / 2, s, color=color, halign="right" if side == "left" else "left")


def harrow(d, y, x1, x2, s, color, above=True):
    d.add(elm.Arrow().at((x1, y)).to((x2, y)).color(color).linewidth(1.6))
    lab(d, (x1 + x2) / 2, y + (0.35 if above else -0.4), s, color=color)


def vsrc(d, x, y, val, on=True, h=U, loc="bottom"):
    """Vertical voltage source from (x, y) upwards (+ at top), or a gray wire when switched off."""
    if on:
        d.add(elm.SourceV().at((x, y)).up().length(h).label(val, loc=loc))
    else:
        d.add(elm.Line().at((x, y)).up().length(h).color(GRAY))
        lab(d, x - 0.3, y + h / 2, "short", color=GRAY, halign="right")


def isrc(d, x, y, val, on=True, h=U, loc="bottom"):
    """Vertical current source from (x, y) upwards (arrow up), or a gap when switched off."""
    if on:
        d.add(elm.SourceI().at((x, y)).up().length(h).label(val, loc=loc))
    else:
        d.add(elm.Line().at((x, y)).up().length(h * 0.3))
        d.add(elm.Line().at((x, y + h)).down().length(h * 0.3))
        d.add(elm.Dot(open=True).at((x, y + h * 0.3)))
        d.add(elm.Dot(open=True).at((x, y + h * 0.7)))
        lab(d, x + 0.3, y + h / 2, "open", color=GRAY, halign="left")


# ---------------- lesson 1: superposition ----------------

def kill_sources():
    d = D()
    h = 2.0

    def term(x, y):
        d.add(elm.Dot(open=True).at((x, y)))

    pairs = [
        ("ideal voltage source", "becomes a short"),
        ("ideal current source", "becomes an open"),
        ("practical source", "only the ideal part goes"),
        ("dependent source", "stays as it is"),
    ]
    x = 0.0
    for k, (t1, t2) in enumerate(pairs):
        xr = x + 3.2
        # left: the source
        if k == 0:
            d.add(elm.SourceV().at((x, 0)).up().length(h).label("Vs", loc="top"))
        elif k == 1:
            d.add(elm.SourceI().at((x, 0)).up().length(h).label("Is", loc="top"))
        elif k == 2:
            d.add(elm.SourceV().at((x, 0)).up().length(h).label("Vs", loc="top"))
            d.add(elm.Resistor().at((x, h)).up().length(h).label("Rs", loc="top"))
        else:
            d.add(elm.SourceControlledV().at((x, 0)).up().length(h).label("3 ix", loc="top"))
        top = 2 * h if k == 2 else h
        term(x, 0); term(x, top)
        lab(d, x + 1.6, top / 2, "→", size=20)
        # right: what it becomes
        if k == 0:
            d.add(elm.Line().at((xr, 0)).up().length(h).color(GRAY))
        elif k == 1:
            d.add(elm.Line().at((xr, 0)).up().length(0.5))
            d.add(elm.Line().at((xr, h)).down().length(0.5))
            lab(d, xr + 0.25, h / 2, "gap", color=GRAY, halign="left")
        elif k == 2:
            d.add(elm.Line().at((xr, 0)).up().length(h).color(GRAY))
            d.add(elm.Resistor().at((xr, h)).up().length(h).label("Rs", loc="bottom"))
        else:
            d.add(elm.SourceControlledV().at((xr, 0)).up().length(h).label("3 ix", loc="bottom"))
        term(xr, 0); term(xr, top)
        lab(d, x + 1.6, -0.8, t1)
        lab(d, x + 1.6, -1.35, t2, color=RED if k == 3 else BLUE)
        x += 6.6
    save("ec4-kill-sources", d)


def _split_panel(d, x0, v_on, i_on, ttl, i2, c2, i4=None, c4=None, right=True, tcol=None):
    vsrc(d, x0, 0, "12 V", on=v_on, loc="top")
    d.add(elm.Resistor().at((x0, U)).right().length(U).label("4 Ω", loc="bottom"))
    d.add(elm.Dot().at((x0 + U, U)).label("A", loc="top"))
    d.add(elm.Resistor().at((x0 + U, U)).down().length(U).label("2 Ω", loc="bottom"))
    d.add(elm.Line().at((x0 + U, U)).right().length(U))
    d.add(elm.Line().at((x0, 0)).right().length(2 * U))
    isrc(d, x0 + 2 * U, 0, "3 A", on=i_on)
    varrow(d, x0 + U - 0.55, U - 0.55, 0.55, i2, c2)
    if i4:
        a, b = (x0 + 0.4, x0 + U - 0.4) if right else (x0 + U - 0.4, x0 + 0.4)
        harrow(d, U + 0.75, a, b, i4, c4)
    title(d, x0 + U, -0.9, ttl, color=tcol)


def super_split():
    d = D()
    _split_panel(d, 0, True, True, "both sources: 4 A", "4 A", GREEN, "1 A", GREEN, True, GREEN)
    lab(d, 7.6, 1.3, "=", size=26)
    _split_panel(d, 10.0, True, False, "12 V alone: 2 A", "2 A", BLUE, "2 A", BLUE, True, BLUE)
    lab(d, 18.0, 1.3, "+", size=26)
    _split_panel(d, 20.0, False, True, "3 A alone: 2 A", "2 A", ORANGE, "1 A", ORANGE, False, ORANGE)
    save("ec4-super-split", d)


def _tee(d, x0, left_src):
    """T network 2 / 4 / 4 with a 10 V source at one end and an ammeter at the other."""
    d.add(elm.Resistor().at((x0, U)).right().length(U).label("2 Ω"))
    d.add(elm.Dot().at((x0 + U, U)))
    d.add(elm.Resistor().at((x0 + U, U)).down().length(U).label("4 Ω", loc="bottom"))
    d.add(elm.Resistor().at((x0 + U, U)).right().length(U).label("4 Ω"))
    d.add(elm.Line().at((x0, 0)).right().length(2 * U))
    d.add(elm.Dot().at((x0 + U, 0)))
    if left_src:
        d.add(elm.SourceV().at((x0, 0)).up().length(U).label("10 V", loc="top"))
        d.add(elm.MeterA().at((x0 + 2 * U, U)).down().length(U).label("1.25 A", loc="bottom", color=GREEN))
    else:
        d.add(elm.MeterA().at((x0, 0)).up().length(U).label("1.25 A", loc="top", color=GREEN))
        d.add(elm.SourceV().at((x0 + 2 * U, 0)).up().length(U).label("10 V", loc="bottom"))


def reciprocity():
    d = D()
    _tee(d, 0, True)
    title(d, U, -0.9, "source left, ammeter right")
    lab(d, 8.6, 1.6, "swap the source", size=12)
    lab(d, 8.6, 1.15, "and the ammeter", size=12)
    lab(d, 8.6, 0.6, "→", size=22)
    _tee(d, 12.0, False)
    title(d, 12.0 + U, -0.9, "source right, ammeter left: same 1.25 A")
    save("ec4-reciprocity", d)


# ---------------- lesson 2: source transformation ----------------

def terminals(d, x, ytop, ybot=0.0, names=("a", "b")):
    d.add(elm.Dot(open=True).at((x, ytop)).label(names[0], loc="right"))
    d.add(elm.Dot(open=True).at((x, ybot)).label(names[1], loc="right"))


def transform():
    d = D()
    d.add(elm.SourceV().at((0, 0)).up().length(U).label("Vs", loc="top"))
    d.add(elm.Resistor().at((0, U)).right().length(U).label("R"))
    d.add(elm.Line().at((0, 0)).right().length(U))
    terminals(d, U, U)
    title(d, U / 2, -0.8, "Vs in series with R")
    lab(d, 5.3, 1.55, "same at a–b", size=12)
    lab(d, 5.3, 1.0, "⟷", size=22)
    x = 8.6
    d.add(elm.SourceI().at((x, 0)).up().length(U).label("Is = Vs / R", loc="top"))
    d.add(elm.Line().at((x, U)).right().length(1.8))
    d.add(elm.Line().at((x, 0)).right().length(1.8))
    d.add(elm.Resistor().at((x + 1.8, U)).down().length(U).label("R", loc="bottom"))
    d.add(elm.Line().at((x + 1.8, U)).right().length(1.0))
    d.add(elm.Line().at((x + 1.8, 0)).right().length(1.0))
    terminals(d, x + 2.8, U)
    title(d, x + 1.4, -0.8, "Vs / R in parallel with the same R")
    lab(d, 6.2, -1.6, "Both: open-circuit voltage = Vs,  short-circuit current = Vs / R", color=BLUE)
    lab(d, 6.2, -2.15, "The arrow of Is points towards the terminal that was + (a)", color=ORANGE)
    save("ec4-transform", d)


def _vbranch(d, x, v, r, h=U):
    d.add(elm.SourceV().at((x, 0)).up().length(h * 0.55).label(v, loc="top"))
    d.add(elm.Resistor().at((x, h * 0.55)).up().length(h * 0.45 + 0.6).label(r, loc="top"))


def _ibranch(d, x, i, r, w=1.6):
    d.add(elm.SourceI().at((x, 0)).up().length(U).label(i, loc="top"))
    d.add(elm.Resistor().at((x + w, U)).down().length(U).label(r, loc="bottom"))
    d.add(elm.Line().at((x, U)).right().length(w))
    d.add(elm.Line().at((x, 0)).right().length(w))


def transform_steps():
    d = D()
    H = U + 0.6
    # panel 1: two practical voltage sources in parallel
    _vbranch(d, 0, "10 V", "2 Ω")
    d.add(elm.Line().at((0, H)).right().length(2.4))
    d.add(elm.Line().at((0, 0)).right().length(2.4))
    _vbranch(d, 2.4, "6 V", "3 Ω")
    d.add(elm.Line().at((2.4, H)).right().length(0.8))
    d.add(elm.Line().at((2.4, 0)).right().length(0.8))
    terminals(d, 3.2, H)
    title(d, 1.4, -0.8, "1. two practical sources")
    lab(d, 4.8, 1.4, "→", size=22)
    # panel 2: two current sources
    x = 6.6
    d.add(elm.SourceI().at((x, 0)).up().length(H).label("5 A", loc="top", color=BLUE))
    d.add(elm.Resistor().at((x + 1.5, H)).down().length(H).label("2 Ω", loc="bottom"))
    d.add(elm.SourceI().at((x + 4.0, 0)).up().length(H).label("2 A", loc="top", color=BLUE))
    d.add(elm.Resistor().at((x + 5.5, H)).down().length(H).label("3 Ω", loc="bottom"))
    d.add(elm.Line().at((x, H)).right().length(6.3))
    d.add(elm.Line().at((x, 0)).right().length(6.3))
    terminals(d, x + 6.3, H)
    title(d, x + 3.1, -0.8, "2. transform each: 10/2 A and 6/3 A")
    lab(d, 14.4, 1.4, "→", size=22)
    # panel 3: one current source
    x = 16.6
    d.add(elm.SourceI().at((x, 0)).up().length(H).label("7 A", loc="top", color=ORANGE))
    d.add(elm.Resistor().at((x + 1.6, H)).down().length(H).label("1.2 Ω", loc="bottom", color=ORANGE))
    d.add(elm.Line().at((x, H)).right().length(2.8))
    d.add(elm.Line().at((x, 0)).right().length(2.8))
    terminals(d, x + 2.8, H)
    title(d, x + 1.3, -0.8, "3. add: 5 + 2 A; 2 || 3 Ω")
    lab(d, 20.6, 1.4, "→", size=22)
    # panel 4: back to a voltage source
    x = 23.2
    d.add(elm.SourceV().at((x, 0)).up().length(H).label("8.4 V", loc="top", color=GREEN))
    d.add(elm.Resistor().at((x, H)).right().length(2.2).label("1.2 Ω", color=GREEN))
    d.add(elm.Line().at((x, 0)).right().length(2.2))
    terminals(d, x + 2.2, H)
    title(d, x + 1.1, -0.8, "4. back: 7 × 1.2 = 8.4 V")
    save("ec4-transform-steps", d)


def redundant():
    d = D()
    # row 1: element across an ideal voltage source
    y = 0
    d.add(elm.SourceV().at((0, y)).up().length(U).label("Vs", loc="top"))
    d.add(elm.Line().at((0, y + U)).right().length(1.6))
    d.add(elm.Line().at((0, y)).right().length(1.6))
    d.add(elm.Resistor().at((1.6, y + U)).down().length(U).label("Rx", loc="bottom", color=RED).color(RED))
    d.add(elm.Line().at((1.6, y + U)).right().length(1.8))
    d.add(elm.Line().at((1.6, y)).right().length(1.8))
    d.add(elm.Resistor().at((3.4, y + U)).down().length(U).label("load", loc="bottom"))
    title(d, 1.7, y - 0.8, "Rx across an ideal voltage source")
    lab(d, 5.4, y + 1.3, "→", size=22)
    x = 8.4
    d.add(elm.SourceV().at((x, y)).up().length(U).label("Vs", loc="top"))
    d.add(elm.Line().at((x, y + U)).right().length(2.0))
    d.add(elm.Line().at((x, y)).right().length(2.0))
    d.add(elm.Resistor().at((x + 2.0, y + U)).down().length(U).label("load", loc="bottom"))
    title(d, x + 1.0, y - 0.8, "remove Rx: the load still gets Vs")
    # row 2: element in series with an ideal current source
    y = -5.2
    x0 = 0
    d.add(elm.SourceI().at((x0, y)).up().length(U).label("Is", loc="top"))
    d.add(elm.Resistor().at((x0, y + U)).right().length(2.0).label("Rx", color=RED).color(RED))
    d.add(elm.Resistor().at((x0 + 2.0, y + U)).down().length(U).label("load", loc="bottom"))
    d.add(elm.Line().at((x0, y)).right().length(2.0))
    title(d, x0 + 1.0, y - 0.8, "Rx in series with an ideal current source")
    lab(d, 5.4, y + 1.3, "→", size=22)
    x = 8.4
    d.add(elm.SourceI().at((x, y)).up().length(U).label("Is", loc="top"))
    d.add(elm.Line().at((x, y + U)).right().length(2.0))
    d.add(elm.Line().at((x, y)).right().length(2.0))
    d.add(elm.Resistor().at((x + 2.0, y + U)).down().length(U).label("load", loc="bottom"))
    title(d, x + 1.0, y - 0.8, "short Rx: the load still gets Is")
    save("ec4-redundant", d)


# ---------------- lesson 3: Thevenin and Norton ----------------

def _divider(d, x, src_on=True, a_lab=None):
    vsrc(d, x, 0, "12 V", on=src_on, loc="top")
    d.add(elm.Resistor().at((x, U)).right().length(U).label("4 Ω"))
    d.add(elm.Dot().at((x + U, U)))
    d.add(elm.Resistor().at((x + U, U)).down().length(U).label("12 Ω", loc="bottom"))
    d.add(elm.Dot().at((x + U, 0)))
    d.add(elm.Line().at((x, 0)).right().length(U + 1.6))
    d.add(elm.Line().at((x + U, U)).right().length(1.6))
    terminals(d, x + U + 1.6, U)


def thevenin_steps():
    d = D()
    _divider(d, 0)
    d.add(elm.Gap().at((U + 2.2, 0)).up().length(U).label(("−", "Voc = 9 V", "+"), color=BLUE))
    title(d, U / 2 + 0.8, -0.9, "1. remove the load, find Voc", color=BLUE)
    lab(d, 6.8, 1.3, "→", size=22)
    x = 9.2
    _divider(d, x, src_on=False)
    harrow(d, U + 0.7, x + U + 2.4, x + U + 0.7, "look in", ORANGE)
    title(d, x + U / 2 + 0.8, -0.9, "2. sources off: 4 || 12 = 3 Ω", color=ORANGE)
    lab(d, 16.4, 1.3, "→", size=22)
    x = 18.4
    d.add(elm.SourceV().at((x, 0)).up().length(U).label("9 V", loc="top", color=BLUE))
    d.add(elm.Resistor().at((x, U)).right().length(U).label("3 Ω", color=ORANGE))
    d.add(elm.Dot().at((x + U, U)).label("a", loc="top"))
    d.add(elm.Resistor().at((x + U, U)).down().length(U).label("6 Ω load", loc="bottom"))
    d.add(elm.Dot().at((x + U, 0)).label("b", loc="bottom"))
    d.add(elm.Line().at((x, 0)).right().length(U))
    varrow(d, x + U - 0.55, U - 0.55, 0.55, "1 A", GREEN)
    title(d, x + U / 2, -0.9, "3. load back: 9 / (3 + 6) = 1 A", color=GREEN)
    save("ec4-thevenin-steps", d)


def norton_steps():
    d = D()
    _divider(d, 0)
    d.add(elm.Line().at((U + 1.6, U)).down().length(U).color(ORANGE))
    varrow(d, U + 2.2, U - 0.5, 0.5, "Isc = 3 A", ORANGE, side="right")
    lab(d, U - 0.6, 0.55, "0 A", color=GRAY, halign="right")
    title(d, U / 2 + 0.8, -0.9, "short a–b: 12 Ω carries nothing, Isc = 12 / 4 = 3 A", color=ORANGE)
    lab(d, 9.0, 1.3, "→", size=22)
    x = 12.0
    d.add(elm.SourceI().at((x, 0)).up().length(U).label("IN = 3 A", loc="top", color=ORANGE))
    d.add(elm.Line().at((x, U)).right().length(1.8))
    d.add(elm.Line().at((x, 0)).right().length(1.8))
    d.add(elm.Resistor().at((x + 1.8, U)).down().length(U).label("3 Ω", loc="bottom"))
    d.add(elm.Line().at((x + 1.8, U)).right().length(1.0))
    d.add(elm.Line().at((x + 1.8, 0)).right().length(1.0))
    terminals(d, x + 2.8, U)
    title(d, x + 1.4, -0.9, "Norton: 3 A in parallel with 3 Ω (and 3 × 3 = 9 V = Vth)")
    save("ec4-norton-steps", d)


def _bridge(d, x0, h=2.2, src=True, mid=None):
    A, C, B, Dn = (x0, 0), (x0 + h, h), (x0 + 2 * h, 0), (x0 + h, -h)
    d.add(elm.Resistor().endpoints(A, C).label("4 Ω"))
    d.add(elm.Resistor().endpoints(C, B).label("6 Ω"))
    d.add(elm.Resistor().endpoints(A, Dn).label("6 Ω", loc="bottom"))
    d.add(elm.Resistor().endpoints(Dn, B).label("4 Ω", loc="bottom"))
    for p, n, loc in zip((A, C, B, Dn), ("A", "C", "B", "D"), ("left", "top", "right", "bottom")):
        d.add(elm.Dot().at(p).label(n, loc=loc, ofst=0.25))
    d.add(elm.Line().at(A).down().length(h + 1.2))
    if src:
        d.add(elm.SourceV().at((x0, -h - 1.2)).right().length(2 * h).label("10 V", loc="bottom").reverse())
    else:
        d.add(elm.Line().at((x0, -h - 1.2)).right().length(2 * h).color(GRAY).label("source shorted", loc="bottom", color=GRAY))
    d.add(elm.Line().at(B).down().length(h + 1.2))
    return A, C, B, Dn


def bridge_thevenin():
    d = D()
    A, C, B, Dn = _bridge(d, 0)
    d.add(elm.Dot(open=True).at((C[0] + 0.0, C[1] - 0.9)))
    d.add(elm.Line().at(C).down().length(0.9))
    d.add(elm.Line().at(Dn).up().length(0.9))
    d.add(elm.Dot(open=True).at((Dn[0], Dn[1] + 0.9)))
    title(d, 2.2, -5.1, "galvanometer removed (open C–D)", color=RED)
    title(d, 2.2, -5.65, "VC = 6 V, VD = 4 V above B: Vth = 2 V", color=BLUE)
    lab(d, 6.9, 0, "→", size=22)
    x = 8.6
    _bridge(d, x, src=False)
    title(d, x + 2.2, -5.1, "from C: 4 || 6 = 2.4 Ω;  from D: 6 || 4 = 2.4 Ω", color=ORANGE)
    title(d, x + 2.2, -5.65, "in series: Rth = 4.8 Ω", color=ORANGE)
    lab(d, 15.3, 0, "→", size=22)
    x = 17.6
    d.add(elm.SourceV().at((x, -U / 2)).up().length(U).label("2 V", loc="top", color=BLUE))
    d.add(elm.Resistor().at((x, U / 2)).right().length(U).label("4.8 Ω", color=ORANGE))
    d.add(elm.Resistor().at((x + U, U / 2)).down().length(U).label("5.2 Ω (galv.)", loc="bottom"))
    d.add(elm.Line().at((x, -U / 2)).right().length(U))
    varrow(d, x + U - 0.55, U / 2 - 0.55, -U / 2 + 0.55, "0.2 A", GREEN)
    title(d, x + U / 2, -U / 2 - 0.9, "2 / (4.8 + 5.2) = 0.2 A", color=GREEN)
    save("ec4-bridge-thevenin", d)


# ---------------- lesson 4: dependent sources ----------------

def _dep_panel(d, x0, v_on, i_on, ttl, ix, col):
    vsrc(d, x0, 0, "20 V", on=v_on, loc="top")
    d.add(elm.Resistor().at((x0, U)).right().length(U).label("4 Ω"))
    d.add(elm.Dot().at((x0 + U, U)).label("A", loc="top"))
    d.add(elm.Resistor().at((x0 + U, U)).down().length(U).label("2 Ω", loc="bottom"))
    d.add(elm.Line().at((x0 + U, U)).right().length(2 * U))
    d.add(elm.Dot().at((x0 + 2 * U, U)))
    d.add(elm.SourceControlledI().at((x0 + 2 * U, U)).down().length(U).label("0.5 ix", loc="bottom", color=RED).color(RED))
    d.add(elm.Line().at((x0, 0)).right().length(3 * U))
    d.add(elm.Dot().at((x0 + 2 * U, 0)))
    isrc(d, x0 + 3 * U, 0, "4 A", on=i_on)
    varrow(d, x0 + U - 0.55, U - 0.55, 0.55, ix, col)
    title(d, x0 + 1.5 * U, -0.9, ttl, color=col)


def dep_keep():
    d = D()
    _dep_panel(d, 0, True, False, "20 V alone: ix = 2.5 A", "ix", BLUE)
    lab(d, 2 * U, U + 0.9, "kept", color=RED)
    lab(d, 10.4, 1.3, "+", size=26)
    _dep_panel(d, 13.0, False, True, "4 A alone: ix = 2 A", "ix", ORANGE)
    lab(d, 13.0 + 2 * U, U + 0.9, "kept", color=RED)
    title(d, 10.4, -1.6, "total ix = 2.5 + 2 = 4.5 A (same as solving directly)", color=GREEN)
    save("ec4-dep-keep", d)


def test_source():
    d = D()
    w, h = 5.8, 3.2
    d.add(elm.Line().at((0, 0)).right().length(w))
    d.add(elm.Line().at((w, 0)).up().length(h))
    d.add(elm.Line().at((w, h)).left().length(w))
    d.add(elm.Line().at((0, h)).down().length(h))
    lab(d, w / 2, h * 0.72, "the network")
    lab(d, w / 2, h * 0.5, "independent sources OFF", color=GRAY)
    lab(d, w / 2, h * 0.28, "dependent sources KEPT", color=RED)
    d.add(elm.Line().at((w, h * 0.8)).right().length(1.4))
    d.add(elm.Line().at((w, h * 0.2)).right().length(1.4))
    d.add(elm.Dot(open=True).at((w + 1.4, h * 0.8)).label("a", loc="top"))
    d.add(elm.Dot(open=True).at((w + 1.4, h * 0.2)).label("b", loc="bottom"))
    d.add(elm.Gap().at((w + 1.4, h * 0.2)).up().length(h * 0.6).label(("−", "V", "+"), loc="bottom", color=PURPLE))
    d.add(elm.Line().at((w + 1.4, h * 0.8)).right().length(2.0).color(PURPLE))
    d.add(elm.Line().at((w + 1.4, h * 0.2)).right().length(2.0).color(PURPLE))
    d.add(elm.SourceI().at((w + 3.4, h * 0.2)).up().length(h * 0.6).label("test I", loc="bottom", color=PURPLE).color(PURPLE))
    harrow(d, h * 0.8 + 0.45, w + 3.0, w + 1.8, "I in", PURPLE)
    title(d, (w + 3.4) / 2, -0.8, "find the voltage V that the test current needs: Rth = V / I", color=PURPLE)
    save("ec4-test-source", d)


def _dep_thev_panel(d, x0, src_on):
    P = (x0 + U, U)
    isrc(d, x0, 0, "5 A", on=src_on, loc="top")
    d.add(elm.Line().at((x0, U)).right().length(U))
    d.add(elm.Dot().at(P).label("P", loc="top"))
    d.add(elm.Resistor().at(P).down().length(U).label("10 Ω", loc="bottom"))
    d.add(elm.Resistor().at(P).right().length(2.2).label("2 Ω"))
    d.add(elm.SourceControlledV().at((P[0] + 2.2, U)).right().length(2.2).label("3 ix"))
    d.add(elm.Dot(open=True).at((P[0] + 4.4, U)).label("a", loc="right"))
    d.add(elm.Line().at((x0, 0)).right().length(U + 4.4))
    d.add(elm.Dot(open=True).at((P[0] + 4.4, 0)).label("b", loc="right"))


def dep_thevenin():
    d = D()
    _dep_thev_panel(d, 0, True)
    varrow(d, U - 0.55, U - 0.55, 0.55, "all 5 A", BLUE)
    lab(d, U + 3.3, U - 0.8, "ix = 0, so 3 ix = 0", color=GRAY)
    title(d, 3.6, -0.9, "open circuit: Vth = 5 × 10 = 50 V", color=BLUE)
    lab(d, 9.4, 1.3, "→", size=22)
    x = 11.4
    _dep_thev_panel(d, x, False)
    harrow(d, U + 0.4, x + U + 5.8, x + U + 4.7, "test I", PURPLE)
    varrow(d, x + U - 0.55, U - 0.55, 0.55, "I", PURPLE)
    lab(d, x + U + 3.3, U - 0.8, "ix = I", color=PURPLE)
    title(d, x + 3.6, -0.9, "test: V = 2I + 3I + 10I = 15I, Rth = 15 Ω", color=PURPLE)
    save("ec4-dep-thevenin", d)


def opamp_cs():
    d = D()
    op = d.add(elm.Opamp(leads=True).at((8.0, 0)).right().anchor("in1").flip())
    # + input (now on top) from the divider
    d.add(elm.Line().at(op.in2).left().length(3.6))
    nd = d.here
    d.add(elm.Dot())
    d.add(elm.Resistor().at(nd).left().length(2.4).label("R1", loc="bottom"))
    vs = d.here
    yg = op.in1[1] - 3.2
    d.add(elm.SourceV().at((vs[0], yg)).up().toy(nd[1]).label("V", loc="top"))
    d.add(elm.Resistor().at(nd).down().toy(yg).label("R2", loc="bottom"))
    d.add(elm.Line().at((vs[0], yg)).right().length(2.4))
    d.add(elm.Ground().at((nd[0], yg)))
    # - input (now below): r to ground, and the load in the feedback path
    d.add(elm.Line().at(op.in1).left().length(0.8))
    nm = d.here
    d.add(elm.Dot())
    d.add(elm.Line().at(nm).left().length(1.1))
    k = d.here
    d.add(elm.Resistor().at(k).down().toy(yg).label("r", loc="top"))
    d.add(elm.Ground().at((k[0], yg)))
    d.add(elm.Line().at(nm).down().length(1.7))
    bot = d.here
    d.add(elm.Resistor().at(bot).right().tox(op.out[0] + 0.8).label("load", loc="bottom", color=GREEN).color(GREEN))
    d.add(elm.Line().up().toy(op.out[1]))
    d.add(elm.Line().left().tox(op.out[0]))
    lab(d, nm[0] + 0.2, nm[1] - 0.45, "V+", color=ORANGE, halign="left")
    lab(d, nd[0] - 0.4, nd[1] + 0.5, "V+ = V × R2 / (R1 + R2)", color=ORANGE)
    harrow(d, bot[1] - 0.95, op.out[0] + 0.4, bot[0] + 0.4, "I", GREEN, above=False)
    varrow(d, k[0] + 0.55, yg + 1.0, yg + 0.2, "I", GREEN, side="right")
    title(d, 5.5, yg - 1.3, "I = V+ / r flows through the load whatever the load is: a current source", color=GREEN)
    save("ec4-opamp-cs", d)


# ---------------- lesson 5: maximum power ----------------

def _mpt_panel(d, x0, kind):
    d.add(elm.SourceV().at((x0, 0)).up().length(U).label("12 V", loc="top"))
    d.add(elm.Resistor().at((x0, U)).right().length(U).label("Rs = 3 Ω"))
    d.add(elm.Line().at((x0, 0)).right().length(U))
    if kind == "short":
        d.add(elm.Line().at((x0 + U, U)).down().length(U).color(RED))
        lab(d, x0 + U + 0.3, U / 2, "RL = 0", color=RED, halign="left")
    elif kind == "match":
        d.add(elm.Resistor().at((x0 + U, U)).down().length(U).label("RL = 3 Ω", loc="bottom", color=GREEN).color(GREEN))
    else:
        d.add(elm.Line().at((x0 + U, U)).down().length(0.6))
        d.add(elm.Line().at((x0 + U, 0)).up().length(0.6))
        d.add(elm.Dot(open=True).at((x0 + U, U - 0.6)))
        d.add(elm.Dot(open=True).at((x0 + U, 0.6)))
        lab(d, x0 + U + 0.3, U / 2, "RL = ∞", color=RED, halign="left")


def mpt_extremes():
    d = D()
    rows = [("short", ["I = 12 / 3 = 4 A", "V = 0", "P = 0"], RED),
            ("match", ["I = 12 / 6 = 2 A", "V = 6 V", "P = 12 W (most)"], GREEN),
            ("open", ["I = 0", "V = 12 V", "P = 0"], RED)]
    x = 0.0
    for kind, txt, col in rows:
        _mpt_panel(d, x, kind)
        for k, t in enumerate(txt):
            lab(d, x + U / 2, -0.8 - 0.5 * k, t, color=col if k == 2 else None)
        x += 7.4
    save("ec4-mpt-extremes", d)


FIGS = {
    "ec4-kill-sources": kill_sources,
    "ec4-super-split": super_split,
    "ec4-reciprocity": reciprocity,
    "ec4-transform": transform,
    "ec4-transform-steps": transform_steps,
    "ec4-redundant": redundant,
    "ec4-thevenin-steps": thevenin_steps,
    "ec4-norton-steps": norton_steps,
    "ec4-bridge-thevenin": bridge_thevenin,
    "ec4-dep-keep": dep_keep,
    "ec4-test-source": test_source,
    "ec4-dep-thevenin": dep_thevenin,
    "ec4-opamp-cs": opamp_cs,
    "ec4-mpt-extremes": mpt_extremes,
}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
