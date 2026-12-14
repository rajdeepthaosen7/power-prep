"""More concept figures for Electrical Machines Ch 1 (Dec 2026 rewrite of the notes).
Run: python3 build_concepts.py [keys]. Lines and text use currentColor (day and night mode); colours carry meaning:
blue = coil / current that magnetises, green = flux, red = loss or air gap, purple = induced emf, orange = force or a key step.
(concept_figures.py makes the first seven em1-* figures; build_figures.py makes the question figures.)"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "tools"))
from figkit import (BLUE, CC, GRAY, GREEN, ORANGE, PURPLE, RED, TEAL, axes, circle, cline, coil_v, ctext,  # noqa: E402,F401
                    curve, dot, lines, note, path, poly, polygon, rbox, resistor_h, resistor_v, source, svg, tbox,
                    vec, writer)

OUT = os.path.dirname(os.path.abspath(__file__))
write = writer(OUT)
IRON = "#8a8f98"


# ---------------------------------------------------------------- small helpers
def head(x, y, ang_deg, color=CC, size=9):
    """Filled arrow head with its tip at (x, y), pointing along ang_deg (screen angle, 0 = right, 90 = down)."""
    a = math.radians(ang_deg)
    bx, by = x - size * math.cos(a), y - size * math.sin(a)
    px, py = -math.sin(a) * size * 0.45, math.cos(a) * size * 0.45
    return f'<polygon points="{x:.1f},{y:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{color}"/>'


def out_dot(x, y, r=8, color=CC):
    """Conductor with current coming OUT of the page (a dot)."""
    return circle(x, y, r, color, width=1.6) + dot(x, y, 2.6, color)


def in_cross(x, y, r=8, color=CC):
    """Conductor with current going INTO the page (a cross)."""
    d = r * 0.62
    return circle(x, y, r, color, width=1.6) + cline(x - d, y - d, x + d, y + d, color, 1.5) + cline(x - d, y + d, x + d, y - d, color, 1.5)


def ring_arrow(cx, cy, r, ang_deg, ccw=True, color=GREEN, size=9):
    """Arrow head on a circle (centre cx, cy, radius r) at angle ang_deg (maths sense, 0 = right, 90 = up)."""
    a = math.radians(ang_deg)
    x, y = cx + r * math.cos(a), cy - r * math.sin(a)
    # tangent direction in screen coordinates
    tx, ty = (-math.sin(a), -math.cos(a)) if ccw else (math.sin(a), math.cos(a))
    return head(x, y, math.degrees(math.atan2(ty, tx)), color, size)


def annulus(cx, cy, r1, r2, fill=IRON, op=0.25, color=CC):
    """Iron ring (washer) between radii r1 < r2."""
    d = (f"M {cx + r2} {cy} A {r2} {r2} 0 1 0 {cx - r2} {cy} A {r2} {r2} 0 1 0 {cx + r2} {cy} Z "
         f"M {cx + r1} {cy} A {r1} {r1} 0 1 0 {cx - r1} {cy} A {r1} {r1} 0 1 0 {cx + r1} {cy} Z")
    return f'<path d="{d}" fill="{fill}" fill-opacity="{op}" fill-rule="evenodd" stroke="{color}" stroke-width="1.6"/>'


def core(x, y, w, h, t, color=CC, fill=IRON, op=0.25):
    """Rectangular iron core with one window (outer w x h, limb width t)."""
    d = (f"M {x} {y} H {x + w} V {y + h} H {x} Z "
         f"M {x + t} {y + t} V {y + h - t} H {x + w - t} V {y + t} Z")
    return f'<path d="{d}" fill="{fill}" fill-opacity="{op}" fill-rule="evenodd" stroke="{color}" stroke-width="1.6"/>'


def turns(cx, y0, n, step, rx, ry=5, color=BLUE, width=1.8):
    """A winding on a vertical limb, drawn as n flat ellipses centred on x = cx."""
    return "\n".join(f'<ellipse cx="{cx:.1f}" cy="{y0 + k * step:.1f}" rx="{rx}" ry="{ry}" stroke="{color}" '
                     f'fill="none" stroke-width="{width}"/>' for k in range(n))


def bez(p0, p1, p2, p3, color=GREEN, width=1.6, dash=None):
    d = f"M {p0[0]:.1f} {p0[1]:.1f} C {p1[0]:.1f} {p1[1]:.1f} {p2[0]:.1f} {p2[1]:.1f} {p3[0]:.1f} {p3[1]:.1f}"
    return path(d, color, width, dash=dash)


def bez_pt(p0, p1, p2, p3, t):
    u = 1 - t
    x = u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0]
    y = u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1]
    return x, y


def bez_head(p0, p1, p2, p3, t=0.5, color=GREEN, size=9):
    x1, y1 = bez_pt(p0, p1, p2, p3, t - 0.02)
    x2, y2 = bez_pt(p0, p1, p2, p3, t + 0.02)
    return head(x2, y2, math.degrees(math.atan2(y2 - y1, x2 - x1)), color, size)


def title(x, y, s, size=13, color=CC):
    return note(x, y, s, size, weight="600", color=color)


def plotline(pts, color=CC, width=2.2, dash=None):
    return poly(pts, color, width, dash=dash)


# ================================================================ Lesson 1: field, flux, B, H, mu
def fig_bar_magnet_lines():
    o = []
    cx, cy = 340, 175
    o.append(rbox(260, cy - 16, 340, cy + 16, RED, RED, 0.35))
    o.append(rbox(340, cy - 16, 420, cy + 16, BLUE, BLUE, 0.35))
    o.append(note(300, cy, "N", 15, weight="700")); o.append(note(380, cy, "S", 15, weight="700"))
    for k, (d, hgt) in enumerate([(4, 45), (8, 80), (11, 120), (14, 160)]):
        for s in (-1, 1):
            p0, p3 = (260, cy + s * d), (420, cy + s * d)
            p1, p2 = (260 - 55 - 25 * k, cy + s * hgt), (420 + 55 + 25 * k, cy + s * hgt)
            o.append(bez(p0, p1, p2, p3, GREEN, 1.6))
            o.append(bez_head(p0, p1, p2, p3, 0.5, GREEN))
    # axial lines
    o.append(cline(200, cy, 260, cy, GREEN, 1.6)); o.append(head(205, cy, 180, GREEN))
    o.append(cline(420, cy, 480, cy, GREEN, 1.6)); o.append(head(430, cy, 180, GREEN))
    # inside the magnet
    o.append(cline(412, cy, 268, cy, GREEN, 1.4, dash="5 3")); o.append(head(318, cy, 180, GREEN, 8))
    o.append(vec(560, 250, 425, cy + 4, GRAY, 1.1, head=7))
    o.append(lines(565, 258, ["dashed, inside the magnet:", "the line returns from S to N"], 11, anchor="start", color=GREEN))
    o.append(lines(110, 40, ["lines crowded near the poles:", "strong field"], 12))
    o.append(lines(560, 40, ["lines spread out far away:", "weak field"], 12))
    o.append(note(340, 345, "Outside, every line leaves N and enters S; inside it returns from S to N. So each line is a closed loop,", 12))
    o.append(note(340, 362, "and no two lines ever cross.", 12))
    write("em1-bar-magnet-lines", svg(760, 375, "\n".join(o)))


def fig_wire_coil_field():
    o = []
    # (a) straight wire, current out of the page
    cx, cy = 150, 165
    o.append(title(cx, 24, "(a) A straight wire"))
    o.append(out_dot(cx, cy, 9, BLUE))
    for r in (32, 58, 88):
        o.append(circle(cx, cy, r, GREEN, width=1.5))
        o.append(ring_arrow(cx, cy, r, 90, ccw=True))
        o.append(ring_arrow(cx, cy, r, 270, ccw=True))
    o.append(lines(cx, 285, ["current out of the page (dot):", "field lines are circles, anticlockwise"], 12))
    o.append(note(cx, 318, "(thumb along I, fingers curl along the field)", 11, color=GRAY))
    # (b) a coil seen cut in half along its axis
    x0, x1, yt, yb = 360, 560, 120, 210
    o.append(title(460, 24, "(b) A coil (cut along its axis)"))
    for k in range(6):
        x = x0 + 18 + k * 33
        o.append(out_dot(x, yt, 8, BLUE)); o.append(in_cross(x, yb, 8, BLUE))
    for y in (145, 165, 185):
        o.append(cline(x0 - 20, y, x1 + 20, y, GREEN, 1.5)); o.append(head(x1 - 30, y, 0, GREEN))
    for s, hgt in ((-1, 95), (1, 95)):
        yy = 145 if s < 0 else 185
        p0, p3 = (x1 + 20, yy), (x0 - 20, yy)
        p1, p2 = (x1 + 110, yy + s * hgt), (x0 - 110, yy + s * hgt)
        o.append(bez(p0, p1, p2, p3, GREEN, 1.5))
        o.append(bez_head(p0, p1, p2, p3, 0.5, GREEN))
    o.append(note(x1 + 36, 165, "N", 15, weight="700", color=RED))
    o.append(note(x0 - 36, 165, "S", 15, weight="700", color=BLUE))
    o.append(lines(460, 285, ["top wires: current out; bottom wires: current in", "inside the coil the field is strong and straight"], 12))
    o.append(note(460, 318, "right-hand grip: fingers along the current, thumb points to N", 11, color=GRAY))
    write("em1-wire-coil-field", svg(680, 335, "\n".join(o)))


def fig_flux_density():
    o = []
    ys_l = [70 + k * 24 for k in range(8)]
    ys_r = [134 + k * 6 for k in range(8)]
    for a, b in zip(ys_l, ys_r):
        p0, p1, p2, p3 = (40, a), (300, a), (360, b), (640, b)
        o.append(bez(p0, p1, p2, p3, GREEN, 1.5))
    for a in ys_l:
        o.append(head(110, a, 0, GREEN, 8))
    for b in ys_r:
        o.append(head(600, b, 0, GREEN, 7))
    o.append(f'<ellipse cx="150" cy="154" rx="14" ry="104" stroke="{BLUE}" fill="{BLUE}" fill-opacity="0.12" stroke-width="1.8"/>')
    o.append(f'<ellipse cx="530" cy="155" rx="8" ry="28" stroke="{RED}" fill="{RED}" fill-opacity="0.15" stroke-width="1.8"/>')
    o.append(lines(150, 285, ["big area A1", "8 lines through it", "B = Φ/A1: small"], 12, color=CC))
    o.append(lines(530, 210, ["area A2 = A1/4", "the same 8 lines", "B = Φ/A2: four times bigger"], 12))
    o.append(note(340, 30, "The same flux Φ (8 lines) passes both windows. B tells how crowded the lines are.", 12))
    write("em1-flux-density", svg(680, 335, "\n".join(o)))


def fig_h_ring():
    o = []
    cx, cy = 190, 175
    o.append(annulus(cx, cy, 70, 115))
    o.append(circle(cx, cy, 92.5, GREEN, width=1.6, dash="7 5"))
    o.append(ring_arrow(cx, cy, 92.5, 0, ccw=False, color=GREEN))
    o.append(ring_arrow(cx, cy, 92.5, 180, ccw=False, color=GREEN))
    for k in range(14):
        a = math.radians(200 + k * 10)
        o.append(cline(cx + 64 * math.cos(a), cy - 64 * math.sin(a), cx + 121 * math.cos(a), cy - 121 * math.sin(a), BLUE, 2.4))
    o.append(note(cx, cy + 140, "coil: N turns carrying I", 12, color=BLUE))
    o.append(note(cx + 122, cy - 92, "mean path (dashed),", 11, color=GREEN, anchor="start"))
    o.append(note(cx + 122, cy - 77, "length l = 2πr", 11, color=GREEN, anchor="start"))
    o.append(note(cx, cy, "r", 12, italic=True)); o.append(vec(cx, cy, cx - 65, cy - 65, CC, 1.2, head=7))
    tx = 420
    o.append(title(tx + 110, 50, "H = NI ÷ l"))
    o.append(lines(tx, 80, ["The coil gives a total push of NI", "ampere-turns. The flux must go", "all the way round the ring, a", "length l. So the push available",
                            "for each metre of the path is", "H = NI ÷ l  (A/m)."], 12, anchor="start", gap=17))
    o.append(lines(tx, 205, ["100 turns × 2 A on a 0.5 m ring:", "H = 200 ÷ 0.5 = 400 A/m.", "The same coil on a 1 m ring:", "H = 200 A/m (half the push per metre)."],
                   12, anchor="start", gap=17, color=BLUE))
    write("em1-h-ring", svg(680, 340, "\n".join(o)))


def fig_iron_vs_air():
    o = []
    for cx, lab, nl, col in [(170, "wooden ring (μr = 1)", 1, GRAY), (510, "iron ring (μr = 2000)", 7, GREEN)]:
        cy = 160
        fill = "#c8a165" if nl == 1 else IRON
        o.append(annulus(cx, cy, 65, 105, fill))
        for k in range(10):
            a = math.radians(210 + k * 12)
            o.append(cline(cx + 60 * math.cos(a), cy - 60 * math.sin(a), cx + 111 * math.cos(a), cy - 111 * math.sin(a), BLUE, 2.2))
        if nl == 1:
            o.append(circle(cx, cy, 85, col, width=1.4, dash="5 4"))
            o.append(ring_arrow(cx, cy, 85, 30, ccw=False, color=col))
        else:
            for j in range(nl):
                r = 70 + j * 5
                o.append(circle(cx, cy, r, col, width=1.3))
            o.append(ring_arrow(cx, cy, 85, 30, ccw=False, color=col))
        o.append(title(cx, 30, lab))
    o.append(note(170, 290, "same coil, same current, same H:", 12)); o.append(note(170, 307, "only a trace of flux", 12, color=GRAY))
    o.append(note(510, 290, "same coil, same current, same H:", 12)); o.append(note(510, 307, "2000 times the flux density", 12, color=GREEN))
    o.append(note(340, 335, "Permeability μ = how easily a material lets flux through: B = μH", 12))
    write("em1-iron-vs-air", svg(680, 350, "\n".join(o)))


# ================================================================ Lesson 2: magnetic circuit
def fig_ampere_law():
    o = []
    cx, cy = 150, 170
    o.append(title(cx, 24, "(a) One wire"))
    o.append(out_dot(cx, cy, 9, BLUE)); o.append(note(cx - 14, cy - 14, "I", 13, italic=True, color=BLUE, anchor="end"))
    o.append(circle(cx, cy, 80, GREEN, width=1.6, dash="7 5"))
    for a in (45, 225):
        o.append(ring_arrow(cx, cy, 80, a, ccw=True))
    o.append(vec(cx, cy, cx + 56.6, cy + 56.6, CC, 1.1, head=7)); o.append(note(cx + 22, cy + 38, "r", 12, italic=True))
    o.append(lines(cx, 305, ["H is the same all round the circle:", "H × 2πr = I"], 12))
    # (b) toroid
    cx = 500
    o.append(title(cx, 24, "(b) A ring with N turns"))
    o.append(annulus(cx, cy, 58, 100))
    n = 12
    for k in range(n):
        a = math.radians(k * 360 / n + 15)
        o.append(out_dot(cx + 48 * math.cos(a), cy - 48 * math.sin(a), 6.5, BLUE))
        o.append(in_cross(cx + 112 * math.cos(a), cy - 112 * math.sin(a), 6.5, BLUE))
    o.append(circle(cx, cy, 79, GREEN, width=1.6, dash="7 5"))
    for a in (90, 270):
        o.append(ring_arrow(cx, cy, 79, a, ccw=True))
    o.append(lines(cx, 305, ["the dashed path of length l crosses", "N wires, each carrying I: H × l = N I"], 12))
    o.append(note(340, 345, "Ampere's law: walk once round any closed path; the sum of H × (length) = the total current crossing the path.", 12))
    write("em1-ampere-law", svg(680, 360, "\n".join(o)))


def fig_reluctance_shape():
    o = []
    rows = [("reference bar: length l, area A, iron", 120, 30, IRON, "S"),
            ("twice as long", 240, 30, IRON, "2S"),
            ("twice the area", 120, 60, IRON, "S/2"),
            ("same size, but air (μr = 1)", 120, 30, "#9ad0ff", "2000 S (iron μr = 2000)")]
    y = 40
    for lab, w, h, fill, s in rows:
        o.append(note(30, y + h / 2, lab, 12, anchor="start"))
        o.append(rbox(290, y, 290 + w, y + h, CC, fill, 0.35))
        o.append(vec(296, y + h / 2, 290 + w - 6, y + h / 2, GREEN, 1.8))
        o.append(note(290 + w + 16, y + h / 2, "reluctance " + s, 12, anchor="start", color=RED))
        y += h + 30
    o.append(note(340, y + 10, "S = l ÷ (μ0 μr A): longer path, more opposition; fatter path or better material, less opposition", 12))
    write("em1-reluctance-shape", svg(680, y + 30, "\n".join(o)))


def fig_mmf_share():
    o = []
    x0, W = 60, 470
    o.append(title(340, 24, "Ring of Worked example 3: 500 mm of iron (μr = 1000) and a 1 mm air gap"))
    o.append(note(x0, 62, "length of the path", 12, anchor="start"))
    o.append(rbox(x0, 72, x0 + W * 500 / 501, 102, CC, IRON, 0.35)); o.append(rbox(x0 + W * 500 / 501, 72, x0 + W, 102, RED, RED, 0.6))
    o.append(note(x0 + W / 2, 87, "iron: 500 mm", 12))
    o.append(vec(x0 + W + 40, 87, x0 + W + 4, 87, RED, 1.4, head=7)); o.append(note(x0 + W + 44, 87, "gap: 1 mm", 12, anchor="start", color=RED))
    o.append(note(x0, 142, "ampere-turns (MMF) used up", 12, anchor="start"))
    f_i, f_g = 497.5, 995
    xs = x0 + W * f_i / (f_i + f_g)
    o.append(rbox(x0, 152, xs, 182, CC, IRON, 0.35)); o.append(rbox(xs, 152, x0 + W, 182, RED, RED, 0.35))
    o.append(note((x0 + xs) / 2, 167, "iron: 498 AT", 12)); o.append(note((xs + x0 + W) / 2, 167, "gap: 995 AT", 12, color=RED))
    o.append(note(340, 215, "The gap is 1/500 of the length but takes 2/3 of the MMF.", 12))
    o.append(note(340, 233, "1 mm of air is 'worth' 1000 mm of this iron (μr = 1000).", 12))
    write("em1-mmf-share", svg(680, 250, "\n".join(o)))


def fig_parallel_shell():
    o = []
    x, y, w, h = 30, 50, 300, 220
    t = 30
    d = (f"M {x} {y} H {x + w} V {y + h} H {x} Z "
         f"M {x + t} {y + t} V {y + h - t} H {x + w / 2 - t} V {y + t} Z "
         f"M {x + w / 2 + t} {y + t} V {y + h - t} H {x + w - t} V {y + t} Z")
    o.append(f'<path d="{d}" fill="{IRON}" fill-opacity="0.25" fill-rule="evenodd" stroke="currentColor" stroke-width="1.6"/>')
    o.append(turns(x + w / 2, y + 70, 6, 16, 42, 6))
    o.append(note(x + w / 2, y + h + 18, "coil NI on the centre limb (width 2t)", 12, color=BLUE))
    m = t / 2
    o.append(rbox(x + m, y + m, x + w / 2, y + h - m, GREEN, dash="6 4", width=1.5))
    o.append(rbox(x + w / 2, y + m, x + w - m, y + h - m, GREEN, dash="6 4", width=1.5))
    o.append(head(x + w / 2, y + 55, 270, GREEN)); o.append(head(x + m, y + 140, 90, GREEN)); o.append(head(x + w - m, y + 140, 90, GREEN))
    o.append(note(x + w / 2 + 12, y + 48, "Φ", 14, italic=True, color=GREEN, anchor="start"))
    o.append(note(x + t + 8, y + 110, "Φ1", 13, italic=True, color=GREEN, anchor="start"))
    o.append(note(x + w - t - 8, y + 110, "Φ2", 13, italic=True, color=GREEN, anchor="end"))
    o.append(title(x + w / 2, 24, "Shell-type core"))
    # equivalent circuit
    ex = 420
    o.append(title(540, 24, "Its magnetic circuit"))
    o.append(source(ex, 160)); o.append(note(ex - 26, 160, "NI", 13, anchor="end", color=BLUE))
    o.append(cline(ex, 142, ex, 80)); o.append(cline(ex, 178, ex, 240))
    o.append(cline(ex, 80, ex + 20, 80)); o.append(resistor_h(ex + 20, ex + 90, 80)); o.append(cline(ex + 90, 80, ex + 220, 80))
    o.append(note(ex + 55, 62, "S centre", 12))
    for xx, lab in ((ex + 140, "S1"), (ex + 220, "S2")):
        o.append(cline(xx, 80, xx, 125)); o.append(resistor_v(xx, 125, 195)); o.append(cline(xx, 195, xx, 240))
        o.append(note(xx + 14, 160, lab, 12, anchor="start"))
    o.append(cline(ex, 240, ex + 220, 240)); o.append(dot(ex + 140, 80)); o.append(dot(ex + 140, 240))
    o.append(vec(ex + 95, 80, ex + 125, 80, GREEN, 2)); o.append(note(ex + 110, 98, "Φ", 13, italic=True, color=GREEN))
    o.append(lines(540, 275, ["Φ = Φ1 + Φ2 at the junction (like KCL)", "S total = S centre + (S1 parallel S2)"], 12))
    write("em1-parallel-shell", svg(680, 305, "\n".join(o)))


def fig_fringing_leakage():
    o = []
    # (a) fringing
    o.append(title(160, 24, "(a) Fringing at an air gap"))
    o.append(rbox(80, 50, 240, 120, CC, IRON, 0.3)); o.append(rbox(80, 160, 240, 230, CC, IRON, 0.3))
    for k in range(7):
        xx = 95 + k * 21.7
        o.append(cline(xx, 120, xx, 160, GREEN, 1.5)); o.append(head(xx, 147, 90, GREEN, 7))
    for s in (-1, 1):
        for j, b in enumerate((14, 28)):
            xe = 80 if s < 0 else 240
            p0, p3 = (xe - s * 4, 120), (xe - s * 4, 160)
            p1, p2 = (xe + s * b, 128), (xe + s * b, 152)
            o.append(bez(p0, p1, p2, p3, GREEN, 1.3))
    o.append(note(160, 255, "lines bulge out at the edges, so the gap's", 12))
    o.append(note(160, 271, "effective area is a little bigger than the iron face", 12))
    # (b) leakage
    o.append(title(500, 24, "(b) Leakage flux"))
    x, y, w, h, t = 400, 60, 200, 170, 30
    o.append(core(x, y, w, h, t))
    o.append(turns(x + t / 2, y + 50, 5, 16, 26, 6))
    o.append(turns(x + w - t / 2, y + 50, 5, 16, 26, 6, RED))
    o.append(rbox(x + t / 2, y + t / 2, x + w - t / 2, y + h - t / 2, GREEN, dash="6 4", width=1.5))
    o.append(head(x + w / 2, y + t / 2, 0, GREEN))
    o.append(note(x + w / 2, y + t + 16, "mutual (useful) flux", 11, color=GREEN))
    p0, p1, p2, p3 = (x + t / 2, y + 40), (x - 60, y + 30), (x - 60, y + 140), (x + t / 2, y + 130)
    o.append(bez(p0, p1, p2, p3, ORANGE, 1.6, dash="4 3")); o.append(bez_head(p0, p1, p2, p3, 0.5, ORANGE))
    o.append(note(x - 50, y + 160, "leakage flux", 11, color=ORANGE))
    o.append(note(500, 255, "a little of the primary's flux closes through the air", 12))
    o.append(note(500, 271, "and never links the secondary", 12))
    write("em1-fringing-leakage", svg(680, 290, "\n".join(o)))


# ================================================================ Lesson 3: B-H, domains, hysteresis
def fig_domains():
    o = []
    import random
    rnd = random.Random(7)
    panels = [("H = 0: domains point every way", "B = 0", 0.0),
              ("medium H: many domains turn", "B rises fast", 0.65),
              ("large H: almost all lined up", "saturated: B stops rising", 1.0)]
    for p, (t1, t2, frac) in enumerate(panels):
        x0, y0, cell = 30 + p * 220, 50, 42
        for i in range(4):
            for j in range(4):
                x, y = x0 + j * cell, y0 + i * cell
                o.append(rbox(x, y, x + cell, y + cell, GRAY, width=1))
                ang = rnd.uniform(0, 360)
                if frac >= 1.0 or rnd.random() < frac:
                    ang = rnd.uniform(-12, 12) if frac < 1.0 else 0
                cxm, cym = x + cell / 2, y + cell / 2
                a = math.radians(ang)
                o.append(vec(cxm - 14 * math.cos(a), cym + 14 * math.sin(a), cxm + 14 * math.cos(a), cym - 14 * math.sin(a), RED, 1.8, head=7))
        o.append(note(x0 + 2 * cell, y0 + 4 * cell + 22, t1, 12))
        o.append(note(x0 + 2 * cell, y0 + 4 * cell + 39, t2, 12, color=GREEN))
        if p > 0:
            o.append(vec(x0 + 20, 30, x0 + 150, 30, BLUE, 2)); o.append(note(x0 + 160, 30, "H", 13, italic=True, color=BLUE, anchor="start"))
    o.append(note(340, 300, "Each square is a domain: a tiny region already fully magnetised. Magnetising only lines them up.", 12))
    write("em1-domains", svg(680, 315, "\n".join(o)))


def fig_mu_curve():
    o = []
    X, Y, parts = axes(70, 40, 520, 200, 0, 6, 0, 1.0, "H", "μr (relative)")
    o += parts

    def b(h):
        return 1.6 * math.tanh((h / 1.4) ** 1.6)

    def mu(h):
        return b(h) / h
    mx = max(mu(0.05 + k * 0.01) for k in range(600))
    pts = [(X(h), Y(mu(h) / mx)) for h in [0.05 + k * 0.05 for k in range(120)]]
    o.append(plotline(pts, PURPLE))
    hm = max((0.05 + k * 0.01 for k in range(600)), key=mu)
    o.append(dot(X(hm), Y(1.0), 4, PURPLE))
    o.append(note(X(hm) + 10, Y(1.0) - 12, "largest μr: steep straight part of the B-H curve", 12, anchor="start"))
    o.append(note(X(0.35), Y(0.42), "foot:", 12, anchor="start")); o.append(note(X(0.35), Y(0.34), "small", 12, anchor="start"))
    o.append(note(X(3.6), Y(0.55), "saturation: μr keeps falling", 12, anchor="start"))
    o.append(note(330, 292, "μr = B ÷ (μ0 H) is the slope of the line from the origin to the point on the B-H curve.", 12))
    write("em1-mu-curve", svg(680, 305, "\n".join(o)))


def fig_loop_trace():
    o = []
    cx, cy, sx, sy, k, hc, hm = 300, 175, 70, 110, 0.55, 0.45, 2.6
    o.append(cline(cx - 220, cy, cx + 220, cy)); o.append(cline(cx, cy - 145, cx, cy + 145))
    o.append(note(cx + 228, cy, "H", 13, italic=True, anchor="start")); o.append(note(cx + 8, cy - 145, "B", 13, italic=True, anchor="start"))

    def up(h):
        return math.tanh((h - hc) / k)

    def dn(h):
        return math.tanh((h + hc) / k)
    hs = [-hm + i * 2 * hm / 120 for i in range(121)]
    o.append(plotline([(cx + h * sx, cy - sy * up(h)) for h in hs], BLUE))
    o.append(plotline([(cx + h * sx, cy - sy * dn(h)) for h in hs], RED))
    init = [(cx + h * sx, cy - sy * 0.97 * math.tanh((h / 1.1) ** 2) if h > 0 else cy) for h in [i * hm / 80 for i in range(81)]]
    o.append(plotline(init, GRAY, 1.6, dash="5 4"))
    # arrows on branches
    for h, f, col, ang in ((0.9, up, BLUE, -60), (-0.9, dn, RED, 120)):
        x, y = cx + h * sx, cy - sy * f(h)
        o.append(head(x, y, ang, col, 10))
    br = dn(0)
    pts = {"a": (cx + hm * sx, cy - sy * dn(hm)), "b": (cx, cy - sy * br), "c": (cx - hc * sx, cy),
           "d": (cx - hm * sx, cy - sy * up(-hm)), "e": (cx, cy + sy * br), "f": (cx + hc * sx, cy)}
    for key, (x, y) in pts.items():
        o.append(dot(x, y, 4))
    o.append(note(pts["a"][0], pts["a"][1] - 16, "a: saturation", 12, anchor="end"))
    o.append(note(pts["b"][0] - 8, pts["b"][1] - 12, "b: Br (H = 0)", 12, anchor="end"))
    o.append(note(pts["c"][0] - 6, pts["c"][1] + 16, "c: −Hc", 12, anchor="end"))
    o.append(note(pts["d"][0] - 8, pts["d"][1] + 10, "d: saturation the other way", 12, anchor="start"))
    o.append(note(pts["e"][0] + 8, pts["e"][1] + 12, "e: −Br", 12, anchor="start"))
    o.append(note(pts["f"][0] + 6, pts["f"][1] - 14, "f: +Hc", 12, anchor="start"))
    o.append(note(cx + 105, cy + 40, "O to a: first magnetisation (dashed)", 11, color=GRAY, anchor="start"))
    o.append(lines(560, 110, ["One cycle:", "a → b → c → d", "(red, H falling)", "d → e → f → a", "(blue, H rising)"], 12, anchor="start", gap=17))
    write("em1-loop-trace", svg(680, 340, "\n".join(o)))


def fig_magnetostriction():
    o = []
    X, Y, parts = axes(70, 30, 520, 90, 0, 40, -1.2, 1.2, "t (ms)", "B")
    o += parts
    o.append(plotline(curve(lambda t: math.sin(2 * math.pi * 50 * t / 1000), 0, 40, X, Y, 200), GREEN))
    o.append(note(X(20), 18, "flux density B at 50 Hz: two cycles in 40 ms", 12, color=GREEN))
    X2, Y2, parts2 = axes(70, 170, 520, 90, 0, 40, 0, 1.2, "t (ms)", "stretch")
    o += parts2
    o.append(plotline(curve(lambda t: math.sin(2 * math.pi * 50 * t / 1000) ** 2, 0, 40, X2, Y2, 200), ORANGE))
    o.append(note(X2(20), 158, "stretch of the iron: four stretches in 40 ms, i.e. 100 Hz", 12, color=ORANGE))
    for t in (5, 15, 25, 35):
        o.append(cline(X(t), Y(math.sin(math.pi * t / 10)), X2(t), Y2(1.0), GRAY, 1, dash="3 3"))
    o.append(note(330, 318, "The iron stretches whether B is positive or negative, so it stretches twice per cycle: hum at 2f.", 12))
    write("em1-magnetostriction", svg(680, 335, "\n".join(o)))


# ================================================================ Lesson 4: induced emf, L, M
def _galvo(cx, cy, needle_deg):
    a = math.radians(90 - needle_deg)
    return (circle(cx, cy, 20) + vec(cx, cy + 8, cx + 17 * math.cos(a), cy + 8 - 17 * math.sin(a), RED, 1.8, head=6)
            + note(cx, cy + 32, "G", 11))


def _helix(x0, cy, n=6, step=14, ry=26, color=BLUE):
    return "\n".join(f'<ellipse cx="{x0 + k * step:.1f}" cy="{cy}" rx="6" ry="{ry}" stroke="{color}" fill="none" stroke-width="1.8"/>'
                     for k in range(n))


def fig_faraday_magnet():
    o = []
    cases = [("magnet pushed in", "needle kicks one way", 35, 1),
             ("magnet held still", "needle at zero: no change, no emf", 0, 0),
             ("magnet pulled out", "needle kicks the other way", -35, -1)]
    for p, (t1, t2, ndl, mv) in enumerate(cases):
        y = 60 + p * 105
        o.append(_helix(330, y, 6, 14, 26))
        o.append(path(f"M 330 {y + 26} V {y + 52} H 495 V {y + 10} H 490", BLUE, 1.6))
        o.append(path(f"M 400 {y + 26} V {y + 40} H 450 V {y + 10}", BLUE, 1.6))
        o.append(_galvo(470, y + 10, ndl))
        mx = 190 if mv >= 0 else 170
        o.append(rbox(mx, y - 12, mx + 50, y + 12, RED, RED, 0.35)); o.append(rbox(mx + 50, y - 12, mx + 100, y + 12, BLUE, BLUE, 0.35))
        o.append(note(mx + 25, y, "S", 12, weight="700")); o.append(note(mx + 75, y, "N", 12, weight="700"))
        if mv > 0:
            o.append(vec(mx, y - 24, mx + 60, y - 24, ORANGE, 2))
        elif mv < 0:
            o.append(vec(mx + 60, y - 24, mx, y - 24, ORANGE, 2))
        o.append(note(30, y - 6, t1, 12, anchor="start", weight="600"))
        o.append(note(515, y + 10, t2, 12, anchor="start"))
    o.append(note(340, 365, "An emf appears only while the flux through the coil is changing (Faraday, 1831).", 12))
    write("em1-faraday-magnet", svg(760, 380, "\n".join(o)))


def fig_lenz():
    o = []
    for p, (t1, mv, face, col, t3) in enumerate([("N-pole pushed towards the coil", 1, "N", RED, "the coil's near face becomes N: it pushes back"),
                                                    ("N-pole pulled away from the coil", -1, "S", BLUE, "the coil's near face becomes S: it pulls back")]):
        y = 80 + p * 150
        o.append(title(340, y - 55, t1))
        o.append(rbox(60, y - 14, 120, y + 14, BLUE, BLUE, 0.35)); o.append(rbox(120, y - 14, 180, y + 14, RED, RED, 0.35))
        o.append(note(90, y, "S", 12, weight="700")); o.append(note(150, y, "N", 12, weight="700"))
        if mv > 0:
            o.append(vec(120, y - 28, 190, y - 28, ORANGE, 2)); o.append(note(155, y - 40, "motion", 11, color=ORANGE))
        else:
            o.append(vec(190, y - 28, 120, y - 28, ORANGE, 2)); o.append(note(155, y - 40, "motion", 11, color=ORANGE))
        o.append(_helix(250, y, 6, 14, 28))
        o.append(note(232, y + 44, face, 15, weight="700", color=col))
        o.append(note(232, y + 60, "induced pole", 10, color=col))
        o.append(lines(360, y - 10, [t3, "(it opposes the change that causes it)"], 12, anchor="start"))
    o.append(note(340, 345, "If the coil helped the motion instead, the magnet would speed up by itself: energy from nothing.", 12))
    write("em1-lenz", svg(700, 360, "\n".join(o)))


def fig_blv():
    o = []
    x0, x1, yt, yb = 80, 520, 70, 230
    for i in range(10):
        for j in range(5):
            xx, yy = x0 + 30 + i * 45, yt + 18 + j * 31
            d = 4
            o.append(cline(xx - d, yy - d, xx + d, yy + d, GREEN, 1.2)); o.append(cline(xx - d, yy + d, xx + d, yy - d, GREEN, 1.2))
    o.append(note(x1 + 20, yt + 18, "B into the page", 12, anchor="start", color=GREEN))
    o.append(cline(x0, yt, x1, yt, CC, 2.4)); o.append(cline(x0, yb, x1, yb, CC, 2.4))
    o.append(resistor_v(x0, yt, yb)); o.append(note(x0 - 14, (yt + yb) / 2, "R", 13, anchor="end"))
    xr = 330
    o.append(rbox(xr - 60, yt, xr, yb, ORANGE, ORANGE, 0.12, width=0.1))
    o.append(cline(xr, yt - 10, xr, yb + 10, PURPLE, 4))
    o.append(vec(xr + 10, (yt + yb) / 2, xr + 70, (yt + yb) / 2, ORANGE, 2.2)); o.append(note(xr + 78, (yt + yb) / 2, "v", 14, italic=True, color=ORANGE, anchor="start"))
    o.append(vec(xr - 14, yb - 30, xr - 14, yt + 30, PURPLE, 2)); o.append(note(xr - 20, yt + 40, "I", 13, italic=True, color=PURPLE, anchor="end"))
    o.append(note(xr + 12, yt - 18, "rod, length l", 12, anchor="start", color=PURPLE))
    o.append(note(xr - 30, yb + 22, "area swept in 1 s = l × v", 12, color=ORANGE))
    o.append(note(300, 290, "Flux cut per second = B × (l × v), so e = Blv.", 12))
    o.append(note(300, 308, "Fleming's right hand: First finger = Field, thuMb = Motion, seCond finger = Current.", 12))
    write("em1-blv", svg(680, 325, "\n".join(o)))


def fig_rotating_coil():
    o = []
    cx, cy = 230, 170
    o.append(rbox(40, 60, 90, 280, RED, RED, 0.3)); o.append(note(65, 170, "N", 16, weight="700"))
    o.append(rbox(370, 60, 420, 280, BLUE, BLUE, 0.3)); o.append(note(395, 170, "S", 16, weight="700"))
    for y in (90, 130, 210, 250):
        o.append(vec(95, y, 362, y, GREEN, 1.4, head=7))
    o.append(note(230, 300, "uniform field B", 12, color=GREEN))
    th = 35
    a = math.radians(th)
    # coil seen edge-on: a line through the centre; its normal makes angle th with B
    ux, uy = -math.sin(a), -math.cos(a)  # along the coil (screen)
    o.append(cline(cx - 80 * ux, cy - 80 * uy, cx + 80 * ux, cy + 80 * uy, BLUE, 4))
    o.append(out_dot(cx + 80 * ux, cy + 80 * uy, 8, BLUE)); o.append(in_cross(cx - 80 * ux, cy - 80 * uy, 8, BLUE))
    nx, ny = math.cos(a), -math.sin(a)
    o.append(vec(cx, cy, cx + 90 * nx, cy + 90 * ny, PURPLE, 2)); o.append(note(cx + 96 * nx, cy + 96 * ny - 6, "normal", 11, color=PURPLE, anchor="start"))
    o.append(path(f"M {cx + 40} {cy} A 40 40 0 0 0 {cx + 40 * math.cos(a):.1f} {cy - 40 * math.sin(a):.1f}", ORANGE, 1.6))
    o.append(note(cx + 52, cy - 12, "ωt", 12, italic=True, color=ORANGE, anchor="start"))
    o.append(lines(450, 70, ["Flux through the coil:", "Φ = BA cos ωt"], 12, anchor="start"))
    o.append(lines(450, 120, ["ωt = 0: coil faces the field,", "flux largest, changing slowest:", "emf zero"], 12, anchor="start"))
    o.append(lines(450, 185, ["ωt = 90°: coil edge-on,", "flux zero, changing fastest:", "emf largest"], 12, anchor="start"))
    o.append(lines(450, 250, ["e = N B A ω sin ωt"], 13, anchor="start", color=PURPLE))
    write("em1-rotating-coil", svg(680, 320, "\n".join(o)))


def fig_self_mutual():
    o = []
    x, y, w, h, t = 140, 60, 280, 190, 34
    o.append(core(x, y, w, h, t))
    o.append(turns(x + t / 2, y + 55, 6, 15, 30, 6))
    o.append(turns(x + w - t / 2, y + 60, 4, 18, 30, 6, RED))
    o.append(note(x + t / 2, y + h + 20, "coil 1: N1 turns, current i1", 12, color=BLUE))
    o.append(note(x + w - t / 2, y + h + 20, "coil 2: N2 turns", 12, color=RED))
    o.append(rbox(x + t / 2, y + t / 2, x + w - t / 2, y + h - t / 2, GREEN, dash="6 4", width=1.5))
    o.append(head(x + w / 2, y + t / 2, 0, GREEN)); o.append(head(x + w / 2, y + h - t / 2, 180, GREEN))
    o.append(note(x + w / 2, y + t + 16, "Φ = N1 i1 ÷ S", 12, color=GREEN))
    p0, p1, p2, p3 = (x + t / 2, y + 50), (x - 70, y + 40), (x - 70, y + 150), (x + t / 2, y + 140)
    o.append(bez(p0, p1, p2, p3, ORANGE, 1.5, dash="4 3")); o.append(bez_head(p0, p1, p2, p3, 0.5, ORANGE))
    o.append(note(x - 50, y + 170, "leakage (k < 1)", 11, color=ORANGE))
    tx = 470
    o.append(lines(tx, 80, ["Coil 1 links its own flux N1 times:", "L1 = N1Φ ÷ i1 = N1² ÷ S"], 12, anchor="start", gap=17))
    o.append(lines(tx, 135, ["The same flux links coil 2 N2 times:", "M = N2Φ ÷ i1 = N1N2 ÷ S"], 12, anchor="start", gap=17))
    o.append(lines(tx, 190, ["No leakage: M² = L1 L2, k = 1"], 12, anchor="start", color=GREEN))
    write("em1-self-mutual", svg(720, 290, "\n".join(o)))


# ================================================================ Lesson 5: force, torque, energy
def fig_catapult():
    o = []
    # (a) main field
    o.append(title(110, 24, "(a) main field"))
    for y in (70, 100, 130, 160, 190):
        o.append(vec(30, y, 190, y, GREEN, 1.4, head=7))
    o.append(note(20, 130, "N", 14, weight="700", color=RED)); o.append(note(200, 130, "S", 14, weight="700", color=BLUE))
    # (b) wire field
    o.append(title(340, 24, "(b) wire alone"))
    o.append(in_cross(340, 130, 9, BLUE))
    for r in (28, 50):
        o.append(circle(340, 130, r, GREEN, width=1.4)); o.append(ring_arrow(340, 130, r, 90, ccw=False)); o.append(ring_arrow(340, 130, r, 270, ccw=False))
    o.append(lines(340, 215, ["current into the page:", "clockwise circles"], 11))
    # (c) together
    cx, cy = 570, 130
    o.append(title(cx, 24, "(c) together"))
    for k, dy in enumerate((-58, -42, -28, -16)):
        o.append(vec(cx - 100, cy + dy, cx + 100, cy + dy, GREEN, 1.4, head=7))
    for dy, bulge in ((22, 26), (48, 52)):
        p0, p1, p2, p3 = (cx - 100, cy + dy), (cx - 30, cy + dy), (cx - 20, cy + bulge + 18), (cx, cy + bulge + 18)
        o.append(bez(p0, p1, p2, p3, GREEN, 1.4))
        q0, q1, q2, q3 = (cx, cy + bulge + 18), (cx + 20, cy + bulge + 18), (cx + 30, cy + dy), (cx + 100, cy + dy)
        o.append(bez(q0, q1, q2, q3, GREEN, 1.4)); o.append(head(cx + 100, cy + dy, 0, GREEN, 7))
    o.append(in_cross(cx, cy, 9, BLUE))
    o.append(vec(cx + 28, cy - 20, cx + 28, cy + 40, ORANGE, 2.6)); o.append(note(cx + 36, cy + 30, "F", 14, italic=True, color=ORANGE, anchor="start"))
    o.append(lines(cx, 215, ["crowded above, thin below:", "the wire is pushed down"], 11))
    o.append(note(340, 262, "Field lines act like stretched rubber bands: the crowded side pushes the wire towards the thin side.", 12))
    o.append(note(340, 280, "Fleming's left hand: First finger = Field, seCond finger = Current, thuMb = Motion (force).", 12))
    write("em1-catapult", svg(680, 295, "\n".join(o)))


def fig_coil_torque():
    o = []
    cx, cy = 230, 160
    o.append(rbox(30, 50, 70, 270, RED, RED, 0.3)); o.append(note(50, 160, "N", 15, weight="700"))
    o.append(rbox(390, 50, 430, 270, BLUE, BLUE, 0.3)); o.append(note(410, 160, "S", 15, weight="700"))
    for y in (62, 232, 262):
        o.append(vec(75, y, 383, y, GREEN, 1.2, head=7))
    o.append(cline(cx - 90, cy, cx + 90, cy, BLUE, 2, dash="6 4"))
    o.append(out_dot(cx - 90, cy, 10, BLUE)); o.append(in_cross(cx + 90, cy, 10, BLUE))
    o.append(vec(cx - 90, cy - 14, cx - 90, cy - 80, ORANGE, 2.6)); o.append(note(cx - 98, cy - 72, "F = NBIl", 12, anchor="end", color=ORANGE))
    o.append(vec(cx + 90, cy + 14, cx + 90, cy + 80, ORANGE, 2.6)); o.append(note(cx + 98, cy + 72, "F = NBIl", 12, anchor="start", color=ORANGE))
    o.append(cline(cx - 90, cy + 30, cx + 90, cy + 30, CC, 1)); o.append(head(cx - 90, cy + 30, 180, CC, 7)); o.append(head(cx + 90, cy + 30, 0, CC, 7))
    o.append(note(cx, cy + 44, "arm b (width of the coil)", 12))
    o.append(path(f"M {cx - 40} {cy - 60} A 70 70 0 0 1 {cx + 40} {cy - 60}", PURPLE, 2)); o.append(head(cx + 40, cy - 60, 40, PURPLE))
    o.append(note(cx, cy - 78, "turns clockwise", 12, color=PURPLE))
    o.append(lines(450, 80, ["Each long side: force NBIl.", "Equal and opposite forces,", "b apart, make a couple:", "T = NBIl × b = NBIA"], 12, anchor="start", gap=17))
    o.append(lines(450, 175, ["This is the position of", "largest torque (coil plane", "along the field). When the", "coil faces the field the two", "forces line up: T = 0."], 12, anchor="start", gap=17))
    write("em1-coil-torque", svg(680, 290, "\n".join(o)))


def fig_lambda_i():
    o = []
    for p, (ttl, lin) in enumerate([("(a) linear (air core): W = W'", True), ("(b) saturating iron: W' > W", False)]):
        ox = 50 + p * 330
        X, Y, parts = axes(ox, 50, 250, 190, 0, 1.0, 0, 1.0, "i", "λ")
        o += parts
        o.append(title(ox + 125, 24, ttl))
        f = (lambda i: 0.85 * i) if lin else (lambda i: 0.95 * math.tanh(2.6 * i) / math.tanh(2.6))
        i0 = 0.9
        pts = curve(f, 0, i0, X, Y, 60)
        # energy: between curve and lambda axis
        o.append(polygon([(X(0), Y(0))] + pts + [(X(0), Y(f(i0)))], BLUE, BLUE, 0.25, 0.1))
        o.append(polygon([(X(0), Y(0))] + pts + [(X(i0), Y(0))], ORANGE, ORANGE, 0.25, 0.1))
        o.append(plotline(pts, CC, 2.2))
        o.append(cline(X(i0), Y(0), X(i0), Y(f(i0)), GRAY, 1, dash="4 3")); o.append(cline(X(0), Y(f(i0)), X(i0), Y(f(i0)), GRAY, 1, dash="4 3"))
        o.append(note(X(0.22) if lin else X(0.12), Y(0.62) if lin else Y(0.72), "W", 14, italic=True, color=BLUE))
        o.append(note(X(0.65), Y(0.2), "W'", 14, italic=True, color=ORANGE))
        o.append(note(X(0) - 8, Y(f(i0)), "λ", 12, italic=True, anchor="end"))
    o.append(note(340, 300, "Energy W = ∫ i dλ (area next to the λ-axis);  co-energy W' = ∫ λ di (area next to the i-axis);  W + W' = λ i", 12))
    write("em1-lambda-i", svg(680, 315, "\n".join(o)))


def fig_electromagnet_pull():
    o = []
    x, y = 120, 40
    d = f"M {x} {y} H {x + 240} V {y + 150} H {x + 180} V {y + 60} H {x + 60} V {y + 150} H {x} Z"
    o.append(path(d, CC, 1.6, fill=IRON, op=0.3))
    o.append(turns(x + 30, y + 75, 4, 15, 26, 6)); o.append(turns(x + 210, y + 75, 4, 15, 26, 6))
    g = 26
    o.append(rbox(x - 10, y + 150 + g, x + 250, y + 200 + g, CC, IRON, 0.3))
    o.append(note(x + 120, y + 175 + g, "armature (movable)", 12))
    for xx in (x + 30, x + 210):
        o.append(rbox(xx - 30, y + 150, xx + 30, y + 150 + g, RED, RED, 0.15, width=1))
        for k in range(4):
            o.append(cline(xx - 22 + k * 15, y + 152, xx - 22 + k * 15, y + 148 + g, GREEN, 1.4))
    o.append(note(x - 18, y + 150 + g / 2, "gap x", 12, anchor="end", color=RED))
    o.append(vec(x + 120, y + 240 + g, x + 120, y + 205 + g, ORANGE, 2.6)); o.append(note(x + 130, y + 236 + g, "F (pull)", 12, color=ORANGE, anchor="start"))
    o.append(rbox(x - 10, y + 150 + g - 8, x + 250, y + 200 + g - 8, ORANGE, dash="4 3", width=1))
    o.append(note(x + 262, y + 150 + g - 8, "moved up by dx", 11, color=ORANGE, anchor="start"))
    tx = 440
    o.append(lines(tx, 60, ["Close each gap by a tiny dx:", "gap volume lost = A dx", "energy released = (B²/2μ0) A dx", "work done = F dx"], 12, anchor="start", gap=18))
    o.append(lines(tx, 150, ["So F = B²A/(2μ0) per pole face.", "Two faces: add the two forces."], 12, anchor="start", gap=18, color=ORANGE))
    write("em1-electromagnet-pull", svg(680, 330, "\n".join(o)))


def fig_two_fields():
    o = []
    cx, cy = 170, 160
    o.append(circle(cx, cy, 110, CC, IRON, 0.15)); o.append(circle(cx, cy, 65, CC, IRON, 0.3))
    o.append(note(cx, 30, "stator (outer) and rotor (inner)", 12))
    o.append(vec(cx, cy, cx + 100, cy, BLUE, 3)); o.append(note(cx + 116, cy + 2, "Fs", 13, anchor="start", color=BLUE))
    a = math.radians(50)
    o.append(vec(cx, cy, cx + 60 * math.cos(a), cy - 60 * math.sin(a), RED, 3)); o.append(note(cx + 30, cy - 85, "Fr", 13, anchor="start", color=RED))
    o.append(lines(cx - 150, cy + 150, ["Fs = stator field (blue), Fr = rotor field (red)"], 12, anchor="start"))
    o.append(path(f"M {cx + 35} {cy} A 35 35 0 0 0 {cx + 35 * math.cos(a):.1f} {cy - 35 * math.sin(a):.1f}", ORANGE, 1.6))
    o.append(note(cx + 44, cy - 16, "δ", 13, italic=True, color=ORANGE, anchor="start"))
    o.append(note(cx, cy + 170, "the rotor field is pulled towards the stator field", 12))
    X, Y, parts = axes(400, 60, 220, 150, 0, 180, 0, 1.15, "δ (degrees)", "torque")
    o += parts
    o.append(plotline(curve(lambda d: math.sin(math.radians(d)), 0, 180, X, Y), ORANGE))
    for v in (90, 180):
        o.append(note(X(v), Y(0) + 13, str(v), 11))
    o.append(note(X(90), Y(1.0) - 12, "largest at 90°", 12))
    o.append(note(510, 285, "T is proportional to Fs × Fr × sin δ", 12, color=ORANGE))
    write("em1-two-fields", svg(680, 345, "\n".join(o)))


# ================================================================ Lesson 6: transformer principle and construction
def fig_power_chain():
    o = []
    boxes = [(20, "generator", "11 kV"), (140, "step-up", "11 → 400 kV"), (300, "line, 400 kV", "small current"),
             (460, "step-down", "400 → 11 kV"), (580, "homes", "230 V")]
    for x, a, b in boxes:
        w = 120 if a.startswith("line") else 100
        col = RED if a.startswith("line") else (BLUE if "step" in a else CC)
        o.append(tbox(x, 60, x + w, 120, [a, b], col))
    for x1, x2 in ((120, 140), (240, 300), (420, 460), (560, 580)):
        o.append(vec(x1, 90, x2, 90, CC, 1.8, head=7))
    o.append(lines(340, 160, ["100 MW at 11 kV needs about 5250 A; at 400 kV only about 144 A (36 times less).",
                              "Line loss I²R falls as the square: about 1300 times less. That is why we step up for sending",
                              "and step down for using, and only a transformer can do it so simply (98 to 99 % efficient)."], 12))
    write("em1-power-chain", svg(700, 215, "\n".join(o)))


def fig_dc_vs_ac():
    o = []
    for p, (ttl, ac) in enumerate([("DC on the primary", False), ("AC on the primary", True)]):
        ox = 60 + p * 330
        o.append(title(ox + 120, 20, ttl))
        X, Y, parts = axes(ox, 40, 230, 80, 0, 40, -1.2, 1.2, "t", "flux")
        o += parts
        X2, Y2, parts2 = axes(ox, 170, 230, 80, 0, 40, -1.2, 1.2, "t", "emf")
        o += parts2
        if ac:
            o.append(plotline(curve(lambda t: math.sin(math.pi * t / 10), 0, 40, X, Y), GREEN))
            o.append(plotline(curve(lambda t: math.cos(math.pi * t / 10), 0, 40, X2, Y2), PURPLE))
            o.append(note(ox + 120, 285, "flux keeps changing: emf all the time", 12))
        else:
            o.append(plotline([(X(0), Y(0)), (X(1), Y(0.8)), (X(40), Y(0.8))], GREEN))
            o.append(plotline([(X2(0), Y2(0)), (X2(1), Y2(1.1)), (X2(1.5), Y2(0)), (X2(40), Y2(0))], PURPLE))
            o.append(note(ox + 120, 285, "steady flux: no emf (only a blip at switch-on)", 12))
    o.append(note(340, 312, "With DC nothing opposes the primary current except the small winding resistance, so it burns out.", 12, color=RED))
    write("em1-dc-vs-ac", svg(680, 325, "\n".join(o)))


def fig_laminations():
    o = []
    o.append(title(170, 22, "(a) solid core"))
    o.append(rbox(60, 45, 280, 225, CC, IRON, 0.3))
    for i in range(5):
        for j in range(4):
            xx, yy = 85 + i * 42, 70 + j * 44
            d = 4
            o.append(cline(xx - d, yy - d, xx + d, yy + d, GREEN, 1.2)); o.append(cline(xx - d, yy + d, xx + d, yy - d, GREEN, 1.2))
    o.append(rbox(80, 62, 260, 208, RED, r=30, width=2.4))
    o.append(head(170, 62, 0, RED, 10)); o.append(head(170, 208, 180, RED, 10))
    o.append(lines(170, 250, ["one big eddy loop: it encloses much", "flux (big emf) through a wide path", "(low resistance): large current, large loss"], 12))
    o.append(title(510, 22, "(b) laminated core"))
    n = 6
    w = 220 / n
    for k in range(n):
        x1 = 400 + k * w
        o.append(rbox(x1, 45, x1 + w - 4, 225, CC, IRON, 0.3))
        o.append(rbox(x1 + 6, 62, x1 + w - 10, 208, RED, r=6, width=1.6))
        for yy in (90, 135, 180):
            xx, d = x1 + (w - 4) / 2, 3.5
            o.append(cline(xx - d, yy - d, xx + d, yy + d, GREEN, 1.1)); o.append(cline(xx - d, yy + d, xx + d, yy - d, GREEN, 1.1))
    for k in range(n - 1):
        x1 = 400 + (k + 1) * w - 2
        o.append(cline(x1, 45, x1, 225, ORANGE, 2))
    o.append(lines(510, 250, ["thin sheets, insulated (orange): each", "loop encloses little flux and has a narrow,", "long path: small currents, small loss"], 12))
    o.append(note(340, 310, "Flux (green crosses) goes into the page in both cores.", 12, color=GREEN))
    write("em1-laminations", svg(680, 325, "\n".join(o)))


def fig_stepped_core():
    o = []
    r = 70
    designs = [("square", [(0.707, 0.707)]), ("cruciform (2 steps)", [(0.851, 0.526), (0.526, 0.851)]),
               ("3 steps", [(0.906, 0.423), (0.707, 0.707), (0.423, 0.906)])]
    for p, (name, rects) in enumerate(designs):
        cx, cy = 120 + p * 220, 120
        o.append(circle(cx, cy, r, BLUE, BLUE, 0.08, 2))
        for (a, b) in rects:
            o.append(rbox(cx - a * r, cy - b * r, cx + a * r, cy + b * r, CC, IRON, 0.35))
        # area fraction
        hs = sorted(rects, key=lambda q: q[1])
        area, prev = 0.0, 0.0
        for a, b in hs:
            area += 4 * a * (b - prev)
            prev = b
        frac = area / math.pi
        o.append(note(cx, cy + r + 22, name, 12, weight="600"))
        o.append(note(cx, cy + r + 40, f"iron fills about {round(frac * 100)} % of the circle", 12))
    o.append(note(340, 255, "The coil (blue circle) is round. More steps fill the circle better, so for the same iron area the", 12))
    o.append(note(340, 272, "circle, and so each turn of copper, is smaller: less copper, less copper loss.", 12))
    write("em1-stepped-core", svg(680, 290, "\n".join(o)))


def fig_joints():
    o = []

    def frame(ox, oy, joints_on_yoke, col):
        L = 160
        t = 26
        parts = []
        if joints_on_yoke:
            parts += [rbox(ox, oy, ox + L, oy + t, col, col, 0.25), rbox(ox, oy + 120 - t, ox + L, oy + 120, col, col, 0.25),
                      rbox(ox, oy + t + 2, ox + t, oy + 120 - t - 2, col, col, 0.25), rbox(ox + L - t, oy + t + 2, ox + L, oy + 120 - t - 2, col, col, 0.25)]
        else:
            parts += [rbox(ox, oy, ox + t, oy + 120, col, col, 0.25), rbox(ox + L - t, oy, ox + L, oy + 120, col, col, 0.25),
                      rbox(ox + t + 2, oy, ox + L - t - 2, oy + t, col, col, 0.25), rbox(ox + t + 2, oy + 120 - t, ox + L - t - 2, oy + 120, col, col, 0.25)]
        return "\n".join(parts)
    o.append(title(110, 22, "layer 1")); o.append(frame(30, 45, True, BLUE))
    o.append(title(330, 22, "layer 2")); o.append(frame(250, 45, False, ORANGE))
    o.append(title(560, 22, "stacked: 1, 2, 1, 2 ..."))
    o.append(frame(480, 45, True, BLUE)); o.append(frame(480, 45, False, ORANGE))
    o.append(lines(340, 200, ["Layer 1: the yokes run the full length. Layer 2: the limbs do. So each joint of one layer lies on solid iron of the next.",
                              "Flux crosses over to the neighbouring sheet at each joint, so there is no air gap",
                              "running straight through the core: small magnetising current and a strong core."], 12))
    write("em1-joints", svg(680, 255, "\n".join(o)))


def fig_tank_parts():
    o = []
    o.append(rbox(80, 110, 380, 320, CC, "#9ad0ff", 0.2))
    o.append(note(230, 305, "tank filled with oil (insulation + cooling)", 12))
    o.append(core(140, 150, 180, 130, 26))
    o.append(turns(153, 180, 5, 15, 24, 5)); o.append(turns(307, 180, 5, 15, 24, 5, RED))
    for bx, col, lab in ((150, BLUE, "LV bushing"), (300, RED, "HV bushing")):
        for k in range(5):
            o.append(rbox(bx - 9 + k, 108 - (k + 1) * 11, bx + 9 - k, 108 - k * 11 - 2, col, col, 0.2, r=3, width=1.2))
        o.append(note(bx, 40, lab, 12, color=col))
    o.append(rbox(430, 60, 600, 110, CC, "#9ad0ff", 0.25, r=22))
    o.append(note(515, 85, "conservator", 12))
    o.append(path("M 380 130 H 450 V 110", CC, 3))
    o.append(rbox(400, 120, 430, 140, ORANGE, ORANGE, 0.3)); o.append(note(436, 158, "Buchholz relay", 11, color=ORANGE, anchor="start"))
    o.append(path("M 560 110 V 160", CC, 2)); o.append(rbox(545, 160, 575, 215, PURPLE, PURPLE, 0.2, r=4))
    o.append(lines(590, 175, ["breather", "(silica gel)"], 11, anchor="start", color=PURPLE))
    o.append(note(230, 340, "core and windings (LV next to the core) sit inside the tank", 12))
    write("em1-tank-parts", svg(680, 355, "\n".join(o)))


# ================================================================ Lesson 7: emf equation
def fig_avg_emf():
    o = []
    X, Y, parts = axes(70, 40, 540, 200, 0, 360, -1.2, 1.2, "ωt (degrees)", "")
    o += parts
    o.append(plotline(curve(lambda d: -math.cos(math.radians(d)), 0, 360, X, Y), GREEN, 2, dash="6 4"))
    o.append(plotline(curve(lambda d: math.sin(math.radians(d)), 0, 360, X, Y), PURPLE))
    o.append(cline(X(0), Y(2 / math.pi), X(180), Y(2 / math.pi), ORANGE, 1.6, dash="4 3"))
    o.append(cline(X(0), Y(1 / math.sqrt(2)), X(180), Y(1 / math.sqrt(2)), BLUE, 1.6, dash="4 3"))
    o.append(note(X(232), Y(0.98), "rms = 0.707 × peak = 4.44fNΦm", 11, anchor="start", color=BLUE))
    o.append(note(X(232), Y(0.84), "average = 0.637 × peak = 4fNΦm", 11, anchor="start", color=ORANGE))
    o.append(note(X(232), Y(0.70), "(dashed lines, over the first half cycle)", 11, anchor="start", color=GRAY))
    for d in (90, 180, 270, 360):
        o.append(note(X(d), Y(0) + 13, str(d), 11))
    o.append(note(X(8), Y(-1.08), "flux starts at −Φm", 11, anchor="start", color=GREEN))
    o.append(note(X(150), Y(1.17), "flux reaches +Φm after half a cycle", 11, anchor="end", color=GREEN))
    o.append(note(340, 270, "In half a cycle (time 1/2f) the flux (dashed) changes by 2Φm, so the average emf is N × 2Φm × 2f = 4fNΦm.", 12))
    write("em1-avg-emf", svg(700, 285, "\n".join(o)))


def fig_trapezoid():
    o = []
    X, Y, parts = axes(80, 30, 480, 100, 0, 8, 0, 1.2, "t", "flux")
    o += parts
    fl = [(0, 0), (2, 1), (4, 1), (6, 0), (8, 0)]
    o.append(plotline([(X(a), Y(b)) for a, b in fl], GREEN))
    o.append(note(X(1) - 8, Y(0.6), "rising", 11, anchor="end", color=GREEN)); o.append(note(X(3), Y(1) - 12, "flat", 11, color=GREEN))
    o.append(note(X(5) + 8, Y(0.6), "falling", 11, anchor="start", color=GREEN))
    X2, Y2, parts2 = axes(80, 175, 480, 120, 0, 8, -1.2, 1.2, "t", "emf")
    o += parts2
    em = [(0, 1), (2, 1), (2, 0), (4, 0), (4, -1), (6, -1), (6, 0), (8, 0)]
    o.append(plotline([(X2(a), Y2(b)) for a, b in em], PURPLE))
    o.append(note(X2(1), Y2(1) - 12, "+N × slope", 11, color=PURPLE)); o.append(note(X2(3), Y2(0) - 12, "0", 11, color=PURPLE))
    o.append(note(X2(5), Y2(-1) + 14, "−N × slope", 11, color=PURPLE))
    for t in (2, 4, 6):
        o.append(cline(X(t), Y(1.1), X2(t), Y2(-1.1), GRAY, 1, dash="3 3"))
    o.append(note(320, 325, "e = N dΦ/dt: the emf at each moment is N times the slope of the flux graph at that moment.", 12))
    write("em1-trapezoid", svg(680, 340, "\n".join(o)))


def fig_mag_current():
    o = []

    def phi_of_i(i):
        return math.tanh(1.3 * i) / math.tanh(1.3 * 2.0)

    def i_of_phi(p):
        return math.atanh(p * math.tanh(2.6)) / 1.3
    # left: flux vs time
    X1, Y1, p1 = axes(40, 50, 180, 180, 0, 360, -1.1, 1.1, "ωt", "Φ")
    o += p1
    o.append(plotline(curve(lambda d: math.sin(math.radians(d)), 0, 360, X1, Y1), GREEN))
    o.append(title(130, 22, "1. flux: a sine wave"))
    # middle: flux vs i
    X2, Y2, p2 = axes(290, 50, 160, 180, -2.1, 2.1, -1.1, 1.1, "i", "Φ")
    o += p2
    o.append(plotline(curve(phi_of_i, -2.0, 2.0, X2, Y2), CC))
    o.append(title(370, 22, "2. iron's Φ-i curve"))
    # right: current vs time
    X3, Y3, p3 = axes(500, 50, 160, 180, 0, 360, -2.1, 2.1, "ωt", "i")
    o += p3
    o.append(plotline(curve(lambda d: i_of_phi(math.sin(math.radians(d))), 0, 360, X3, Y3, 240), BLUE))
    o.append(plotline(curve(lambda d: i_of_phi(1.0) * 0.55 * math.sin(math.radians(d)), 0, 360, X3, Y3), GRAY, 1.2, dash="4 3"))
    o.append(title(580, 22, "3. current: peaky"))
    for d in (30, 90):
        p = math.sin(math.radians(d))
        o.append(cline(X1(d), Y1(p), X2(i_of_phi(p)), Y2(p), GRAY, 1, dash="3 3"))
        o.append(dot(X2(i_of_phi(p)), Y2(p), 3.5, ORANGE))
    o.append(lines(350, 268, ["Near the peak of the flux the iron saturates, so the current must shoot up for the last bit of flux.",
                              "The current is flat near zero and sharp at the peaks (grey dashed: a sine wave for comparison).",
                              "Such a wave = fundamental + 3rd + 5th ... harmonics, the 3rd being the largest."], 12))
    write("em1-mag-current", svg(700, 320, "\n".join(o)))


def fig_inrush():
    o = []
    X, Y, parts = axes(70, 30, 540, 230, 0, 720, -1.3, 2.3, "ωt (degrees)", "flux ÷ Φm")
    o += parts
    o.append(plotline(curve(lambda d: math.sin(math.radians(d)), 0, 720, X, Y), BLUE))
    o.append(plotline(curve(lambda d: 1 - math.cos(math.radians(d)), 0, 720, X, Y), RED))
    o.append(cline(X(0), Y(1.3), X(720), Y(1.3), ORANGE, 1.4, dash="6 4"))
    o.append(note(X(722), Y(1.3), "saturation", 11, anchor="start", color=ORANGE))
    for v in (1, -1, 2):
        o.append(note(X(0) - 6, Y(v), f"{v}", 11, anchor="end"))
    for d in (180, 360, 540, 720):
        o.append(note(X(d), Y(0) + 13, str(d), 11))
    o.append(note(360, 300, "red: switched on at a voltage zero; flux swings from 0 to 2Φm → deep saturation, inrush", 12, color=RED))
    o.append(note(360, 318, "blue: switched on at a voltage peak; flux follows its normal ±Φm path from the start", 12, color=BLUE))
    write("em1-inrush", svg(720, 330, "\n".join(o)))


# ================================================================ Lesson 8: core losses
def fig_loop_energy():
    o = []
    cx, cy, sx, sy, k, hc, hm = 220, 160, 60, 100, 0.55, 0.45, 2.6

    def up(h):
        return math.tanh((h - hc) / k)

    def dn(h):
        return math.tanh((h + hc) / k)
    hs = [-hm + i * 2 * hm / 120 for i in range(121)]
    upper = [(cx + h * sx, cy - sy * dn(h)) for h in hs]
    lower = [(cx + h * sx, cy - sy * up(h)) for h in hs]
    o.append(polygon(lower + upper[::-1], GREEN, GREEN, 0.22, 0.1))
    o.append(plotline(lower, BLUE)); o.append(plotline(upper, RED))
    o.append(cline(cx - 190, cy, cx + 190, cy)); o.append(cline(cx, cy - 130, cx, cy + 130))
    o.append(note(cx + 196, cy, "H", 13, italic=True, anchor="start")); o.append(note(cx + 8, cy - 130, "B", 13, italic=True, anchor="start"))
    # strip H dB on rising branch
    b0 = 0.55
    h0 = hc + k * math.atanh(b0)
    o.append(rbox(cx, cy - sy * (b0 + 0.06), cx + h0 * sx, cy - sy * b0, ORANGE, ORANGE, 0.5, width=1))
    o.append(vec(cx + h0 * sx + 60, cy - sy * 0.75, cx + h0 * sx / 2 + 6, cy - sy * (b0 + 0.03), ORANGE, 1.4, head=7))
    o.append(note(cx + h0 * sx + 62, cy - sy * 0.75 - 8, "strip: H × dB", 12, anchor="start", color=ORANGE))
    o.append(note(cx - 70, cy + 30, "loop area", 12, color=GREEN))
    tx = 440
    o.append(lines(tx, 60, ["Rising branch (blue): the supply", "puts in ∫H dB per m³.", "Falling branch (red): part of it",
                            "comes back. The difference,", "the area of the loop, stays in", "the iron as heat, every cycle."], 12, anchor="start", gap=17))
    o.append(lines(tx, 190, ["Loss (W) = loop area (J/m³)", "× volume (m³) × f (cycles/s)"], 12, anchor="start", gap=17, color=GREEN))
    write("em1-loop-energy", svg(680, 305, "\n".join(o)))


def fig_eddy_path():
    o = []
    x0, y0, T, H = 140, 40, 200, 240
    o.append(rbox(x0, y0, x0 + T, y0 + H, CC, IRON, 0.3))
    cx = x0 + T / 2
    for i in range(4):
        for j in range(6):
            xx, yy = x0 + 25 + i * 50, y0 + 20 + j * 40
            d = 4
            o.append(cline(xx - d, yy - d, xx + d, yy + d, GREEN, 1.1)); o.append(cline(xx - d, yy + d, xx + d, yy - d, GREEN, 1.1))
    xs = 60
    o.append(rbox(cx - xs, y0 + 14, cx + xs, y0 + H - 14, RED, r=8, width=2.2))
    o.append(head(cx + xs, y0 + H / 2, 90, RED, 10)); o.append(head(cx - xs, y0 + H / 2, 270, RED, 10))
    o.append(rbox(cx + xs - 6, y0 + 14, cx + xs + 6, y0 + H - 14, ORANGE, ORANGE, 0.4, width=0.8))
    o.append(rbox(cx - xs - 6, y0 + 14, cx - xs + 6, y0 + H - 14, ORANGE, ORANGE, 0.4, width=0.8))
    o.append(cline(cx, y0 + H + 14, cx + xs, y0 + H + 14, CC, 1)); o.append(head(cx + xs, y0 + H + 14, 0, CC, 6)); o.append(head(cx, y0 + H + 14, 180, CC, 6))
    o.append(note(cx + xs / 2, y0 + H + 28, "x", 12, italic=True))
    o.append(cline(x0, y0 - 14, x0 + T, y0 - 14, CC, 1)); o.append(head(x0, y0 - 14, 180, CC, 6)); o.append(head(x0 + T, y0 - 14, 0, CC, 6))
    o.append(note(cx, y0 - 26, "thickness t", 12))
    o.append(note(x0 - 10, y0 + H / 2, "height h", 12, anchor="end"))
    o.append(cline(cx, y0, cx, y0 + H, GRAY, 1, dash="3 3"))
    tx = 400
    o.append(lines(tx, 50, ["One sheet seen end-on; the flux B", "goes into the page (green).",
                            "Red: one eddy loop at distance x", "from the centre. Orange: its two", "sides, each of width dx."], 12, anchor="start", gap=17))
    o.append(lines(tx, 150, ["Flux it encloses = B × (2x h),", "so its emf grows with x.", "Loops near the centre enclose", "almost nothing.",
                             "The widest loop (x = t/2) sets", "the size: so a thinner sheet", "means weaker loops everywhere."], 12, anchor="start", gap=17, color=CC))
    write("em1-eddy-path", svg(680, 320, "\n".join(o)))


def fig_loss_vs_f():
    o = []
    X, Y, parts = axes(70, 30, 500, 220, 0, 60, 0, 1.6, "f (Hz)", "loss (constant Bm)")
    o += parts
    a, b = 0.012, 0.00024
    o.append(plotline(curve(lambda f: a * f, 0, 60, X, Y), BLUE))
    o.append(plotline(curve(lambda f: b * f * f, 0, 60, X, Y), RED))
    o.append(plotline(curve(lambda f: a * f + b * f * f, 0, 60, X, Y), CC, 2.4))
    o.append(note(X(60) + 6, Y(a * 60), "hysteresis: grows as f", 12, anchor="start", color=BLUE))
    o.append(note(X(60) + 6, Y(b * 3600), "eddy: grows as f²", 12, anchor="start", color=RED))
    o.append(note(X(60) + 6, Y(a * 60 + b * 3600), "total core loss", 12, anchor="start"))
    for f in (25, 50):
        o.append(note(X(f), Y(0) + 13, str(f), 11))
    o.append(note(320, 305, "Double the frequency (same Bm): hysteresis loss doubles, eddy loss becomes four times.", 12))
    write("em1-loss-vs-f", svg(720, 320, "\n".join(o)))


# ================================================================ Lesson 9: ideal transformer
def fig_ideal_symbol():
    o = []
    o.append(source(60, 150)); o.append(note(34, 150, "V1", 13, italic=True, anchor="end"))
    o.append(cline(60, 132, 60, 70)); o.append(cline(60, 168, 60, 230))
    o.append(cline(60, 70, 200, 70)); o.append(cline(60, 230, 200, 230))
    o.append(coil_v(200, 90, 210, 5, BLUE)); o.append(cline(200, 70, 200, 90)); o.append(cline(200, 210, 200, 230))
    o.append(cline(232, 80, 232, 220, CC, 2)); o.append(cline(242, 80, 242, 220, CC, 2))
    o.append(path("M 274 90 a 12 12 0 0 0 0 24 a 12 12 0 0 0 0 24 a 12 12 0 0 0 0 24 a 12 12 0 0 0 0 24 a 12 12 0 0 0 0 24", RED))
    o.append(cline(274, 70, 274, 90)); o.append(cline(274, 210, 274, 230))
    o.append(dot(190, 92, 4)); o.append(dot(286, 92, 4))
    o.append(cline(274, 70, 420, 70)); o.append(cline(274, 230, 420, 230))
    o.append(cline(420, 70, 420, 110)); o.append(rbox(405, 110, 435, 190, CC)); o.append(cline(420, 190, 420, 230))
    o.append(note(445, 150, "load Z", 12, anchor="start"))
    o.append(vec(110, 70, 150, 70, BLUE, 2)); o.append(note(130, 56, "I1 (into the dot)", 12, color=BLUE))
    o.append(vec(320, 70, 360, 70, RED, 2)); o.append(note(345, 56, "I2 (out of the dot)", 12, color=RED))
    o.append(note(200, 250, "N1", 12, color=BLUE)); o.append(note(274, 250, "N2", 12, color=RED))
    o.append(note(237, 270, "a = N1 : N2", 12))
    o.append(note(380, 110, "+", 13)); o.append(note(380, 200, "−", 13)); o.append(note(380, 155, "V2", 13, italic=True))
    o.append(lines(540, 80, ["V1 / V2 = N1 / N2 = a", "I1 / I2 = N2 / N1 = 1/a", "V1 I1 = V2 I2"], 13, anchor="start", gap=22))
    write("em1-ideal-symbol", svg(700, 290, "\n".join(o)))


def fig_amp_turn_chain():
    o = []
    steps = [("1. load switched on", "I2 flows; N2 I2 pushes", "against the core flux"),
             ("2. flux tries to fall", "so E1 falls a hair", "below V1"),
             ("3. V1 − E1 > 0", "drives extra primary", "current I1'"),
             ("4. balance", "N1 I1' = N2 I2: flux", "back to its old value")]
    for k, rows in enumerate(steps):
        x = 20 + k * 168
        o.append(tbox(x, 40, x + 150, 120, list(rows), [ORANGE, RED, BLUE, GREEN][k]))
        if k < 3:
            o.append(vec(x + 150, 80, x + 168, 80, CC, 1.6, head=7))
    o.append(note(350, 150, "The flux is fixed by V1 (Φm = V1 / 4.44fN1). Whatever the secondary takes, the primary must cancel at once.", 12))
    o.append(note(350, 168, "Ideal core (zero reluctance): net ampere-turns must be zero, so N1 I1 = N2 I2 exactly.", 12))
    write("em1-amp-turn-chain", svg(700, 185, "\n".join(o)))


def fig_ideal_phasor():
    o = []
    for p, (ttl, step) in enumerate([("step 1: flux and voltages", 1), ("step 2: add the load currents", 2)]):
        ox, oy = 90 + p * 330, 210
        o.append(title(ox + 110, 22, ttl))
        o.append(vec(ox, oy, ox + 140, oy, GREEN, 2.4)); o.append(note(ox + 146, oy, "Φ (reference)", 12, anchor="start", color=GREEN))
        o.append(vec(ox, oy, ox, oy - 160, BLUE, 2.4)); o.append(note(ox - 8, oy - 160, "V1", 13, italic=True, anchor="end", color=BLUE))
        o.append(vec(ox + 6, oy, ox + 6, oy - 80, PURPLE, 2.4)); o.append(note(ox - 8, oy - 78, "V2 = V1/a", 12, anchor="end", color=PURPLE))
        if step == 1:
            o.append(lines(ox + 70, oy - 130, ["V1 leads Φ by 90°:", "v = N dφ/dt, so the flux", "is the 'integral' of v"], 11, anchor="start", gap=15))
            o.append(note(ox + 70, oy - 70 + 40, "", 11))
        else:
            a = math.radians(90 - 37)
            o.append(vec(ox, oy, ox + 120 * math.cos(a), oy - 120 * math.sin(a), RED, 2.2))
            o.append(note(ox + 124 * math.cos(a) + 4, oy - 124 * math.sin(a), "I2", 13, italic=True, anchor="start", color=RED))
            o.append(vec(ox, oy, ox + 60 * math.cos(a), oy - 60 * math.sin(a), ORANGE, 3.2))
            o.append(note(ox + 64 * math.cos(a) + 14, oy - 64 * math.sin(a) + 22, "I1 = I2/a", 12, anchor="start", color=ORANGE))
            o.append(path(f"M {ox} {oy - 45} A 45 45 0 0 1 {ox + 45 * math.cos(a):.1f} {oy - 45 * math.sin(a):.1f}", CC, 1.2))
            o.append(note(ox + 14, oy - 54, "φ", 12, italic=True))
    o.append(note(350, 250, "Drawn for a step-down transformer (a = 2) with a lagging load: V2 is half of V1 and in phase with it;", 12))
    o.append(note(350, 267, "I1 is half of I2 and in phase with it. Both windings work at the same angle φ: the power factor passes through.", 12))
    write("em1-ideal-phasor", svg(700, 285, "\n".join(o)))


def fig_referral():
    o = []

    def src(x):
        return source(x, 130) + cline(x, 112, x, 70) + cline(x, 148, x, 190)
    o.append(src(50)); o.append(cline(50, 70, 150, 70)); o.append(cline(50, 190, 150, 190))
    o.append(coil_v(150, 90, 170, 4, BLUE)); o.append(cline(150, 70, 150, 90)); o.append(cline(150, 170, 150, 190))
    o.append(cline(178, 85, 178, 175, CC, 2)); o.append(cline(186, 85, 186, 175, CC, 2))
    o.append(path("M 214 90 a 10 10 0 0 0 0 20 a 10 10 0 0 0 0 20 a 10 10 0 0 0 0 20 a 10 10 0 0 0 0 20", RED))
    o.append(cline(214, 70, 214, 90)); o.append(cline(214, 170, 214, 190))
    o.append(cline(214, 70, 300, 70)); o.append(cline(214, 190, 300, 190)); o.append(cline(300, 70, 300, 100))
    o.append(rbox(285, 100, 315, 160, CC)); o.append(cline(300, 160, 300, 190)); o.append(note(325, 130, "Z2", 13, italic=True, anchor="start"))
    o.append(note(182, 210, "a : 1", 12)); o.append(note(50, 210, "V1", 12, italic=True))
    o.append(vec(80, 70, 115, 70, BLUE, 2)); o.append(note(98, 56, "I1", 12, italic=True, color=BLUE))
    o.append(vec(370, 130, 430, 130, ORANGE, 2.4)); o.append(note(400, 112, "same V1, same I1", 11, color=ORANGE))
    o.append(src(480)); o.append(cline(480, 70, 600, 70)); o.append(cline(480, 190, 600, 190)); o.append(cline(600, 70, 600, 100))
    o.append(rbox(585, 100, 615, 160, CC)); o.append(cline(600, 160, 600, 190)); o.append(note(625, 130, "a² Z2", 13, italic=True, anchor="start"))
    o.append(note(480, 210, "V1", 12, italic=True))
    o.append(note(350, 245, "Seen from the supply, the transformer plus Z2 behaves exactly like one impedance a²Z2.", 12))
    write("em1-referral", svg(700, 260, "\n".join(o)))


def fig_dots():
    o = []
    for p, (ttl, flip, dot_top) in enumerate([("right coil wound as a mirror image", True, True),
                                               ("right coil wound the other way", False, False)]):
        ox = 40 + p * 330
        o.append(title(ox + 145, 22, ttl))
        o.append(core(ox + 40, 50, 210, 190, 34))
        for lx, col, fl in ((ox + 57, BLUE, False), (ox + 233, RED, flip)):
            for k in range(5):
                y = 90 + k * 22
                if not fl:
                    o.append(cline(lx - 26, y + 8, lx + 26, y - 8, col, 2.2))
                else:
                    o.append(cline(lx - 26, y - 8, lx + 26, y + 8, col, 2.2))
        o.append(dot(ox + 57, 70, 5))
        o.append(dot(ox + 233, 70 if dot_top else 210, 5))
        o.append(rbox(ox + 57, 67, ox + 233, 223, GREEN, dash="6 4", width=1.4))
        o.append(head(ox + 145, 67, 180, GREEN))
    o.append(lines(350, 268, ["Current going in at a dot makes flux the same way round the core in both windings, so the dotted",
                              "ends are positive at the same instant. Rewind one coil the other way and its dot moves to the other end."], 12))
    write("em1-dots", svg(700, 300, "\n".join(o)))


# ================================================================ Lesson 10: summary
def fig_summary_chain():
    o = []
    row1 = [("current I in N turns", BLUE), ("MMF F = NI", BLUE), ("flux Φ = F ÷ S", GREEN), ("B = Φ ÷ A", GREEN)]
    row2 = [(["changing Φ:", "e = N dΦ/dt"], PURPLE), (["transformer:", "E = 4.44 f N Φm"], PURPLE), (["ideal: V, I, Z", "ratios"], ORANGE), (["core loss:", "Ph + Pe"], RED)]
    for k, (s, col) in enumerate(row1):
        x = 20 + k * 168
        o.append(tbox(x, 30, x + 150, 80, [s], col))
        if k < 3:
            o.append(vec(x + 150, 55, x + 168, 55, CC, 1.6, head=7))
    o.append(path("M 597 80 V 105 H 95 V 125", CC, 1.6)); o.append(head(95, 128, 90, CC, 7))
    for k, (s, col) in enumerate(row2):
        x = 20 + k * 168
        o.append(tbox(x, 130, x + 150, 180, s, col))
        if k < 3:
            o.append(vec(x + 150, 155, x + 168, 155, CC, 1.6, head=7))
    o.append(note(350, 205, "Lessons 1-3: making flux.  Lessons 4-5: what flux does (emf, force).  Lessons 6-9: the transformer.", 12))
    write("em1-summary-chain", svg(700, 220, "\n".join(o)))


def fig_summary_losses():
    o = []
    hdr = ["what changes", "Bm", "hysteresis Ph", "eddy Pe"]
    rows = [["V up, f same", "up as V", "up as V^1.6", "up as V²"],
            ["f up, V same", "down as 1/f", "down (f^−0.6)", "no change"],
            ["V and f up together", "same", "up as f", "up as f²"]]
    xs = [30, 230, 360, 520]
    o.append(rbox(20, 20, 680, 170, CC, r=6))
    for x, h in zip(xs, hdr):
        o.append(note(x, 42, h, 12, anchor="start", weight="600"))
    o.append(cline(20, 56, 680, 56, GRAY, 1))
    for r, row in enumerate(rows):
        y = 82 + r * 32
        for c, (x, s) in enumerate(zip(xs, row)):
            col = [CC, GREEN, BLUE, RED][c]
            o.append(note(x, y, s, 12, anchor="start", color=col))
    o.append(note(350, 195, "All from two lines: Bm is proportional to V/f;  Ph = η Bm^1.6 f V;  Pe = Ke Bm² f² t² V.", 12))
    write("em1-summary-losses", svg(700, 210, "\n".join(o)))


FIGS = {
    "em1-bar-magnet-lines": fig_bar_magnet_lines, "em1-wire-coil-field": fig_wire_coil_field,
    "em1-flux-density": fig_flux_density, "em1-h-ring": fig_h_ring, "em1-iron-vs-air": fig_iron_vs_air,
    "em1-ampere-law": fig_ampere_law, "em1-reluctance-shape": fig_reluctance_shape, "em1-mmf-share": fig_mmf_share,
    "em1-parallel-shell": fig_parallel_shell, "em1-fringing-leakage": fig_fringing_leakage,
    "em1-domains": fig_domains, "em1-mu-curve": fig_mu_curve, "em1-loop-trace": fig_loop_trace,
    "em1-magnetostriction": fig_magnetostriction,
    "em1-faraday-magnet": fig_faraday_magnet, "em1-lenz": fig_lenz, "em1-blv": fig_blv,
    "em1-rotating-coil": fig_rotating_coil, "em1-self-mutual": fig_self_mutual,
    "em1-catapult": fig_catapult, "em1-coil-torque": fig_coil_torque, "em1-lambda-i": fig_lambda_i,
    "em1-electromagnet-pull": fig_electromagnet_pull, "em1-two-fields": fig_two_fields,
    "em1-power-chain": fig_power_chain, "em1-dc-vs-ac": fig_dc_vs_ac, "em1-laminations": fig_laminations,
    "em1-stepped-core": fig_stepped_core, "em1-joints": fig_joints, "em1-tank-parts": fig_tank_parts,
    "em1-avg-emf": fig_avg_emf, "em1-trapezoid": fig_trapezoid, "em1-mag-current": fig_mag_current, "em1-inrush": fig_inrush,
    "em1-loop-energy": fig_loop_energy, "em1-eddy-path": fig_eddy_path, "em1-loss-vs-f": fig_loss_vs_f,
    "em1-ideal-symbol": fig_ideal_symbol, "em1-amp-turn-chain": fig_amp_turn_chain, "em1-ideal-phasor": fig_ideal_phasor,
    "em1-referral": fig_referral, "em1-dots": fig_dots,
    "em1-summary-chain": fig_summary_chain, "em1-summary-losses": fig_summary_losses,
}

if __name__ == "__main__":
    keys = sys.argv[1:] or list(FIGS)
    for key in keys:
        FIGS[key]()
        print("wrote", key)
