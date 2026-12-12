"""Small hand-drawing helpers for the paper figures (lines, dots, coils, labels with subscripts).
All strokes and text use currentColor so the figure follows light and dark mode."""
import re


def ln(x1, y1, x2, y2, w=1.5, dash=False):
    da = ' stroke-dasharray="5 4"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="currentColor" stroke-width="{w}"{da}/>'


def poly(pts, w=1.8, dash=False, close=False):
    da = ' stroke-dasharray="5 4"' if dash else ""
    tag = "polygon" if close else "polyline"
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<{tag} points="{p}" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linejoin="round"{da}/>'


def path(dpath, w=1.8, dash=False):
    da = ' stroke-dasharray="5 4"' if dash else ""
    return f'<path d="{dpath}" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{da}/>'


def dot(x, y, r=3):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="currentColor"/>'


def odot(x, y, r=3.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.5"/>'


def coil(x, y0, y1, turns=4, side=-1):
    """Vertical coil from y0 down/up to y1, bulging to the left (side=-1) or right (side=1)."""
    h = (y1 - y0) / turns
    p = f"M {x} {y0} "
    for i in range(turns):
        ya = y0 + i * h
        p += f"C {x + 12 * side} {ya + h * 0.1:.1f}, {x + 12 * side} {ya + h * 0.9:.1f}, {x} {ya + h:.1f} "
    return f'<path d="{p}" fill="none" stroke="currentColor" stroke-width="1.6"/>'


def label(x, y, s, size=13, anchor="middle", italic=False):
    """Text where a_b becomes a with subscript b (b up to the next space), e.g. "V_in = 3300 V"."""
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"_\{([^}]*)\}|_(\S+)", lambda m: f'<tspan baseline-shift="sub" font-size="{size - 3}">{m.group(1) or m.group(2)}</tspan>', s)
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" dominant-baseline="middle" '
            f'fill="currentColor"{st}>{s}</text>')


def or_down(cx, top, w=34, h=40, xor=False, bubble=False):
    """OR-family gate drawn pointing down: inputs on the top edge, output at (cx, top + h [+ bubble])."""
    l, r = cx - w / 2, cx + w / 2
    d = (f"M {l} {top} Q {cx} {top + h * 0.28} {r} {top} "
         f"Q {r} {top + h * 0.62} {cx} {top + h} Q {l} {top + h * 0.62} {l} {top} Z")
    out = [f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>']
    if xor:
        out.append(path(f"M {l} {top - 6} Q {cx} {top + h * 0.28 - 6} {r} {top - 6}", w=1.6))
    if bubble:
        out.append(f'<circle cx="{cx}" cy="{top + h + 4}" r="4" fill="none" stroke="currentColor" stroke-width="1.5"/>')
    return "\n".join(out)


def and_right(x, cy, w=36, h=34, bubble=False):
    """AND-family gate pointing right: inputs on the left edge at x, output at (x + w [+ bubble], cy)."""
    t, b = cy - h / 2, cy + h / 2
    d = f"M {x} {t} L {x + w - h / 2} {t} A {h / 2} {h / 2} 0 0 1 {x + w - h / 2} {b} L {x} {b} Z"
    out = [f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="1.6"/>']
    if bubble:
        out.append(f'<circle cx="{x + w + 4}" cy="{cy}" r="4" fill="none" stroke="currentColor" stroke-width="1.5"/>')
    return "\n".join(out)


def or_right(x, cy, w=40, h=34, xor=False, bubble=False):
    """OR-family gate pointing right."""
    t, b = cy - h / 2, cy + h / 2
    d = (f"M {x} {t} Q {x + w * 0.28} {cy} {x} {b} Q {x + w * 0.62} {b} {x + w} {cy} "
         f"Q {x + w * 0.62} {t} {x} {t} Z")
    out = [f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>']
    if xor:
        out.append(path(f"M {x - 6} {t} Q {x + w * 0.28 - 6} {cy} {x - 6} {b}", w=1.6))
    if bubble:
        out.append(f'<circle cx="{x + w + 4}" cy="{cy}" r="4" fill="none" stroke="currentColor" stroke-width="1.5"/>')
    return "\n".join(out)


def zig(x1, y1, x2, y2, n=6, amp=5, lead=0.25, w=1.6):
    """Resistor zigzag along the straight line from (x1, y1) to (x2, y2), with plain leads at both ends."""
    import math
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    nx, ny = -uy, ux
    a, b = L * lead, L * (1 - lead)
    pts = [(x1, y1), (x1 + ux * a, y1 + uy * a)]
    for i in range(n):
        t = a + (b - a) * (i + 0.5) / n
        s = amp if i % 2 == 0 else -amp
        pts.append((x1 + ux * t + nx * s, y1 + uy * t + ny * s))
    pts += [(x1 + ux * b, y1 + uy * b), (x2, y2)]
    return poly(pts, w=w)


def bumps(x1, y, x2, n=4, w=1.6, up=True):
    """Horizontal inductor (n half-loops) from x1 to x2 at height y."""
    h = (x2 - x1) / n
    s = -1 if up else 1
    p = f"M {x1} {y} " + " ".join(f"c {h * 0.1:.1f} {s * 9}, {h * 0.9:.1f} {s * 9}, {h:.1f} 0" for _ in range(n))
    return path(p, w=w)


def gnd(x, y):
    """Ground symbol hanging from (x, y)."""
    return "\n".join([ln(x, y, x, y + 8), ln(x - 9, y + 8, x + 9, y + 8), ln(x - 6, y + 12, x + 6, y + 12),
                      ln(x - 3, y + 16, x + 3, y + 16)])


def arrowto(x1, y1, x2, y2, w=1.3, size=6):
    """Line from (x1, y1) with a filled arrow head at (x2, y2)."""
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - size * math.cos(a - 0.42), y2 - size * math.sin(a - 0.42))
    p2 = (x2 - size * math.cos(a + 0.42), y2 - size * math.sin(a + 0.42))
    return (ln(x1, y1, x2, y2, w=w) +
            f'<polygon points="{x2:.1f},{y2:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="currentColor"/>')


def box(cx, cy, w, h, w_=1.5, dash=False):
    """Rectangle centred at (cx, cy)."""
    da = ' stroke-dasharray="5 4"' if dash else ""
    return (f'<rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" fill="none" '
            f'stroke="currentColor" stroke-width="{w_}"{da}/>')


def diode(x1, y1, x2, y2, size=10):
    """Diode on the straight line from (x1, y1) to (x2, y2), conducting towards (x2, y2) (triangle points that way)."""
    import math
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    nx, ny = -uy, ux
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    a = (mx - ux * size * 0.6, my - uy * size * 0.6)       # base of the triangle
    k = (mx + ux * size * 0.6, my + uy * size * 0.6)       # tip / bar
    tri = [(a[0] + nx * size * 0.7, a[1] + ny * size * 0.7), (a[0] - nx * size * 0.7, a[1] - ny * size * 0.7), k]
    return "\n".join([ln(x1, y1, a[0], a[1]), ln(k[0], k[1], x2, y2), poly(tri, w=1.5, close=True),
                      ln(k[0] + nx * size * 0.7, k[1] + ny * size * 0.7, k[0] - nx * size * 0.7, k[1] - ny * size * 0.7, w=1.8)])


def battery_v(x, y1, y2, plus_top=True):
    """Vertical cell between y1 (top) and y2 (bottom): long plate is the + side."""
    m = (y1 + y2) / 2
    lt, lb = (m - 4, m + 4)
    long_y, short_y = (lt, lb) if plus_top else (lb, lt)
    return "\n".join([ln(x, y1, x, lt), ln(x, lb, x, y2), ln(x - 13, long_y, x + 13, long_y, w=1.8),
                      ln(x - 7, short_y, x + 7, short_y, w=3)])


def battery_h(x1, x2, y, plus_left=True):
    """Horizontal cell between x1 and x2: long plate is the + side."""
    m = (x1 + x2) / 2
    ll, lr = (m - 4, m + 4)
    long_x, short_x = (ll, lr) if plus_left else (lr, ll)
    return "\n".join([ln(x1, y, ll, y), ln(lr, y, x2, y), ln(long_x, y - 13, long_x, y + 13, w=1.8),
                      ln(short_x, y - 7, short_x, y + 7, w=3)])


def csrc(x, y, r=14, up=True):
    """Current source: circle with an arrow inside."""
    s = -1 if up else 1
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.5"/>' +
            arrowto(x, y - s * r * 0.6, x, y + s * r * 0.65))


def vsrc(x, y, r=14):
    """Sinusoidal voltage source: circle with a sine inside."""
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.5"/>' +
            path(f"M {x - r * 0.55} {y} q {r * 0.28} {-r * 0.55} {r * 0.55} 0 t {r * 0.55} 0", w=1.4))


def nmos(x, y):
    """Enhancement n-channel MOSFET, channel at x, centre y; gate lead to the left. Returns (svg, pins)."""
    g = [ln(x, y - 15, x, y + 15, w=2), ln(x - 6, y - 12, x - 6, y + 12, w=1.6), ln(x - 6, y, x - 26, y),
         ln(x, y - 10, x + 16, y - 10), ln(x + 16, y - 10, x + 16, y - 26),
         ln(x + 16, y + 10, x + 16, y + 26), arrowto(x + 16, y + 10, x + 2, y + 10, size=5)]
    return "\n".join(g), {"d": (x + 16, y - 26), "s": (x + 16, y + 26), "g": (x - 26, y)}


def opamp(x, y, w=60, h=60, plus_top=False):
    """Op-amp triangle with its left edge at x, centre y. Returns (svg, pins): inv, non, out."""
    yi, yn = (y - h / 4, y + h / 4) if not plus_top else (y + h / 4, y - h / 4)
    g = [poly([(x, y - h / 2), (x, y + h / 2), (x + w, y)], close=True, w=1.6),
         label(x + 9, yi, "−", size=14), label(x + 9, yn, "+", size=14)]
    return "\n".join(g), {"inv": (x, yi), "non": (x, yn), "out": (x + w, y)}


def switch(x1, y1, x2, y2):
    """Open switch between two terminals (small circles), drawn as a slanted blade from the first."""
    import math
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    nx, ny = -uy, ux
    bx, by = x2 - ux * 4 + nx * 12, y2 - uy * 4 + ny * 12
    return "\n".join([odot(x1, y1, 3), odot(x2, y2, 3), ln(x1 + ux * 3, y1 + uy * 3, bx, by)])


def scr(x1, y1, x2, y2, size=10, gate_side=1):
    """Thyristor: a diode from (x1, y1) to (x2, y2) with a gate lead from the cathode bar."""
    import math
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    nx, ny = -uy * gate_side, ux * gate_side
    kx, ky = (x1 + x2) / 2 + ux * size * 0.6, (y1 + y2) / 2 + uy * size * 0.6
    ex, ey = kx + nx * size * 0.7, ky + ny * size * 0.7
    return diode(x1, y1, x2, y2, size) + ln(ex, ey, ex + nx * 6 + ux * 6, ey + ny * 6 + uy * 6)


def cap_h(x1, x2, y):
    """Horizontal capacitor between x1 and x2."""
    m = (x1 + x2) / 2
    return "\n".join([ln(x1, y, m - 4, y), ln(m - 4, y - 11, m - 4, y + 11, w=1.8), ln(m + 4, y - 11, m + 4, y + 11, w=1.8),
                      ln(m + 4, y, x2, y)])


def cap_v(x, y1, y2):
    """Vertical capacitor between y1 and y2."""
    m = (y1 + y2) / 2
    return "\n".join([ln(x, y1, x, m - 4), ln(x - 11, m - 4, x + 11, m - 4, w=1.8), ln(x - 11, m + 4, x + 11, m + 4, w=1.8),
                      ln(x, m + 4, x, y2)])


def npn(x, y):
    """npn transistor with a vertical base bar at x, centre y, base lead to the left.
    Returns (svg, pins): b, c (top), e (bottom)."""
    g = [ln(x, y - 13, x, y + 13, w=2.2), ln(x, y, x - 20, y), ln(x, y - 6, x + 16, y - 16), ln(x + 16, y - 16, x + 16, y - 28),
         arrowto(x, y + 6, x + 16, y + 16, size=6), ln(x + 16, y + 16, x + 16, y + 28)]
    return "\n".join(g), {"b": (x - 20, y), "c": (x + 16, y - 28), "e": (x + 16, y + 28)}
