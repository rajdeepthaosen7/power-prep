"""More concept figures for Electrical Machines Ch 3 (single-phase transformer), added in the Dec 2026 rewrite.
Run: python3 build_concepts.py [keys]. Lines and text use currentColor (day and night mode); colours carry meaning:
blue = flux / magnetising, green = in phase with the voltage (loss / resistance), red = reactive drop,
purple = induced or source voltage, orange = copper (windings)."""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, arrow_head, axes, circle, cline,  # noqa: E402
                    coil_h, coil_v, curve, dot, lines, note, path, poly, polygon, rbox, resistor_h, resistor_v, svg,
                    tbox, vec, writer)
from figkit import ctext as _ctext  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))
write = writer(OUT)
IRON_FILL = 0.12


def ct(x, y, s, color=CC, size=13, anchor="middle", italic=True, weight=None):
    return _ctext(x, y, s, color, size, anchor=anchor, italic=italic, weight=weight)


def pol(cx, cy, r, deg):
    a = math.radians(deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)


def arc(cx, cy, r, d0, d1, color=CC, width=1.2):
    pts = [pol(cx, cy, r, d0 + (d1 - d0) * k / 24) for k in range(25)]
    return poly(pts, color, width)


def holed(x, y, w, h, holes, op=IRON_FILL):
    d = f"M{x},{y} h{w} v{h} h{-w} Z"
    for (hx, hy, hw, hh) in holes:
        d += f" M{hx},{hy} h{hw} v{hh} h{-hw} Z"
    return (f'<path d="{d}" fill-rule="evenodd" fill="currentColor" fill-opacity="{op}" '
            f'stroke="currentColor" stroke-width="1.4"/>')


def winding(xc, y0, y1, w, n, color):
    out = []
    h = (y1 - y0) / n
    for i in range(n):
        out.append(rbox(xc - w / 2, y0 + i * h + 1, xc + w / 2, y0 + (i + 1) * h - 1, CC, color, 0.5, width=1))
    return "".join(out)


def J(*parts):
    return "\n".join(parts)


# ===================================================================== lesson 1
def fig_working_chain():
    o = []
    ox, oy, W, H, t = 85, 50, 240, 190, 34
    o.append(holed(ox, oy, W, H, [(ox + t, oy + t, W - 2 * t, H - 2 * t)]))
    fx0, fy0, fx1, fy1 = ox + t / 2, oy + t / 2, ox + W - t / 2, oy + H - t / 2
    o.append(rbox(fx0, fy0, fx1, fy1, BLUE, dash="6 4", width=1.6))
    o.append(arrow_head((fx0 + fx1) / 2 + 4, fy0, "right", 8))
    o.append(arrow_head((fx0 + fx1) / 2 - 4, fy1, "left", 8))
    o.append(ct((fx0 + fx1) / 2, oy - 14, "flux φ goes round the iron", BLUE, 12, italic=False))
    o.append(winding(ox + t / 2, oy + t + 14, oy + H - t - 14, t + 20, 6, ORANGE))
    o.append(winding(ox + W - t / 2, oy + t + 8, oy + H - t - 8, t + 20, 9, ORANGE))
    for yy in (oy + t + 22, oy + H - t - 22):
        o.append(cline(ox - 10, yy, ox - 30, yy))
        o.append(cline(ox + W + 10, yy, ox + W + 30, yy))
    o.append(lines(ox - 4, oy + H + 18, ["primary, N₁ turns", "(to the supply)"], 12))
    o.append(lines(ox + W + 4, oy + H + 18, ["secondary, N₂ turns", "(to the load)"], 12))
    # chain of boxes on the right
    bx0, bx1 = 420, 820
    rows = [
        ("1. AC voltage V₁ is applied to the primary", PURPLE),
        ("2. A small current flows in N₁ turns", ORANGE),
        ("3. It sets up an alternating flux φ in the core", BLUE),
        ("4. The same φ passes through every turn of both", BLUE),
        ("5. Each turn gets the same emf, dφ/dt", PURPLE),
        ("6. E₁ = N₁ × (emf per turn), E₂ = N₂ × (emf per turn)", PURPLE),
    ]
    y = 34
    for k, (s, col) in enumerate(rows):
        o.append(tbox(bx0, y, bx1, y + 30, [s], col, col, 12))
        if k < len(rows) - 1:
            o.append(vec((bx0 + bx1) / 2, y + 30, (bx0 + bx1) / 2, y + 44, CC, 1.4, head=6))
        y += 44
    o.append(note(620, y + 8, "The only link between the two windings is the flux.", 12, weight="600"))
    write("em3-working-chain", svg(850, 320, J(*o)))


def fig_vf_area():
    o = []
    panels = [
        ("(a) 230 V, 50 Hz", 1.0, 1.0, "area A → flux swings ±φm", GREEN),
        ("(b) 230 V, 25 Hz", 1.0, 2.0, "area 2A → flux doubles!", RED),
        ("(c) 115 V, 25 Hz", 0.5, 2.0, "area A again → same flux", GREEN),
    ]
    for k, (title, vm, half, msg, col) in enumerate(panels):
        ox = 30 + k * 280
        X, Y, parts = axes(ox, 60, 220, 150, 0, 2.2, -0.2, 1.1, "t", "v")
        o.extend(parts)
        pts = curve(lambda t, vm=vm, half=half: vm * math.sin(math.pi * t / half), 0, half, X, Y)
        o.append(polygon(pts + [(X(half), Y(0)), (X(0), Y(0))], col, col, 0.22, 1.0))
        o.append(poly(pts, col, 2.2))
        o.append(cline(X(1.0), Y(0) - 3, X(1.0), Y(0) + 3))
        o.append(note(X(1.0), Y(0) + 14, "10 ms", 11))
        if half > 1.5:
            o.append(cline(X(2.0), Y(0) - 3, X(2.0), Y(0) + 3))
            o.append(note(X(2.0), Y(0) + 14, "20 ms", 11))
        o.append(note(ox + 110, 34, title, 13, weight="600"))
        o.append(note(ox + 110, 248, msg, 12, color=col, weight="600"))
    o.append(note(430, 284, "Flux change in a half cycle = (area under the voltage curve) ÷ N.", 12))
    o.append(note(430, 302, "Halve f and the half cycle lasts twice as long, so the same voltage piles up twice the flux.", 12))
    write("em3-vf-area", svg(860, 318, J(*o)))


def _sat(i):
    """Normalised flux for a normalised magnetising current (a soft-saturating curve)."""
    return math.tanh(1.6 * i) * 1.05


def _inv_sat(f):
    lo, hi = 0.0, 6.0
    for _ in range(60):
        m = (lo + hi) / 2
        if _sat(m) < f:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def fig_vf_saturation():
    o = []
    X, Y, parts = axes(70, 40, 460, 230, 0, 3.0, 0, 1.15, "magnetising current (peak)", "flux φ")
    o.extend(parts)
    o.append(poly(curve(_sat, 0, 3.0, X, Y), CC, 2.2))
    for f, col, lab in ((0.85, GREEN, "normal V/f: φm just below the knee"), (1.02, RED, "V/f raised by 20 %: φm deep in saturation")):
        i = _inv_sat(f)
        o.append(cline(X(0), Y(f), X(i), Y(f), col, 1.2, "5 4"))
        o.append(cline(X(i), Y(f), X(i), Y(0), col, 1.2, "5 4"))
        o.append(dot(X(i), Y(f), 4, col))
        o.append(note(X(i) + 14, Y(f) + (16 if f < 0.9 else -14), lab, 12, "start", col))
    i1, i2 = _inv_sat(0.85), _inv_sat(1.02)
    o.append(note(X(i1), Y(0) + 16, "small", 11, color=GREEN))
    o.append(note(X(i2), Y(0) + 16, "about twice as big", 11, color=RED))
    o.append(note(320, 336, "20 % more flux needs about twice the peak current (in a real core often more): the iron is saturating.", 12))
    write("em3-vf-saturation", svg(660, 350, J(*o)))


# ===================================================================== lesson 2
def fig_noload_steps():
    o = []
    titles = ["Step 1: flux first, Iμ with it", "Step 2: emfs 90° behind φ, V₁ 90° ahead",
              "Step 3: Iw along V₁, add to get I₀"]
    for k in range(3):
        ox, oy = 70 + k * 290, 170
        o.append(note(ox + 70, 24, titles[k], 12, weight="600"))
        o.append(vec(ox, oy, ox + 190, oy, BLUE, 2.0))
        o.append(ct(ox + 196, oy - 12, "φ", BLUE, 13, "start"))
        o.append(vec(ox, oy, ox + 110, oy, BLUE, 3.0))
        o.append(ct(ox + 100, oy + 16, "Iμ", BLUE, 13))
        if k >= 1:
            o.append(vec(ox, oy, ox, oy + 110, PURPLE, 2.0))
            o.append(ct(ox + 8, oy + 104, "E₁", PURPLE, 13, "start"))
            o.append(vec(ox - 7, oy, ox - 7, oy + 72, PURPLE, 1.6, dash=True))
            o.append(ct(ox - 14, oy + 70, "E₂", PURPLE, 13, "end"))
            o.append(vec(ox, oy, ox, oy - 125, RED, 2.0))
            o.append(ct(ox - 8, oy - 128, "V₁ = −E₁", RED, 13, "end"))
        if k == 2:
            o.append(vec(ox, oy, ox, oy - 34, GREEN, 3.0))
            o.append(ct(ox - 8, oy - 26, "Iw", GREEN, 13, "end"))
            o.append(cline(ox, oy - 34, ox + 110, oy - 34, CC, 1, "4 3"))
            o.append(cline(ox + 110, oy, ox + 110, oy - 34, CC, 1, "4 3"))
            o.append(vec(ox, oy, ox + 110, oy - 34, CC, 2.4))
            o.append(ct(ox + 118, oy - 40, "I₀", CC, 13, "start"))
            o.append(arc(ox, oy, 54, 90, math.degrees(math.atan2(34, 110))))
            o.append(ct(ox + 40, oy - 64, "φ₀", CC, 13))
    o.append(note(450, 318, "I₀ ends up nearly 90° behind V₁, because Iμ (blue) is much longer than Iw (green).", 12))
    write("em3-noload-steps", svg(900, 334, J(*o)))


def fig_noload_circuit():
    o = []
    xs, top, bot = 60, 50, 210
    o.append(circle(xs, (top + bot) / 2, 20))
    o.append(path(f"M {xs - 10} {(top + bot) / 2} q 5 -9 10 0 t 10 0"))
    o.append(note(xs - 28, (top + bot) / 2, "V₁", 13, "end"))
    o.append(cline(xs, top, xs, (top + bot) / 2 - 20))
    o.append(cline(xs, (top + bot) / 2 + 20, xs, bot))
    o.append(cline(xs, top, 280, top))
    o.append(cline(xs, bot, 280, bot))
    o.append(vec(90, top, 130, top, CC, 1.6, head=7))
    o.append(note(110, top - 14, "I₀", 13))
    # R0 branch
    o.append(cline(180, top, 180, 95))
    o.append(resistor_v(180, 95, 165, GREEN))
    o.append(cline(180, 165, 180, bot))
    o.append(note(166, 130, "R₀", 13, "end", GREEN))
    o.append(vec(196, 82, 196, 108, GREEN, 1.6, head=6))
    o.append(note(204, 95, "Iw", 12, "start", GREEN))
    # X0 branch
    o.append(cline(280, top, 280, 95))
    o.append(coil_v(280, 95, 165, 4, BLUE))
    o.append(cline(280, 165, 280, bot))
    o.append(note(300, 130, "X₀", 13, "start", BLUE))
    o.append(vec(266, 82, 266, 108, BLUE, 1.6, head=6))
    o.append(note(258, 95, "Iμ", 12, "end", BLUE))
    o.append(dot(180, top)); o.append(dot(180, bot)); o.append(dot(280, top)); o.append(dot(280, bot))
    o.append(note(180, bot + 22, "core loss", 12, color=GREEN))
    o.append(note(280, bot + 22, "magnetising", 12, color=BLUE))
    # current triangle on the right
    cx, cy = 430, 70
    o.append(note(530, 26, "The current triangle", 13, weight="600"))
    o.append(vec(cx, cy, cx + 180, cy, RED, 1.6, dash=True))
    o.append(note(cx + 186, cy, "V₁ (reference)", 12, "start", RED))
    o.append(vec(cx, cy, cx + 40, cy, GREEN, 3))
    o.append(note(cx + 22, cy - 13, "Iw", 12, color=GREEN))
    o.append(vec(cx + 40, cy, cx + 40, cy + 150, BLUE, 3))
    o.append(note(cx + 50, cy + 80, "Iμ", 12, "start", BLUE))
    o.append(vec(cx, cy, cx + 40, cy + 150, CC, 2.4))
    o.append(note(cx - 6, cy + 90, "I₀", 13, "end"))
    o.append(arc(cx, cy, 40, 0, -math.degrees(math.atan2(150, 40))))
    o.append(note(cx + 14, cy + 54, "φ₀", 12))
    o.append(lines(cx + 120, cy + 120, ["Iw = I₀ cos φ₀", "Iμ = I₀ sin φ₀", "I₀² = Iw² + Iμ²"], 12, gap=17))
    write("em3-noload-circuit", svg(700, 250, J(*o)))


def _imag(f):
    """Peaky magnetising current for a normalised flux f (odd function)."""
    return 0.55 * f + 0.6 * f ** 9


def fig_mag_current():
    o = []
    # left: flux vs current curve
    X, Y, parts = axes(40, 40, 200, 200, -1.3, 1.3, -1.15, 1.15, "i", "φ")
    o.extend(parts)
    fs = [k / 60 - 1 for k in range(121)]
    o.append(poly([(X(_imag(f)), Y(f)) for f in fs], CC, 2.2))
    o.append(note(140, 268, "(a) flux against current: it bends", 12, weight="600"))
    o.append(note(140, 286, "over near the peaks (saturation)", 12, weight="600"))
    # right: waveforms
    X2, Y2, parts2 = axes(330, 40, 420, 200, 0, 1.0, -1.3, 1.3, "t (one cycle)", "")
    o.extend(parts2)
    o.append(poly(curve(lambda t: math.sin(2 * math.pi * t), 0, 1, X2, Y2, 200), BLUE, 2.0, dash="6 4"))
    o.append(poly(curve(lambda t: _imag(math.sin(2 * math.pi * t)), 0, 1, X2, Y2, 300), RED, 2.4))
    o.append(note(X2(0.25) + 6, Y2(1.17), "magnetising current: tall, narrow peaks", 12, "start", RED))
    o.append(note(X2(0.62), Y2(0.55), "flux: a sine wave", 12, "start", BLUE))
    o.append(note(540, 268, "(b) a sine flux needs a peaky current", 12, weight="600"))
    o.append(note(540, 286, "peaky wave = fundamental + mainly 3rd harmonic", 12))
    write("em3-mag-current", svg(790, 300, J(*o)))


def fig_primary_current():
    o = []
    # (a) mmf picture on a core
    ox, oy, W, H, t = 110, 60, 230, 170, 32
    o.append(holed(ox, oy, W, H, [(ox + t, oy + t, W - 2 * t, H - 2 * t)]))
    o.append(rbox(ox + t / 2, oy + t / 2, ox + W - t / 2, oy + H - t / 2, BLUE, dash="6 4", width=1.4))
    o.append(arrow_head(ox + W / 2 + 4, oy + t / 2, "right", 8))
    o.append(winding(ox + t / 2, oy + t + 10, oy + H - t - 10, t + 18, 5, ORANGE))
    o.append(winding(ox + W - t / 2, oy + t + 10, oy + H - t - 10, t + 18, 5, ORANGE))
    o.append(vec(ox + W - t / 2, oy + H / 2 + 30, ox + W - t / 2, oy + H / 2 - 30, RED, 2.6))
    o.append(lines(ox + W + 14, oy + H / 2 - 18, ["N₂I₂ pushes", "against φ"], 12, "start", RED))
    o.append(vec(ox + t / 2, oy + H / 2 + 30, ox + t / 2, oy + H / 2 - 30, GREEN, 2.6))
    o.append(lines(ox - 14, oy + H / 2 - 18, ["extra N₁I₂′", "cancels it"], 12, "end", GREEN))
    o.append(note(ox + W / 2, oy - 18, "flux φ stays (almost) the same", 12, color=BLUE))
    o.append(note(ox + W / 2, oy + H + 30, "(a) mmf balance: N₁I₂′ = N₂I₂", 12, weight="600"))
    # (b) phasor sum with V1 reference
    px, py = 500, 110
    o.append(vec(px, py, px + 300, py, RED, 2.0))
    o.append(ct(px + 306, py, "V₁", RED, 13, "start"))
    i0x, i0y = pol(px, py, 60, -78)
    o.append(vec(px, py, i0x, i0y, BLUE, 2.4))
    o.append(ct(i0x - 8, i0y + 4, "I₀", BLUE, 13, "end"))
    i2x, i2y = pol(px, py, 190, -30)
    o.append(vec(px, py, i2x, i2y, ORANGE, 2.4))
    o.append(ct(i2x + 8, i2y - 6, "I₂′", ORANGE, 13, "start"))
    i1x, i1y = i2x + (i0x - px), i2y + (i0y - py)
    o.append(cline(i0x, i0y, i1x, i1y, CC, 1, "4 3"))
    o.append(cline(i2x, i2y, i1x, i1y, CC, 1, "4 3"))
    o.append(vec(px, py, i1x, i1y, PURPLE, 2.8))
    o.append(ct(i1x + 10, i1y + 4, "I₁ = I₀ + I₂′", PURPLE, 13, "start"))
    o.append(arc(px, py, 70, 0, -30))
    o.append(ct(px + 82, py + 18, "φ₂", CC, 12))
    o.append(note(px + 150, 300, "(b) currents add as arrows (phasors)", 12, weight="600"))
    write("em3-primary-current", svg(880, 316, J(*o)))


# ===================================================================== lesson 3
def fig_leakage():
    o = []
    ox, oy, W, H, t = 180, 60, 400, 230, 40
    o.append(holed(ox, oy, W, H, [(ox + t, oy + t, W - 2 * t, H - 2 * t)]))
    o.append(rbox(ox + t / 2, oy + t / 2, ox + W - t / 2, oy + H - t / 2, BLUE, dash="7 4", width=1.8))
    o.append(arrow_head(ox + W / 2 + 4, oy + t / 2, "right", 9))
    o.append(arrow_head(ox + W / 2 - 4, oy + H - t / 2, "left", 9))
    o.append(note(ox + W / 2, oy - 20, "mutual flux φ: stays in the iron, links BOTH windings", 12, color=BLUE, weight="600"))
    lx, rx = ox + t / 2, ox + W - t / 2
    o.append(winding(lx, oy + t + 20, oy + H - t - 20, t + 22, 6, ORANGE))
    o.append(winding(rx, oy + t + 20, oy + H - t - 20, t + 22, 6, ORANGE))
    # leakage loops: ellipses around each winding, half in the window, half outside
    for x, side, lab in ((lx, -1, "leakage flux of the primary"), (rx, 1, "leakage flux of the secondary")):
        o.append(f'<ellipse cx="{x:.1f}" cy="{oy + H / 2:.1f}" rx="{t / 2 + 34:.1f}" ry="{H / 2 - t - 8:.1f}" '
                 f'stroke="{RED}" stroke-width="1.6" fill="none" stroke-dasharray="4 3"/>')
        ex = x + side * (t / 2 + 34)
        o.append(arrow_head(ex, oy + H / 2 + (4 if side > 0 else -4), "down" if side > 0 else "up", 8).replace("currentColor", RED))
        o.append(lines(x + side * 40, oy + H + 26, [lab, "(through air, links only this winding)"], 12, "middle", RED))
    o.append(note(lx, oy + H / 2, "N₁", 12, weight="600"))
    o.append(note(rx, oy + H / 2, "N₂", 12, weight="600"))
    write("em3-leakage", svg(760, 350, J(*o)))


def fig_real_model():
    o = []
    top, bot = 70, 200
    x = 40
    o.append(dot(x, top, 4)); o.append(dot(x, bot, 4))
    o.append(note(x - 8, (top + bot) / 2, "V₁", 13, "end"))
    o.append(cline(x, top, 70, top))
    o.append(resistor_h(70, 130, top, GREEN)); o.append(note(100, top - 20, "R₁", 13, color=GREEN))
    o.append(cline(130, top, 150, top))
    o.append(coil_h(150, 210, top, 4, RED)); o.append(note(180, top - 22, "X₁", 13, color=RED))
    o.append(cline(210, top, 330, top))
    # shunt
    o.append(cline(250, top, 250, 105)); o.append(resistor_v(250, 105, 165, GREEN)); o.append(cline(250, 165, 250, bot))
    o.append(note(236, 135, "R₀", 13, "end", GREEN))
    o.append(cline(300, top, 300, 105)); o.append(coil_v(300, 105, 165, 4, BLUE)); o.append(cline(300, 165, 300, bot))
    o.append(note(318, 135, "X₀", 13, "start", BLUE))
    for xx in (250, 300):
        o.append(dot(xx, top)); o.append(dot(xx, bot))
    # ideal transformer
    o.append(cline(330, top, 360, top)); o.append(cline(330, bot, 360, bot))
    o.append(coil_v(360, top, bot, 5, ORANGE))
    o.append(cline(388, top + 5, 388, bot - 5, CC, 2)); o.append(cline(396, top + 5, 396, bot - 5, CC, 2))
    o.append(path(f"M 424 {top} a 13 13 0 0 0 0 26 a 13 13 0 0 0 0 26 a 13 13 0 0 0 0 26 a 13 13 0 0 0 0 26 a 13 13 0 0 0 0 26", ORANGE))
    o.append(dot(368, top + 10, 3)); o.append(dot(416, top + 10, 3))
    o.append(note(392, top - 22, "ideal", 12, weight="600"))
    o.append(note(392, bot + 18, "N₁ : N₂", 12))
    o.append(cline(424, top, 460, top)); o.append(cline(424, bot, 690, bot))
    o.append(cline(360, bot, 330, bot)); o.append(cline(40, bot, 330, bot))
    o.append(resistor_h(460, 520, top, GREEN)); o.append(note(490, top - 20, "R₂", 13, color=GREEN))
    o.append(cline(520, top, 540, top))
    o.append(coil_h(540, 600, top, 4, RED)); o.append(note(570, top - 22, "X₂", 13, color=RED))
    o.append(cline(600, top, 690, top))
    o.append(rbox(670, 105, 710, 165, PURPLE, PURPLE, 0.15)); o.append(note(690, 135, "load", 11, color=PURPLE))
    o.append(cline(690, top, 690, 105)); o.append(cline(690, 165, 690, bot))
    o.append(note(650, (top + bot) / 2 - 46, "V₂", 13))
    # braces / captions
    for x1, x2, rows in ((60, 220, ["primary's own", "resistance and leakage"]), (230, 330, ["the core:", "loss + magnetising"]),
                         (345, 440, ["perfect", "ratio change"]), (450, 610, ["secondary's own", "resistance and leakage"])):
        o.append(cline(x1, bot + 40, x2, bot + 40, CC, 1.2))
        o.append(cline(x1, bot + 34, x1, bot + 40, CC, 1.2)); o.append(cline(x2, bot + 34, x2, bot + 40, CC, 1.2))
        o.append(lines((x1 + x2) / 2, bot + 56, rows, 12))
    o.append(note(375, 24, "A real transformer = an ideal transformer + six small outside parts", 13, weight="600"))
    write("em3-real-model", svg(750, 290, J(*o)))


def _onload_drops(ox, oy, v2, i_ang, i_len, ir, ix):
    """Return points: A (tip of V2), B (after IR), C (after jIX)."""
    ax, ay = ox + v2, oy
    bx, by = pol(ax, ay, ir, i_ang)
    cx, cy = pol(bx, by, ix, i_ang + 90)
    return (ax, ay), (bx, by), (cx, cy)


def fig_onload_full():
    o = []
    ox, oy = 60, 110
    v2 = 330
    i2_ang = -32
    # V2' reference
    o.append(vec(ox, oy, ox + v2, oy, CC, 2.4))
    o.append(ct(ox + v2 / 2, oy + 16, "V₂′ (reference)", CC, 13))
    # I2'
    i2x, i2y = pol(ox, oy, 150, i2_ang)
    o.append(vec(ox, oy, i2x, i2y, ORANGE, 2.2))
    o.append(ct(i2x + 6, i2y + 10, "I₂′", ORANGE, 13, "start"))
    o.append(arc(ox, oy, 46, 0, i2_ang)); o.append(ct(ox + 56, oy + 16, "φ₂", CC, 12))
    # secondary drops
    (ax, ay), (bx, by), (e1x, e1y) = _onload_drops(ox, oy, v2, i2_ang, 150, 40, 70)
    o.append(vec(ax, ay, bx, by, GREEN, 2.0)); o.append(ct(bx + 4, by + 12, "I₂′R₂′", GREEN, 12, "start"))
    o.append(vec(bx, by, e1x, e1y, RED, 2.0)); o.append(ct(bx + 30, (by + e1y) / 2 + 4, "I₂′X₂′", RED, 12, "start"))
    o.append(vec(ox, oy, e1x, e1y, PURPLE, 2.4))
    e_ang = math.degrees(math.atan2(oy - e1y, e1x - ox))
    lx, ly = pol(ox, oy, 300, e_ang)
    o.append(ct(lx, ly + 16, "E₁", PURPLE, 13))
    # flux 90 deg behind E1 (drawn short, from origin)
    fx, fy = pol(ox, oy, 120, e_ang - 90)
    o.append(vec(ox, oy, fx, fy, BLUE, 1.6, dash=True))
    o.append(ct(fx + 6, fy + 4, "φ", BLUE, 13, "start"))
    # I0 = Imu (along phi) + Iw (along E1)
    imx, imy = pol(ox, oy, 44, e_ang - 90)
    o.append(vec(ox, oy, imx, imy, BLUE, 2.4)); o.append(ct(imx - 20, imy + 2, "Iμ", BLUE, 12, "end"))
    iwx, iwy = pol(ox, oy, 16, e_ang)
    i0x, i0y = imx + (iwx - ox), imy + (iwy - oy)
    o.append(vec(ox, oy, i0x, i0y, TEAL, 2.4)); o.append(ct(i0x + 6, i0y + 10, "I₀", TEAL, 12, "start"))
    # I1 = I2' + I0
    i1x, i1y = i2x + (i0x - ox), i2y + (i0y - oy)
    o.append(cline(i2x, i2y, i1x, i1y, CC, 1, "4 3"))
    o.append(vec(ox, oy, i1x, i1y, PURPLE, 2.2))
    o.append(ct(i1x + 6, i1y + 8, "I₁ = I₂′ + I₀", PURPLE, 12, "start"))
    i1_ang = math.degrees(math.atan2(oy - i1y, i1x - ox))
    # primary drops from E1 tip
    dx, dy = pol(e1x, e1y, 40, i1_ang)
    o.append(vec(e1x, e1y, dx, dy, GREEN, 2.0)); o.append(ct(dx + 4, dy + 12, "I₁R₁", GREEN, 12, "start"))
    v1x, v1y = pol(dx, dy, 70, i1_ang + 90)
    o.append(vec(dx, dy, v1x, v1y, RED, 2.0)); o.append(ct(dx + 26, (dy + v1y) / 2, "I₁X₁", RED, 12, "start"))
    o.append(vec(ox, oy, v1x, v1y, RED, 2.6))
    o.append(ct((ox + v1x) / 2 - 20, (oy + v1y) / 2 - 20, "V₁ = E₁ + I₁(R₁ + jX₁)", RED, 13))
    o.append(note(560, 226, "Lagging load, everything referred to the primary", 12, weight="600"))
    o.append(note(560, 244, "(drops and I₀ drawn much bigger than real,", 12))
    o.append(note(560, 260, "so that they can be seen)", 12))
    write("em3-onload-full", svg(760, 290, J(*o)))


def fig_onload_pf():
    o = []
    cases = [("(a) lagging pf: E₂ > V₂", -36.87, GREEN), ("(b) unity pf: E₂ a little > V₂", 0.0, GREEN),
             ("(c) leading pf: E₂ can be < V₂", 50.0, RED)]
    for k, (title, ang, col) in enumerate(cases):
        ox, oy = 30 + k * 290, 190
        v2 = 200
        o.append(vec(ox, oy, ox + v2, oy, CC, 2.2))
        o.append(ct(ox + 70, oy + 16, "V₂", CC, 13))
        dy0 = 7 if ang == 0 else 0
        ix, iy = pol(ox, oy + dy0, 90, ang)
        o.append(vec(ox, oy + dy0, ix, iy, ORANGE, 2.0))
        o.append(ct(ix + (6 if ang <= 0 else -6), iy + (12 if ang <= 0 else -8), "I₂", ORANGE, 13, "start" if ang <= 0 else "end"))
        (ax, ay), (bx, by), (cx, cy) = _onload_drops(ox, oy, v2, ang, 90, 26, 60)
        o.append(vec(ax, ay, bx, by, GREEN, 2.0))
        o.append(vec(bx, by, cx, cy, RED, 2.0))
        o.append(ct(bx + (10 if ang < 10 else -10), by + (10 if ang < 10 else 0), "IR", GREEN, 11, "start" if ang < 10 else "end"))
        mx, my = pol((bx + cx) / 2, (by + cy) / 2, 10, ang if ang > 0 else ang + 180)
        o.append(ct(mx, my, "IX", RED, 11, "start" if ang > 0 else "end"))
        o.append(vec(ox, oy, cx, cy, PURPLE, 2.4))
        o.append(ct((ox + cx) / 2 - 8, (oy + cy) / 2 - 14, "E₂", PURPLE, 13))
        r = math.hypot(cx - ox, cy - oy)
        a0 = math.degrees(math.atan2(oy - cy, cx - ox))
        o.append(arc(ox, oy, r, a0, 0, GRAY, 1.0))
        o.append(cline(ox + r, oy - 5, ox + r, oy + 5, GRAY, 1.4))
        o.append(note(ox + 110, 36, title, 12, color=col, weight="600"))
        if ang != 0:
            o.append(arc(ox, oy, 36, 0, ang))
            o.append(ct(ox + 46, oy + (12 if ang < 0 else -12), "φ", CC, 12))
    o.append(note(440, 296, "Grey arc: E₂ swung down onto the V₂ line. Where it lands compared with the tip of V₂ shows the voltage change.", 12))
    write("em3-onload-pf", svg(880, 312, J(*o)))


# ===================================================================== lesson 4
def _branch_rx(o, x, top, bot, kind, col):
    o.append(cline(x, top, x, top + 30, col))
    if kind == "r":
        o.append(resistor_v(x, top + 30, bot - 30, col))
    else:
        o.append(coil_v(x, top + 30, bot - 30, 3, col))
    o.append(cline(x, bot - 30, x, bot, col))


def fig_test_equivalents():
    o = []
    for k in range(2):
        ox = 20 + k * 420
        top, bot = 70, 200
        faint = GRAY
        series_col = faint if k == 0 else GREEN
        series_x = faint if k == 0 else RED
        shunt_r = GREEN if k == 0 else faint
        shunt_x = BLUE if k == 0 else faint
        o.append(dot(ox + 20, top, 4)); o.append(dot(ox + 20, bot, 4))
        o.append(cline(ox + 20, top, ox + 70, top))
        o.append(cline(ox + 20, bot, ox + 330, bot))
        o.append(cline(ox + 70, top, ox + 90, top))
        if k == 0:
            o.append(cline(ox + 90, top, ox + 330, top, faint))
            o.append(note(ox + 230, top - 18, "series R, X: tiny current → no drop, no loss", 11, color=GRAY))
        else:
            o.append(resistor_h(ox + 140, ox + 200, top, series_col)); o.append(note(ox + 170, top - 20, "Req", 12, color=GREEN))
            o.append(cline(ox + 200, top, ox + 220, top, series_col))
            o.append(coil_h(ox + 220, ox + 280, top, 4, series_x)); o.append(note(ox + 250, top - 22, "Xeq", 12, color=RED))
            o.append(cline(ox + 90, top, ox + 140, top)); o.append(cline(ox + 280, top, ox + 330, top))
        _branch_rx(o, ox + 90, top, bot, "r", shunt_r)
        _branch_rx(o, ox + 125, top, bot, "x", shunt_x)
        o.append(cline(ox + 90, top, ox + 125, top, shunt_x))
        o.append(cline(ox + 90, bot, ox + 125, bot, shunt_x))
        o.append(note(ox + 78, 135, "R₀", 12, "end", shunt_r))
        o.append(note(ox + 140, 135, "X₀", 12, "start", shunt_x))
        if k == 0:
            o.append(dot(ox + 330, top, 4)); o.append(dot(ox + 330, bot, 4))
            o.append(note(ox + 344, 135, "open", 12, "start"))
            o.append(note(ox + 175, 24, "(a) OC test: only the shunt branch matters", 13, weight="600"))
            o.append(lines(ox + 175, bot + 26, ["rated V → full flux → full iron loss in R₀",
                                                  "I₀ only 2–5 % → copper loss negligible"], 12))
        else:
            o.append(cline(ox + 330, top, ox + 330, bot, CC, 4))
            o.append(note(ox + 340, 135, "short", 12, "start"))
            o.append(note(ox + 175, 24, "(b) SC test: only the series part matters", 13, weight="600"))
            o.append(lines(ox + 175, bot + 26, ["rated I → full copper loss in Req",
                                                  "V only 5–10 % → flux tiny → iron loss negligible"], 12))
    write("em3-test-equivalents", svg(840, 260, J(*o)))


def fig_oc_sc_triangles():
    o = []
    # (a) OC currents
    ox, oy = 60, 70
    o.append(vec(ox, oy, ox + 240, oy, RED, 1.6, dash=True)); o.append(ct(ox + 246, oy, "V₀", RED, 13, "start"))
    o.append(vec(ox, oy, ox + 46, oy, GREEN, 3)); o.append(ct(ox + 24, oy - 14, "Iw", GREEN, 12))
    o.append(vec(ox + 46, oy, ox + 46, oy + 150, BLUE, 3)); o.append(ct(ox + 56, oy + 80, "Iμ", BLUE, 12, "start"))
    o.append(vec(ox, oy, ox + 46, oy + 150, CC, 2.4)); o.append(ct(ox - 6, oy + 90, "I₀", CC, 13, "end"))
    o.append(arc(ox, oy, 40, 0, -math.degrees(math.atan2(150, 46)))); o.append(ct(ox + 28, oy + 28, "φ₀", CC, 12))
    o.append(lines(ox + 200, oy + 70, ["cos φ₀ = W₀ / (V₀I₀)", "Iw = I₀ cos φ₀,  Iμ = I₀ sin φ₀", "R₀ = V₀ / Iw,  X₀ = V₀ / Iμ"], 12, gap=18))
    o.append(note(ox + 140, 270, "(a) OC test: split I₀ into its two parts", 13, weight="600"))
    # (b) SC impedance triangle
    px, py = 500, 210
    o.append(cline(px, py, px + 180, py, GREEN, 3)); o.append(note(px + 90, py + 16, "Req = Wsc / Isc²", 12, color=GREEN))
    o.append(cline(px + 180, py, px + 180, py - 130, RED, 3)); o.append(note(px + 190, py - 65, "Xeq", 12, "start", RED))
    o.append(cline(px, py, px + 180, py - 130, PURPLE, 3)); o.append(note(px + 70, py - 84, "Zeq = Vsc / Isc", 12, "end", PURPLE))
    o.append(arc(px, py, 40, 0, math.degrees(math.atan2(130, 180)))); o.append(ct(px + 52, py - 12, "θ", CC, 12))
    o.append(note(px + 100, 40, "Xeq = √(Zeq² − Req²)", 12, weight="600"))
    o.append(note(px + 100, 270, "(b) SC test: the impedance triangle", 13, weight="600"))
    write("em3-oc-sc-triangles", svg(800, 290, J(*o)))


def _xfmr(o, x, ytop, ybot, label):
    o.append(coil_v(x, ytop, ybot, 4, ORANGE))
    o.append(cline(x + 26, ytop + 2, x + 26, ybot - 2, CC, 2)); o.append(cline(x + 32, ytop + 2, x + 32, ybot - 2, CC, 2))
    o.append(path(f"M {x + 58} {ytop} " + "".join(f"a {(ybot - ytop) / 8:.1f} {(ybot - ytop) / 8:.1f} 0 0 0 0 {(ybot - ytop) / 4:.1f} " for _ in range(4)), ORANGE))
    o.append(note(x + 29, ybot + 16, label, 12, weight="600"))


def fig_sumpner():
    o = []
    # supply and W1 on the left
    o.append(circle(50, 150, 18)); o.append(path("M 41 150 q 4.5 -8 9 0 t 9 0"))
    o.append(lines(50, 192, ["rated V", "rated f"], 11))
    o.append(cline(50, 132, 50, 70)); o.append(cline(50, 168, 50, 230))
    o.append(cline(50, 70, 90, 70))
    o.append(rbox(90, 58, 140, 82, GREEN, GREEN, 0.2)); o.append(note(115, 70, "W₁", 12, color=GREEN, weight="600"))
    o.append(cline(140, 70, 170, 70)); o.append(cline(50, 230, 150, 230))
    # two transformers, primaries in parallel (bus A at x = 170, bus B at x = 150)
    for (yt, yb, lab) in ((40, 120, "T₁"), (180, 260, "T₂")):
        _xfmr(o, 200, yt, yb, lab)
        o.append(cline(170, yt, 200, yt))
        if yb == 120:
            o.append(cline(150, yb, 164, yb)); o.append(cline(176, yb, 200, yb))
        else:
            o.append(cline(150, yb, 200, yb))
    o.append(cline(170, 40, 170, 180)); o.append(cline(150, 120, 150, 260))
    o.append(dot(170, 70)); o.append(dot(150, 230))
    o.append(path("M 176 120 a 6 6 0 0 0 -12 0", CC))
    # secondaries in series opposition with injected voltage
    o.append(cline(258, 40, 420, 40)); o.append(cline(258, 120, 300, 120)); o.append(cline(300, 120, 300, 180))
    o.append(cline(258, 180, 300, 180)); o.append(cline(258, 260, 420, 260))
    o.append(note(312, 150, "joined so their", 11, "start")); o.append(note(312, 165, "voltages cancel", 11, "start"))
    o.append(cline(420, 40, 420, 110)); o.append(cline(420, 190, 420, 260))
    o.append(rbox(400, 110, 440, 134, GREEN, GREEN, 0.2)); o.append(note(420, 122, "W₂", 12, color=GREEN, weight="600"))
    o.append(circle(420, 160, 16)); o.append(path("M 412 160 q 4 -7 8 0 t 8 0"))
    o.append(cline(420, 134, 420, 144)); o.append(cline(420, 176, 420, 190))
    o.append(lines(446, 154, ["small injected", "voltage drives", "full-load current", "round this loop"], 11, "start"))
    o.append(lines(620, 60, ["W₁ reads the iron loss", "of both transformers"], 12, color=GREEN, weight="600"))
    o.append(lines(620, 220, ["W₂ reads the full-load", "copper loss of both"], 12, color=GREEN, weight="600"))
    o.append(note(380, 300, "Sumpner's (back-to-back) test: full flux and full current at the same time, yet only the losses are drawn", 12))
    write("em3-sumpner", svg(760, 316, J(*o)))


# ===================================================================== lesson 5
def fig_reg_geometry():
    o = []
    ox, oy = 50, 200
    v2 = 380
    ang = -36.87
    o.append(vec(ox, oy, ox + v2, oy, CC, 2.4)); o.append(ct(ox + 150, oy + 16, "V₂ (reference) = OA", CC, 13))
    ix, iy = pol(ox, oy, 120, ang)
    o.append(vec(ox, oy, ix, iy, ORANGE, 2.0)); o.append(ct(ix + 4, iy + 12, "I", ORANGE, 13, "start"))
    o.append(arc(ox, oy, 50, 0, ang)); o.append(ct(ox + 60, oy + 18, "φ", CC, 12))
    (ax, ay), (bx, by), (cx, cy) = _onload_drops(ox, oy, v2, ang, 120, 90, 150)
    o.append(vec(ax, ay, bx, by, GREEN, 2.4)); o.append(ct((ax + bx) / 2 - 8, (ay + by) / 2 + 12, "AB = IR", GREEN, 12, "end"))
    o.append(vec(bx, by, cx, cy, RED, 2.4)); o.append(ct(bx + 0.72 * (cx - bx) - 10, by + 0.72 * (cy - by) + 4, "BC = IX", RED, 12, "end"))
    o.append(vec(ox, oy, cx, cy, PURPLE, 2.4)); o.append(ct((ox + cx) / 2 - 20, (oy + cy) / 2 - 16, "E₂ = OC", PURPLE, 13))
    o.append(cline(ax, oy, cx + 50, oy, CC, 1.0, "5 4"))
    o.append(cline(bx, by, bx, oy, GREEN, 1.2, "3 3"))
    o.append(cline(cx, cy, cx, oy, RED, 1.2, "3 3"))
    o.append(dot(bx, oy, 3, GREEN)); o.append(dot(cx, oy, 3, RED))
    pts = [(ox - 6, oy + 14, "O", "end"), (ax - 6, oy - 12, "A", "end"), (bx - 8, by + 12, "B", "end"),
           (cx + 8, cy - 8, "C", "start"), (bx + 6, oy - 12, "M", "start"), (cx - 6, oy + 14, "D", "end")]
    for (x, y, s, anc) in pts:
        o.append(ct(x, y, s, CC, 13, anc, italic=False, weight="600"))
    y1, y2 = by + 28, by + 58
    for x in (ax, bx):
        o.append(cline(x, y1 - 5, x, y1 + 5, GREEN, 1.4))
    o.append(cline(ax, y1, bx, y1, GREEN, 2)); o.append(note((ax + bx) / 2, y1 + 14, "AM = IR cos φ", 12, color=GREEN))
    for x in (bx, cx):
        o.append(cline(x, y2 - 5, x, y2 + 5, RED, 1.4))
    o.append(cline(bx, y2, cx, y2, RED, 2)); o.append(note((bx + cx) / 2, y2 + 14, "MD = IX sin φ", 12, color=RED))
    r = math.hypot(cx - ox, cy - oy)
    a0 = math.degrees(math.atan2(oy - cy, cx - ox))
    o.append(arc(ox, oy, r, a0, 0, GRAY, 1.0))
    o.append(note(ox + r + 6, oy - 12, "E", 12, "start", GRAY))
    o.append(lines(200, 40, ["OD = OA + AM + MD", "E₂ = OC, and OC is only a hair longer than OD", "(C sits only a little above the line)"], 12, gap=17))
    write("em3-reg-geometry", svg(720, 340, J(*o)))


def fig_reg_zero_max():
    o = []
    theta = 63.43  # impedance angle for R = 1, X = 2
    cases = [("(a) zero regulation (leading pf)", 90 - theta, "IZ at right angles to V₂", GREEN),
             ("(b) maximum regulation (lagging pf)", -theta, "IZ lies along V₂", RED)]
    for k, (title, ang, msg, col) in enumerate(cases):
        ox, oy = 40 + k * 420, 165
        v2 = 230
        o.append(vec(ox, oy, ox + v2, oy, CC, 2.2)); o.append(ct(ox + 90, oy + 16, "V₂", CC, 13))
        ix, iy = pol(ox, oy, 90, ang)
        o.append(vec(ox, oy, ix, iy, ORANGE, 2.0))
        o.append(ct(ix + 6, iy + (-6 if ang > 0 else 12), "I", ORANGE, 13, "start"))
        o.append(arc(ox, oy, 34, 0, ang)); o.append(ct(ox + 44, oy + (-14 if ang > 0 else 16), "φ", CC, 12))
        (ax, ay), (bx, by), (cx, cy) = _onload_drops(ox, oy, v2, ang, 90, 40, 80)
        o.append(vec(ax, ay, bx, by, GREEN, 2.0)); o.append(vec(bx, by, cx, cy, RED, 2.0))
        o.append(cline(ax, ay, cx, cy, PURPLE, 1.6, "5 3"))
        o.append(vec(ox, oy, cx, cy, PURPLE, 2.4))
        o.append(ct(cx + 6, cy - 8, "E₂", PURPLE, 13, "start"))
        o.append(note(ox + 170, 30, title, 13, color=col, weight="600"))
        o.append(note(ox + 170, 266, msg, 12, color=col))
        if k == 0:
            o.append(note(ox + 170, 284, "tan φ = R/X  →  E₂ ≈ V₂", 12))
        else:
            o.append(note(ox + 170, 284, "φ = θ (tan φ = X/R)  →  drop = IZ", 12))
    write("em3-reg-zero-max", svg(840, 300, J(*o)))


def fig_reg_vs_pf():
    o = []
    er, ex = 2.0, 4.0
    X, Y, parts = axes(70, 40, 500, 220, -90, 90, -4.5, 5.0, "", "regulation (%)")
    o.extend(parts)
    o.append(cline(X(-90), Y(0), X(0), Y(0), CC, 1.2))
    o.append(poly(curve(lambda p: er * math.cos(math.radians(p)) + ex * math.sin(math.radians(p)), -90, 90, X, Y, 180), PURPLE, 2.4))
    for p, lab in ((-90, "90° lead"), (-45, "45°"), (0, "unity pf"), (45, "45°"), (90, "90° lag")):
        o.append(cline(X(p), Y(0) - 3, X(p), Y(0) + 3))
        o.append(note(X(p), Y(-4.5) + 16, lab, 11))
    for v in (-4, -2, 2, 4):
        o.append(cline(X(-90) - 3, Y(v), X(-90) + 3, Y(v)))
        o.append(note(X(-90) - 6, Y(v), f"{v}", 11, "end"))
    pz = -math.degrees(math.atan(er / ex))
    o.append(dot(X(pz), Y(0), 4.5, GREEN)); o.append(note(X(pz) - 8, Y(0) - 16, "zero: 0.894 leading", 12, "end", GREEN))
    pm = math.degrees(math.atan(ex / er))
    vmax = math.hypot(er, ex)
    o.append(dot(X(pm), Y(vmax), 4.5, RED)); o.append(note(X(pm), Y(vmax) - 14, "max 4.47 %: 0.447 lagging", 12, color=RED))
    o.append(dot(X(0), Y(er), 4, CC)); o.append(note(X(0) + 8, Y(er) + 14, "2 % = εr", 12, "start"))
    o.append(note(320, 300, "Regulation = εr cos φ + εx sin φ for εr = 2 %, εx = 4 %  (φ taken negative when leading)", 12))
    o.append(note(X(-62), Y(-1.4), "below zero: V₂ rises on load", 11, color=GREEN))
    write("em3-reg-vs-pf", svg(640, 316, J(*o)))


# ===================================================================== lesson 6
def fig_power_flow():
    o = []
    y0, h_in = 70, 120
    xin, x1, x2, xout = 40, 230, 450, 690
    pi, pc = 16, 24
    h_out = h_in - pi - pc
    yb1 = y0 + h_in - pi
    tail = y0 + h_in + 60
    pts = [(xin, y0), (xout - 30, y0), (xout - 30, y0 - 10), (xout + 10, y0 + h_out / 2), (xout - 30, y0 + h_out + 10),
           (xout - 30, y0 + h_out), (x2 + pc, y0 + h_out), (x2 + pc, tail), (x2, tail), (x2, yb1),
           (x1 + pi, yb1), (x1 + pi, tail), (x1, tail), (x1, y0 + h_in), (xin, y0 + h_in)]
    o.append(polygon(pts, PURPLE, PURPLE, 0.18, 1.6))
    o.append(lines(130, y0 + h_in / 2 - 8, ["input power", "V₁I₁ cos φ₁"], 12, weight="600"))
    o.append(lines(xout - 100, y0 + h_out / 2 - 8, ["output power", "V₂I₂ cos φ₂"], 12, weight="600"))
    o.append(lines(x1 + pi / 2, tail + 18, ["iron loss Pi (core)", "same at every load"], 12, color=BLUE, weight="600"))
    o.append(lines(x2 + pc / 2, tail + 18, ["copper loss I²R (windings)", "grows as load²"], 12, color=ORANGE, weight="600"))
    o.append(note(370, 28, "No moving parts: no friction or windage loss. Only two losses leave the stream.", 13, weight="600"))
    o.append(note(370, 46, "(widths of the two loss branches exaggerated: together they are only 1 to 5 % of the input)", 11))
    write("em3-power-flow", svg(740, 300, J(*o)))


def fig_eta_pf():
    o = []
    S, Pi, Pc = 100.0, 0.5, 2.0  # kVA, kW, kW: max efficiency at x = 0.5
    X, Y, parts = axes(70, 30, 480, 230, 0, 1.25, 94.0, 99.0, "load (fraction of full load)", "η (%)")
    o.extend(parts)
    for pf, col in ((1.0, GREEN), (0.8, BLUE), (0.6, RED)):
        f = lambda x, pf=pf: 100 * S * x * pf / (S * x * pf + Pi + Pc * x * x)
        pts = [(x, f(x)) for x in [0.05 + k * 0.01 for k in range(121)] if f(x) >= 94.0]
        o.append(poly([(X(a), Y(b)) for a, b in pts], col, 2.2))
        o.append(dot(X(0.5), Y(f(0.5)), 4, col))
        o.append(note(X(1.25) + 4, Y(f(1.25)), f"pf {pf:g}", 12, "start", col))
    o.append(cline(X(0.5), Y(94.0), X(0.5), Y(99.0), CC, 1.0, "5 4"))
    o.append(note(X(0.5) + 6, Y(98.9), "every peak at the same load", 12, "start"))
    for v in (95, 96, 97, 98, 99):
        o.append(cline(X(0) - 3, Y(v), X(0) + 3, Y(v)))
        o.append(note(X(0) - 6, Y(v), str(v), 11, "end"))
    for xv, lab in ((0.5, "0.5"), (1.0, "1.0")):
        o.append(cline(X(xv), Y(94.0) - 3, X(xv), Y(94.0) + 3))
        o.append(note(X(xv), Y(94.0) + 14, lab, 11))
    o.append(note(330, 318, "Same transformer (Pi = 0.5 kW, Pcu,FL = 2 kW): the peak's height falls with pf, its position does not", 12))
    write("em3-eta-pf", svg(680, 332, J(*o)))


def fig_allday_load():
    o = []
    prof = [(0, 6, 0.0), (6, 12, 0.5), (12, 14, 0.0), (14, 18, 0.5), (18, 24, 1.0)]
    X, Y, parts = axes(70, 40, 560, 170, 0, 24, 0, 1.2, "hour of the day", "load")
    o.extend(parts)
    for a, b, v in prof:
        if v > 0:
            o.append(rbox(X(a), Y(v), X(b), Y(0), ORANGE, ORANGE, 0.35, width=1.2))
            o.append(note((X(a) + X(b)) / 2, Y(v) - 10, "full load" if v == 1 else "half load", 11))
        else:
            o.append(note((X(a) + X(b)) / 2, Y(0.3), "no load", 11, color=GRAY))
    for h in (0, 6, 12, 18, 24):
        o.append(cline(X(h), Y(0) - 3, X(h), Y(0) + 3)); o.append(note(X(h), Y(0) + 14, str(h), 11))
    o.append(cline(X(0), Y(0.08), X(24), Y(0.08), BLUE, 3))
    o.append(note(350, 272, "Blue strip: the iron loss runs all 24 hours, even when the load is zero.", 12, color=BLUE))
    o.append(note(350, 290, "Copper loss (orange blocks) comes only with load, and goes as load².", 12, color=ORANGE))
    write("em3-allday-load", svg(700, 306, J(*o)))


FIGS = {
    "em3-working-chain": fig_working_chain,
    "em3-vf-area": fig_vf_area,
    "em3-vf-saturation": fig_vf_saturation,
    "em3-noload-steps": fig_noload_steps,
    "em3-noload-circuit": fig_noload_circuit,
    "em3-mag-current": fig_mag_current,
    "em3-primary-current": fig_primary_current,
    "em3-leakage": fig_leakage,
    "em3-real-model": fig_real_model,
    "em3-onload-full": fig_onload_full,
    "em3-onload-pf": fig_onload_pf,
    "em3-test-equivalents": fig_test_equivalents,
    "em3-oc-sc-triangles": fig_oc_sc_triangles,
    "em3-sumpner": fig_sumpner,
    "em3-reg-geometry": fig_reg_geometry,
    "em3-reg-zero-max": fig_reg_zero_max,
    "em3-reg-vs-pf": fig_reg_vs_pf,
    "em3-power-flow": fig_power_flow,
    "em3-eta-pf": fig_eta_pf,
    "em3-allday-load": fig_allday_load,
}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for k in keys:
        FIGS[k]()
        print("wrote", k)
