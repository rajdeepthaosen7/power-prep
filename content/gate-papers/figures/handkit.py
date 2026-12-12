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
