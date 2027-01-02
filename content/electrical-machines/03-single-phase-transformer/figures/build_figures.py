"""Concept figures for Electrical Machines Ch 3 (single-phase transformer). Run: python3 build_figures.py [keys]
Lines and text use currentColor (day and night mode); soft fills mark copper and iron."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from svgkit import arrow_head, drawing_svg, plot, svg, text  # noqa: E402

import schemdraw  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))
L = 'stroke="currentColor" fill="none" stroke-width="1.6"'
CU = 'fill="#d9822b" fill-opacity="0.55" stroke="currentColor" stroke-width="1"'
CU2 = 'fill="#2f6bff" fill-opacity="0.35" stroke="currentColor" stroke-width="1"'
IRON = 'fill="currentColor" fill-opacity="0.12" stroke="currentColor" stroke-width="1.4"'
DASH = 'stroke="currentColor" fill="none" stroke-width="1.3" stroke-dasharray="6 4"'
BLUE = "#2f6bff"
RED = "#e5484d"
GREEN = "#1f9d55"
PURPLE = "#8e4ec6"


def write(name, content):
    with open(os.path.join(OUT, name + ".svg"), "w") as f:
        f.write(content)


def line(x1, y1, x2, y2, attrs=L):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {attrs}/>'


def rect(x, y, w, h, attrs):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" {attrs}/>'


def vec(x1, y1, x2, y2, color="currentColor", width=2.2, dash=False, head=9):
    """A phasor: line with an arrow head at (x2, y2), any angle."""
    d = ' stroke-dasharray="6 4"' if dash else ""
    ang = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - head * math.cos(ang), y2 - head * math.sin(ang)
    px, py = -math.sin(ang) * head * 0.45, math.cos(ang) * head * 0.45
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{color}" stroke-width="{width}"{d}/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{color}"/>')


def ctext(x, y, s, color, size=13, anchor="middle", italic=True):
    st = ' font-style="italic"' if italic else ""
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" dominant-baseline="middle" '
            f'fill="{color}"{st}>{s}</text>')


def holed(x, y, w, h, holes, attrs):
    """Rectangle of iron with rectangular windows cut out (even-odd fill)."""
    d = f"M{x},{y} h{w} v{h} h{-w} Z"
    for (hx, hy, hw, hh) in holes:
        d += f" M{hx},{hy} h{hw} v{hh} h{-hw} Z"
    return f'<path d="{d}" fill-rule="evenodd" {attrs}/>'


def coil(x, y0, y1, w, turns, attrs):
    """Winding drawn as a stack of copper bars on a limb (x = limb centre)."""
    out = []
    h = (y1 - y0) / turns
    for i in range(turns):
        out.append(rect(x - w / 2, y0 + i * h + 1, w, h - 2, attrs))
    return "".join(out)


# ---------------- 1. construction: core type and shell type ----------------
def fig_construction():
    g = []
    # (a) core type
    ox, oy = 40, 40
    W, H, t = 260, 200, 36
    g.append(holed(ox, oy, W, H, [(ox + t, oy + t, W - 2 * t, H - 2 * t)], IRON))
    # flux loop
    fx0, fy0, fx1, fy1 = ox + t / 2, oy + t / 2, ox + W - t / 2, oy + H - t / 2
    g.append(f'<rect x="{fx0}" y="{fy0}" width="{fx1 - fx0}" height="{fy1 - fy0}" {DASH}/>')
    g.append(arrow_head((fx0 + fx1) / 2 + 4, fy0, "right", 8))
    g.append(arrow_head((fx0 + fx1) / 2 - 4, fy1, "left", 8))
    g.append(arrow_head(fx1, (fy0 + fy1) / 2 + 4, "down", 8))
    g.append(arrow_head(fx0, (fy0 + fy1) / 2 - 4, "up", 8))
    g.append(text((fx0 + fx1) / 2, fy0 - 26, "mutual flux φ (in the iron)", size=12))
    # windings
    g.append(coil(ox + t / 2, oy + t + 14, oy + H - t - 14, t + 22, 7, CU))
    g.append(coil(ox + W - t / 2, oy + t + 6, oy + H - t - 6, t + 22, 11, CU2))
    # leads
    for yy in (oy + t + 20, oy + H - t - 20):
        g.append(line(ox - 11, yy, ox - 34, yy, 'stroke="currentColor" stroke-width="1.4"'))
        g.append(line(ox + W + 11, yy, ox + W + 34, yy, 'stroke="currentColor" stroke-width="1.4"'))
    g.append(text(ox - 40, oy + H / 2 - 10, "AC", size=12, anchor="end"))
    g.append(text(ox - 40, oy + H / 2 + 8, "supply V₁", size=12, anchor="end"))
    g.append(text(ox + W + 40, oy + H / 2 - 10, "to", size=12, anchor="start"))
    g.append(text(ox + W + 40, oy + H / 2 + 8, "load V₂", size=12, anchor="start"))
    g.append(text(ox + t / 2, oy + H + 18, "primary N₁", size=12))
    g.append(text(ox + W - t / 2, oy + H + 18, "secondary N₂", size=12))
    g.append(text(ox + W / 2, oy + H / 2 - 8, "window", size=11))
    g.append(text(ox + W / 2, oy + H / 2 + 8, "(air)", size=11))
    g.append(text(ox + W / 2, oy + H + 46, "(a) Core type: windings on the two limbs", size=13, weight="600"))

    # (b) shell type
    ox, oy = 520, 40
    W, H, t = 260, 200, 30
    cw = 2 * t
    wx0 = ox + t
    wx1 = ox + W / 2 - cw / 2
    g.append(holed(ox, oy, W, H, [(wx0, oy + t, wx1 - wx0, H - 2 * t), (ox + W / 2 + cw / 2, oy + t, wx1 - wx0, H - 2 * t)], IRON))
    cx = ox + W / 2
    # both windings on the central limb (LV inside, HV outside), shown as bars either side
    for s in (-1, 1):
        g.append(coil(cx + s * (cw / 2 + 9), oy + t + 8, oy + H - t - 8, 14, 9, CU))
        g.append(coil(cx + s * (cw / 2 + 25), oy + t + 8, oy + H - t - 8, 14, 9, CU2))
    # flux: down the centre, splitting left and right
    for s in (-1, 1):
        x_out = ox + (t / 2 if s < 0 else W - t / 2)
        pts = [(cx + s * 6, oy + t / 2 + 4), (cx + s * 6, oy + H - t / 2), (x_out, oy + H - t / 2), (x_out, oy + t / 2), (cx + s * 6, oy + t / 2)]
        g.append('<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" {DASH}/>')
        g.append(arrow_head(x_out, oy + H / 2 - 4, "up", 8))
    g.append(arrow_head(cx, oy + H / 2 + 4, "down", 8))
    g.append(text(cx, oy - 14, "φ splits: φ/2 returns through each outer limb", size=12))
    g.append(text(ox + W / 2, oy + H + 18, "both windings on the central limb", size=12))
    g.append(text(ox + W / 2, oy + H + 46, "(b) Shell type: core surrounds the windings", size=13, weight="600"))
    # legend
    g.append(rect(310, 312, 16, 12, CU) + text(332, 318, "LV winding", size=12, anchor="start"))
    g.append(rect(440, 312, 16, 12, CU2) + text(462, 318, "HV winding", size=12, anchor="start"))
    g.append(rect(560, 312, 16, 12, IRON) + text(582, 318, "laminated iron core", size=12, anchor="start"))
    # 60 px more on the left for "AC supply V₁"
    write("em3-construction", svg(880, 335, '<g transform="translate(60 0)">', *g, "</g>"))


# ---------------- 2. no-load phasor diagram ----------------
def fig_noload_phasor():
    g = []
    ox, oy = 210, 190
    g.append(vec(ox, oy, ox + 250, oy, color="currentColor"))
    g.append(ctext(ox + 262, oy, "φ (reference)", "currentColor", anchor="start"))
    g.append(vec(ox, oy, ox + 140, oy, color=BLUE, width=2.6))
    g.append(ctext(ox + 120, oy + 16, "Iμ", BLUE))
    g.append(vec(ox, oy, ox, oy - 150, color=RED))
    g.append(ctext(ox - 12, oy - 158, "V₁ = −E₁", RED, anchor="end"))
    g.append(vec(ox, oy, ox, oy + 130, color=PURPLE))
    g.append(ctext(ox + 10, oy + 136, "E₁ (lags φ by 90°)", PURPLE, anchor="start"))
    g.append(vec(ox - 6, oy, ox - 6, oy + 95, color=PURPLE, dash=True))
    g.append(ctext(ox - 14, oy + 100, "E₂", PURPLE, anchor="end"))
    g.append(vec(ox, oy, ox, oy - 40, color=GREEN, width=3))
    g.append(ctext(ox - 10, oy - 30, "Iw", GREEN, anchor="end"))
    g.append(vec(ox, oy, ox + 140, oy - 40, color="currentColor", width=2.6))
    g.append(ctext(ox + 150, oy - 46, "I₀", "currentColor", anchor="start"))
    g.append(line(ox, oy - 40, ox + 140, oy - 40, DASH))
    g.append(line(ox + 140, oy, ox + 140, oy - 40, DASH))
    # angle phi0 between V1 and I0
    r = 58
    a0, a1 = math.radians(90), math.atan2(40, 140)
    pts = [(ox + r * math.cos(a0 + (a1 - a0) * i / 20), oy - r * math.sin(a0 + (a1 - a0) * i / 20)) for i in range(21)]
    g.append('<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '" stroke="currentColor" fill="none" stroke-width="1.2"/>')
    g.append(ctext(ox + 46, oy - 66, "φ₀", "currentColor", size=13))
    g.append(text(470, 300, "I₀ lags V₁ by nearly 90° → no-load pf is very low", size=12, anchor="middle"))
    g.append(text(470, 320, "(Iμ is much bigger than Iw)", size=12, anchor="middle"))
    write("em3-noload-phasor", svg(620, 340, *g))


# ---------------- 3. inrush: switching at voltage max vs voltage zero ----------------
def fig_inrush():
    n = 200
    T = 2.0
    # flux phi = -cos(wt) at steady state for v = sin(wt); switched at t=0 with phi starting at 0
    w = 2 * math.pi
    v_zero = [(T * i / n, math.sin(w * T * i / n)) for i in range(n + 1)]
    phi_zero = [(T * i / n, 1 - math.cos(w * T * i / n)) for i in range(n + 1)]
    v_max = [(T * i / n, math.cos(w * T * i / n)) for i in range(n + 1)]
    phi_max = [(T * i / n, math.sin(w * T * i / n)) for i in range(n + 1)]
    yt = [(1, "φm"), (2, "2φm"), (-1, "−φm")]
    a = plot([phi_max], dashed=[v_max], xmax=T, ymin=-1.3, ymax=2.3, w=360, h=220, xlabel="t", ylabel="φ",
             yticks=yt, ox=0, oy=0, notes=[(0.55, 1.6, "flux swings ±φm: normal", "start")])
    b = plot([phi_zero], dashed=[v_zero], xmax=T, ymin=-1.3, ymax=2.3, w=360, h=220, xlabel="t", ylabel="φ",
             yticks=yt, ox=400, oy=0, guides=[((0, 2), (T, 2))], notes=[(0.6, 2.18, "flux reaches 2φm → core saturates", "start")])
    g = [a, b,
         text(190, 240, "(a) Switched on at voltage maximum", size=13, weight="600"),
         text(190, 258, "no inrush", size=12),
         text(590, 240, "(b) Switched on at voltage zero", size=13, weight="600"),
         text(590, 258, "doubling effect → huge inrush current", size=12),
         text(400, 282, "solid line = core flux φ;   dashed line = applied voltage v", size=12)]
    write("em3-inrush", svg(800, 296, *g))


# ---------------- 4. equivalent circuits (schemdraw) ----------------
def fig_exact_circuit():
    d = schemdraw.Drawing(show=False, unit=2.0)
    d.config(fontsize=13)
    d += (s := elm.Dot(open=True).label("V₁", loc="left"))
    d += elm.Resistor().right().label("R₁")
    d += elm.Inductor2(loops=2).right().label("X₁")
    d += (j := elm.Dot())
    d += elm.Resistor().right().label("R₂′")
    d += elm.Inductor2(loops=2).right().label("X₂′")
    d += (o := elm.Dot(open=True).label("V₂′", loc="right"))
    d += elm.Line().at(j.center).down().length(0.6)
    d += (k := elm.Dot())
    d += elm.Line().left().length(1.2)
    d += elm.Resistor().down().label("R₀\ncore loss", loc="top")
    d += elm.Line().right().length(2.4)
    d += elm.Line().at(k.center).right().length(1.2)
    d += elm.Inductor2(loops=3).down().label("X₀\nmagnetising", loc="bottom")
    d += (m := elm.Dot())
    d += elm.Line().at((s.center[0], m.center[1])).right().tox(o.center)
    d += elm.Dot(open=True).at((s.center[0], m.center[1]))
    d += elm.Dot(open=True).at((o.center[0], m.center[1]))
    d += elm.Line().at((k.center[0] - 1.2, m.center[1])).right().length(1.2)
    d += elm.Label().at((s.center[0] + 1.6, 0.9)).label("I₁ →")
    d += elm.Label().at((o.center[0] - 1.6, 0.9)).label("I₂′ →")
    d += elm.Label().at((j.center[0] - 0.45, -0.35)).label("I₀ ↓", fontsize=12)
    write("em3-exact-circuit", drawing_svg(d))


def fig_approx_circuit():
    d = schemdraw.Drawing(show=False, unit=2.0)
    d.config(fontsize=13)
    d += (s := elm.Dot(open=True).label("V₁", loc="left"))
    d += elm.Line().right().length(1.0)
    d += (j := elm.Dot())
    d += elm.Line().right().length(0.6)
    d += elm.Resistor().right().label("R₀₁ = R₁ + R₂′")
    d += elm.Line().right().length(0.8)
    d += elm.Inductor2(loops=2).right().label("X₀₁ = X₁ + X₂′", loc="bottom")
    d += elm.Line().right().length(0.4)
    d += (o := elm.Dot(open=True).label("V₂′", loc="right"))
    d += elm.Line().at(j.center).down().length(0.4)
    d += (k := elm.Dot())
    d += elm.Line().left().length(0.8)
    d += elm.Resistor().down().label("R₀", loc="top")
    d += elm.Line().right().length(1.6)
    d += elm.Line().at(k.center).right().length(0.8)
    d += elm.Inductor2(loops=3).down().label("X₀", loc="bottom")
    d += (m := elm.Dot())
    d += elm.Line().at((s.center[0], m.center[1])).right().tox(o.center)
    d += elm.Dot(open=True).at((s.center[0], m.center[1]))
    d += elm.Dot(open=True).at((o.center[0], m.center[1]))
    d += elm.Line().at((k.center[0] - 0.8, m.center[1])).right().length(0.8)
    d += elm.Label().at((s.center[0] + 2.6, m.center[1] - 0.6)).label("shunt branch moved to the supply terminals")
    write("em3-approx-circuit", drawing_svg(d))


# ---------------- 5. OC and SC test circuits ----------------
def meter_box(d, label):
    d += elm.RBox(w=0.8, h=0.55).right().length(1.4).label(label, loc="center")


def fig_oc_test():
    d = schemdraw.Drawing(show=False, unit=2.0)
    d.config(fontsize=12)
    d += (src := elm.SourceSin().up())
    d += elm.Label().at((src.center[0] - 1.3, src.center[1])).label("rated V\non LV side")
    d += elm.Line().right().length(0.4)
    d += elm.MeterA().right()
    meter_box(d, "W")
    d += (t := elm.Dot())
    d += elm.Line().right().length(2.2)
    d += (tr := elm.Transformer(t1=4, t2=6).anchor("p1").right())
    d += elm.Line().at(tr.p2).left().tox(src.start)
    d += elm.Line().up().toy(src.start)
    d += elm.MeterV().at((t.center[0] + 1.0, t.center[1])).down().toy(tr.p2)
    d += elm.Dot()
    d += elm.Dot().at((t.center[0] + 1.0, t.center[1]))
    d += elm.Line().at(tr.s1).right().length(0.8)
    d += elm.Dot(open=True)
    d += elm.Line().at(tr.s2).right().length(0.8)
    d += elm.Dot(open=True)
    d += elm.Label().at((tr.s1[0] + 1.6, (tr.s1[1] + tr.s2[1]) / 2)).label("HV side\nleft open")
    d += elm.Label().at(((tr.p1[0] + tr.s1[0]) / 2, tr.s2[1] - 0.9)).label("W reads iron loss")
    write("em3-oc-test", drawing_svg(d))


def fig_sc_test():
    d = schemdraw.Drawing(show=False, unit=2.0)
    d.config(fontsize=12)
    d += (src := elm.SourceSin().up())
    d += elm.Label().at((src.center[0] - 1.5, src.center[1])).label("5–10 % of\nrated V,\non HV side")
    d += elm.Line().right().length(0.4)
    d += elm.MeterA().right()
    meter_box(d, "W")
    d += (t := elm.Dot())
    d += elm.Line().right().length(2.2)
    d += (tr := elm.Transformer(t1=6, t2=4).anchor("p1").right())
    d += elm.Line().at(tr.p2).left().tox(src.start)
    d += elm.Line().up().toy(src.start)
    d += elm.MeterV().at((t.center[0] + 1.0, t.center[1])).down().toy(tr.p2)
    d += elm.Dot()
    d += elm.Dot().at((t.center[0] + 1.0, t.center[1]))
    d += elm.Line().at(tr.s1).right().length(0.8)
    d += elm.Line().down().toy(tr.s2).linewidth(4)
    d += elm.Line().left().tox(tr.s2)
    d += elm.Label().at((tr.s1[0] + 2.4, (tr.s1[1] + tr.s2[1]) / 2)).label("LV side shorted\nby a thick link")
    d += elm.Label().at(((tr.p1[0] + tr.s1[0]) / 2, tr.s2[1] - 0.9)).label("W reads copper loss at rated current")
    write("em3-sc-test", drawing_svg(d))


# ---------------- 6. on-load phasor diagram (lagging pf) ----------------
def fig_load_phasor():
    g = []
    ox, oy = 60, 110
    V2 = 330
    phi = math.radians(37)
    IR, IX = 46, 78
    # I2 lagging
    Il = 120
    g.append(vec(ox, oy, ox + Il * math.cos(phi), oy + Il * math.sin(phi), color=BLUE))
    g.append(ctext(ox + Il * math.cos(phi) + 6, oy + Il * math.sin(phi) + 14, "I₂ (lagging)", BLUE, anchor="start"))
    # V2
    g.append(vec(ox, oy, ox + V2, oy, color="currentColor"))
    g.append(ctext(ox + V2 / 2, oy + 18, "V₂", "currentColor"))
    # IR parallel to I
    x1, y1 = ox + V2, oy
    x2, y2 = x1 + IR * math.cos(phi), y1 + IR * math.sin(phi)
    g.append(vec(x1, y1, x2, y2, color=GREEN))
    g.append(ctext(x2 + 8, y2 + 6, "I₂R (along I₂)", GREEN, anchor="start", size=12))
    # IX perpendicular (leads I by 90deg): direction (sin phi, -cos phi)
    x3, y3 = x2 + IX * math.sin(phi), y2 - IX * math.cos(phi)
    g.append(vec(x2, y2, x3, y3, color=RED))
    g.append(ctext(x3 + 8, y3 + 22, "I₂X (90° ahead of I₂)", RED, anchor="start", size=12))
    # E2
    g.append(vec(ox, oy, x3, y3, color=PURPLE, width=2.6))
    g.append(ctext((ox + x3) / 2 - 10, (oy + y3) / 2 - 14, "E₂ (no-load voltage)", PURPLE))
    # arc from E2 tip down to the V2 line, to show the drop
    r = math.hypot(x3 - ox, y3 - oy)
    a_e = math.atan2(oy - y3, x3 - ox)
    pts = [(ox + r * math.cos(a_e * (1 - i / 20)), oy - r * math.sin(a_e * (1 - i / 20))) for i in range(21)]
    g.append('<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" {DASH}/>')
    g.append(line(ox + V2, oy - 6, ox + V2, oy + 6, 'stroke="currentColor" stroke-width="1.4"'))
    g.append(line(ox + r, oy - 6, ox + r, oy + 6, 'stroke="currentColor" stroke-width="1.4"'))
    g.append(ctext((ox + V2 + ox + r) / 2, oy - 18, "drop", "currentColor", size=12, italic=False))
    # angle phi
    rr = 50
    pts = [(ox + rr * math.cos(phi * i / 12), oy + rr * math.sin(phi * i / 12)) for i in range(13)]
    g.append('<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + '" stroke="currentColor" fill="none" stroke-width="1.2"/>')
    g.append(ctext(ox + 62, oy + 20, "φ", "currentColor", size=13))
    g.append(text(300, 228, "E₂ − V₂ ≈ I₂R cos φ + I₂X sin φ  (the drop that regulation measures)", size=12))
    write("em3-load-phasor", svg(620, 244, *g))


# ---------------- 7. losses and efficiency vs load ----------------
def fig_efficiency():
    Pi, Pc = 0.625, 2.5  # iron loss and full-load copper loss (scaled units); they meet at half load
    xs = [i / 100 for i in range(0, 121)]
    iron = [(x, Pi) for x in xs]
    cu = [(x, Pc * x * x) for x in xs]
    S = 40.0
    eta = [(x, 4.2 + 2.8 * ((S * x) / (S * x + Pi + Pc * x * x) - 0.80) / 0.17) for x in xs if x > 0.03]
    eta = [(x, y) for x, y in eta if y >= 4.0]
    a = plot([iron, cu, eta], xmax=1.2, ymin=0, ymax=7.4, w=560, h=300, xlabel="load (fraction of full load)", ylabel="",
             xticks=[(0.5, "½"), (1.0, "full")], yticks=[], guides=[((0.5, 0), (0.5, 7.0))],
             notes=[(1.22, Pi, "iron loss (constant)", "start"), (1.22, Pc * 1.44, "copper loss (grows as load²)", "start"),
                    (0.53, 7.25, "η highest here, where the two losses are equal", "start"), (1.22, 6.3, "efficiency η", "start")])
    write("em3-efficiency", svg(600, 310, a))


FIGS = {
    "em3-construction": fig_construction,
    "em3-noload-phasor": fig_noload_phasor,
    "em3-inrush": fig_inrush,
    "em3-exact-circuit": fig_exact_circuit,
    "em3-approx-circuit": fig_approx_circuit,
    "em3-oc-test": fig_oc_test,
    "em3-sc-test": fig_sc_test,
    "em3-load-phasor": fig_load_phasor,
    "em3-efficiency": fig_efficiency,
}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
