"""Small drawing helpers shared by the concept-figure scripts (hand-made SVG).

Lines and text use currentColor (so figures follow day and night mode); colours are used for meaning.
Use: from figkit import *  (after putting content/tools on sys.path).
"""
import math
import os

from svgkit import arrow_head, svg  # noqa: F401  (re-exported for the scripts)

BLUE = "#2f6bff"
RED = "#e5484d"
GREEN = "#1f9d55"
PURPLE = "#8e4ec6"
ORANGE = "#d9822b"
GRAY = "#8a8f98"
TEAL = "#0f9d9a"
CC = "currentColor"


def writer(out_dir):
    def write(name, content):
        with open(os.path.join(out_dir, name + ".svg"), "w") as f:
            f.write(content)
    return write


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def ctext(x, y, s, color=CC, size=13, anchor="middle", italic=False, weight=None):
    st = ' font-style="italic"' if italic else ""
    wt = f' font-weight="{weight}"' if weight else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" dominant-baseline="middle" '
            f'fill="{color}"{st}{wt}>{esc(s)}</text>')


def note(x, y, s, size=12, anchor="middle", color=CC, weight=None, italic=False):
    return ctext(x, y, s, color, size, anchor=anchor, italic=italic, weight=weight)


def lines(x, y, rows, size=12, anchor="middle", color=CC, gap=15, weight=None):
    return "\n".join(note(x, y + k * gap, r, size, anchor, color, weight) for k, r in enumerate(rows))


def cline(x1, y1, x2, y2, color=CC, width=1.6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}"{d}/>'


def poly(pts, color=CC, width=2.0, dash=None, fill="none", op=1.0):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    fo = f' fill-opacity="{op}"' if fill != "none" else ""
    p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    return (f'<polyline points="{p}" fill="{fill}"{fo} stroke="{color}" stroke-width="{width}" '
            f'stroke-linejoin="round"{d}/>')


def polygon(pts, color=CC, fill=None, op=0.18, width=1.4):
    f = f'fill="{fill}" fill-opacity="{op}"' if fill else 'fill="none"'
    p = " ".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    return f'<polygon points="{p}" stroke="{color}" stroke-width="{width}" {f}/>'


def rbox(x1, y1, x2, y2, color=CC, fill=None, op=0.15, r=0, dash=None, width=1.6):
    f = f'fill="{fill}" fill-opacity="{op}"' if fill else 'fill="none"'
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<rect x="{x1:.1f}" y="{y1:.1f}" width="{x2 - x1:.1f}" height="{y2 - y1:.1f}" rx="{r}" '
            f'stroke="{color}" stroke-width="{width}" {f}{d}/>')


def tbox(x1, y1, x2, y2, rows, color=CC, fill=None, size=12, weight=None, r=6, dash=None):
    """A rounded box with centred lines of text."""
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    n = len(rows)
    out = [rbox(x1, y1, x2, y2, color, fill, r=r, dash=dash)]
    for k, s in enumerate(rows):
        out.append(note(cx, cy + (k - (n - 1) / 2) * (size + 3), s, size, color=CC, weight=weight if k == 0 else None))
    return "\n".join(out)


def circle(cx, cy, r, color=CC, fill=None, op=0.18, width=1.6, dash=None):
    f = f'fill="{fill}" fill-opacity="{op}"' if fill else 'fill="none"'
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" stroke="{color}" stroke-width="{width}" {f}{d}/>'


def dot(x, y, r=3.5, color=CC):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>'


def vec(x1, y1, x2, y2, color=CC, width=2.0, dash=False, head=9):
    """A straight arrow from (x1, y1) to (x2, y2)."""
    d = ' stroke-dasharray="6 4"' if dash else ""
    ang = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - head * math.cos(ang), y2 - head * math.sin(ang)
    px, py = -math.sin(ang) * head * 0.45, math.cos(ang) * head * 0.45
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{color}" stroke-width="{width}"{d}/>'
            f'<polygon points="{x2:.1f},{y2:.1f} {bx + px:.1f},{by + py:.1f} {bx - px:.1f},{by - py:.1f}" fill="{color}"/>')


def path(d, color=CC, width=1.6, fill="none", op=1.0, dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    fo = f' fill-opacity="{op}"' if fill != "none" else ""
    return f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}"{fo}{da}/>'


def resistor_h(x1, x2, y, color=CC, amp=6, n=6):
    """Horizontal resistor as a zig-zag between x1 and x2."""
    pts = [(x1, y)]
    step = (x2 - x1) / (2 * n)
    for k in range(1, 2 * n):
        pts.append((x1 + k * step, y + (amp if k % 2 else -amp)))
    pts.append((x2, y))
    return poly(pts, color, 1.6)


def resistor_v(x, y1, y2, color=CC, amp=6, n=6):
    pts = [(x, y1)]
    step = (y2 - y1) / (2 * n)
    for k in range(1, 2 * n):
        pts.append((x + (amp if k % 2 else -amp), y1 + k * step))
    pts.append((x, y2))
    return poly(pts, color, 1.6)


def coil_v(x, y1, y2, n=4, color=CC):
    h = (y2 - y1) / n
    d = f"M {x:.1f} {y1:.1f} " + "".join(f"a {h / 2:.1f} {h / 2:.1f} 0 0 1 0 {h:.1f} " for _ in range(n))
    return path(d, color)


def coil_h(x1, x2, y, n=4, color=CC):
    w = (x2 - x1) / n
    d = f"M {x1:.1f} {y:.1f} " + "".join(f"a {w / 2:.1f} {w / 2:.1f} 0 0 1 {w:.1f} 0 " for _ in range(n))
    return path(d, color)


def cap_v(x, y, color=CC, w=12, gap=5):
    """Capacitor plates (horizontal plates) centred at (x, y), for a vertical branch."""
    return cline(x - w, y - gap, x + w, y - gap, color, 2) + cline(x - w, y + gap, x + w, y + gap, color, 2)


def cap_h(x, y, color=CC, h=12, gap=5):
    return cline(x - gap, y - h, x - gap, y + h, color, 2) + cline(x + gap, y - h, x + gap, y + h, color, 2)


def source(x, y, r=18, color=CC):
    return (circle(x, y, r, color) +
            path(f"M {x - 9:.1f} {y:.1f} q 4.5 -8 9 0 t 9 0", color))


def ground(x, y, color=CC):
    return (cline(x, y, x, y + 6, color) + cline(x - 10, y + 6, x + 10, y + 6, color) +
            cline(x - 6, y + 10, x + 6, y + 10, color) + cline(x - 2, y + 14, x + 2, y + 14, color))


def axes(ox, oy, w, h, xmin, xmax, ymin, ymax, xlabel="", ylabel="", color=CC):
    """Return (X, Y, parts). ox, oy = top-left of the plotting area; w, h its size."""
    def X(x):
        return ox + (x - xmin) / (xmax - xmin) * w

    def Y(y):
        return oy + (ymax - y) / (ymax - ymin) * h
    yb = Y(0) if ymin <= 0 <= ymax else Y(ymin)
    xl = X(0) if xmin <= 0 <= xmax else X(xmin)
    parts = [cline(xl, yb, X(xmax) + 10, yb, color, 1.2), arrow_head(X(xmax) + 12, yb, "right"),
             cline(xl, Y(ymin), xl, Y(ymax) - 8, color, 1.2), arrow_head(xl, Y(ymax) - 10, "up")]
    if xlabel:
        parts.append(note(X(xmax) + 10, yb + 30, xlabel, 12, anchor="end"))
    if ylabel:
        parts.append(note(xl + 6, Y(ymax) - 8, ylabel, 12, anchor="start"))
    return X, Y, parts


def curve(f, a, b, X, Y, n=120):
    return [(X(a + (b - a) * k / n), Y(f(a + (b - a) * k / n))) for k in range(n + 1)]
