"""Figures for the 8085 chapter (notes and questions). Hand-made SVG, no schemdraw needed.
Run: python3 build_figures.py. Lines and text use currentColor (day and night mode).
"""
import os

OUT = os.path.dirname(os.path.abspath(__file__))
L = 'stroke="currentColor" fill="none" stroke-width="1.6"'
THIN = 'stroke="currentColor" fill="none" stroke-width="1.1"'
BLUE = "#2f6bff"
RED = "#e5484d"
GREEN = "#1f9d55"
PURPLE = "#8e4ec6"
ORANGE = "#d9822b"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, size=13, anchor="middle", color="currentColor", weight=None, italic=False):
    wt = f' font-weight="{weight}"' if weight else ""
    it = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" dominant-baseline="middle" '
            f'fill="{color}"{wt}{it}>{esc(s)}</text>')


def sub(x, y, base, low, size=13, anchor="middle"):
    """Text with a subscript, e.g. A with 15 below."""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" dominant-baseline="middle" '
            f'fill="currentColor">{esc(base)}<tspan font-size="{size * 0.72:.1f}" dy="4">{esc(low)}</tspan></text>')


def over(x, y, s, size=13, anchor="middle"):
    """Text with a bar over it (active-low signal)."""
    w = 0.62 * size * len(s)
    x0 = x - w / 2 if anchor == "middle" else (x if anchor == "start" else x - w)
    return text(x, y, s, size, anchor) + line(x0, y - size * 0.75, x0 + w, y - size * 0.75, THIN)


def line(x1, y1, x2, y2, attrs=L):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" {attrs}/>'


def poly(pts, attrs=L):
    return '<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f'" {attrs}/>'


def rect(x, y, w, h, color="currentColor", fill="none", sw=1.6, rx=3):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" stroke="{color}" fill="{fill}" stroke-width="{sw}"/>'


def circle(x, y, r=4, fill="none"):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" stroke="currentColor" fill="{fill}" stroke-width="1.4"/>'


def arrow(x, y, d, s=7, color="currentColor"):
    if d == "right":
        p = [(x, y), (x - s, y - s / 2), (x - s, y + s / 2)]
    elif d == "left":
        p = [(x, y), (x + s, y - s / 2), (x + s, y + s / 2)]
    elif d == "up":
        p = [(x, y), (x - s / 2, y + s), (x + s / 2, y + s)]
    else:
        p = [(x, y), (x - s / 2, y - s), (x + s / 2, y - s)]
    return '<polygon points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in p) + f'" fill="{color}"/>'


def svg(w, h, *parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" viewBox="0 0 {w} {h}">\n' + "\n".join(parts) + "\n</svg>\n"


def write(name, content):
    with open(os.path.join(OUT, name + ".svg"), "w", encoding="utf-8") as f:
        f.write(content)


def and_gate(x, y, h=56, nand=False):
    """AND gate body with its left edge at x, top at y. Returns (parts, out_x)."""
    w = h * 0.55
    p = [f'<path d="M {x} {y} L {x + w} {y} A {h / 2} {h / 2} 0 0 1 {x + w} {y + h} L {x} {y + h} Z" {L}/>']
    ox = x + w + h / 2
    if nand:
        p.append(circle(ox + 5, y + h / 2, 5))
        ox += 10
    return p, ox


# ---------------- notes figures ----------------

def block():
    p = []
    # internal data bus
    p.append(rect(20, 40, 640, 16, BLUE, fill="none"))
    p.append(text(340, 48, "8-bit internal data bus", 12, color=BLUE))
    # accumulator, temp, flags, ALU
    p += [rect(30, 80, 90, 34, PURPLE), text(75, 97, "Accumulator A", 12)]
    p += [rect(130, 80, 70, 34), text(165, 97, "Temp reg", 12)]
    p += [rect(30, 130, 90, 34, ORANGE), text(75, 147, "Flags", 12)]
    p.append(f'<path d="M 130 130 L 200 130 L 185 175 L 145 175 Z" stroke="{GREEN}" fill="none" stroke-width="1.6"/>')
    p.append(text(165, 150, "ALU", 13, color=GREEN, weight="bold"))
    for x in (75, 165):
        p.append(line(x, 56, x, 80, THIN))
    p.append(line(165, 175, 165, 190, THIN))
    p.append(poly([(165, 190), (215, 190), (215, 56)], THIN))
    # instruction register and decoder
    p += [rect(230, 80, 100, 30), text(280, 95, "Instruction reg", 12)]
    p += [rect(230, 125, 100, 40), text(280, 139, "Instruction", 12), text(280, 154, "decoder", 12)]
    p.append(line(280, 56, 280, 80, THIN))
    p.append(line(280, 110, 280, 125, THIN))
    # register array
    x0, y0 = 360, 70
    p.append(rect(x0, y0, 180, 175, BLUE))
    p.append(text(x0 + 90, y0 + 12, "Register array", 12, color=BLUE))
    pairs = [("B", "C"), ("D", "E"), ("H", "L")]
    for i, (a, b) in enumerate(pairs):
        yy = y0 + 25 + 28 * i
        p += [rect(x0 + 15, yy, 70, 24), text(x0 + 50, yy + 12, a, 13),
              rect(x0 + 95, yy, 70, 24), text(x0 + 130, yy + 12, b, 13)]
    p += [rect(x0 + 10, y0 + 110, 160, 24), text(x0 + 90, y0 + 122, "Stack pointer SP (16 bit)", 11)]
    p += [rect(x0 + 10, y0 + 140, 160, 24), text(x0 + 90, y0 + 152, "Program counter PC (16 bit)", 11)]
    p.append(line(x0 + 90, 56, x0 + 90, y0, THIN))
    # interrupt and serial
    p += [rect(560, 75, 100, 40), text(610, 89, "Interrupt", 12), text(610, 103, "control", 12)]
    p += [rect(560, 125, 100, 40), text(610, 139, "Serial I/O", 12), text(610, 153, "control", 12)]
    p.append(line(610, 56, 610, 75, THIN))
    # timing and control
    p += [rect(20, 210, 320, 40, RED), text(180, 223, "Timing and control unit", 12, color=RED), text(180, 239, "CLK, ALE, RD, WR, IO/M, S0, S1, READY, HOLD", 11)]
    p.append(line(280, 165, 280, 210, THIN))
    # buffers
    p += [rect(360, 260, 85, 34), text(402, 277, "Address buffer", 11)]
    p += [rect(455, 260, 85, 34), text(497, 277, "Addr/data buffer", 11)]
    p.append(line(450, 245, 402, 260, THIN))
    p.append(line(450, 245, 497, 260, THIN))
    p += [line(402, 294, 402, 318), arrow(402, 324, "down"), text(402, 338, "A15–A8", 12)]
    p += [line(497, 294, 497, 318), arrow(497, 324, "down"), arrow(497, 294, "up"), text(497, 338, "AD7–AD0", 12)]
    p.append(text(180, 280, "40-pin chip, +5 V supply, 8-bit data, 16-bit address", 12, italic=True))
    write("mp1-block", svg(680, 350, *p))


def flags():
    p = [text(250, 18, "Flag register (bits D7 to D0)", 14, weight="bold")]
    names = ["S", "Z", "–", "AC", "–", "P", "–", "CY"]
    cols = [RED, BLUE, None, PURPLE, None, GREEN, None, ORANGE]
    for i, (n, c) in enumerate(zip(names, cols)):
        x = 50 + 50 * i
        p.append(rect(x, 40, 50, 40, c or "currentColor", rx=0))
        p.append(text(x + 25, 60, n, 15, color=c or "currentColor", weight="bold" if c else None))
        p.append(text(x + 25, 95, f"D{7 - i}", 11))
    p.append(text(250, 122, "S = sign (copy of bit 7), Z = zero, AC = carry from bit 3 to 4,", 12))
    p.append(text(250, 140, "P = 1 for an even number of 1s, CY = carry or borrow out of bit 7", 12))
    write("mp1-flags", svg(500, 155, *p))


def demux():
    p = []
    p += [rect(30, 30, 110, 150), text(85, 50, "8085", 15, weight="bold")]
    p += [text(130, 80, "A15–A8", 12, anchor="end"), text(130, 120, "AD7–AD0", 12, anchor="end"), text(130, 160, "ALE", 12, anchor="end")]
    p += [line(140, 80, 430, 80), arrow(436, 80, "right"), text(445, 80, "A15–A8 (high address)", 12, anchor="start")]
    p += [rect(240, 100, 90, 50, BLUE), text(285, 118, "Latch", 13, color=BLUE), text(285, 135, "(74LS373)", 11)]
    p += [line(140, 120, 240, 120), circle(190, 120, 3, "currentColor")]
    p += [poly([(190, 120), (190, 185), (430, 185)]), arrow(436, 185, "right"),
          text(445, 185, "D7–D0 (data, later in the cycle)", 12, anchor="start")]
    p += [line(330, 125, 430, 125), arrow(436, 125, "right"), text(445, 125, "A7–A0 (low address)", 12, anchor="start")]
    p += [poly([(140, 160), (285, 160), (285, 150)], f'stroke="{RED}" fill="none" stroke-width="1.6"'),
          text(150, 205, "ALE = 1: the latch takes the address byte", 11, color=RED, anchor="start")]
    write("mp1-demux", svg(680, 220, *p))


def stack():
    p = [text(300, 16, "PUSH B with SP = 2000H, B = 12H, C = 34H", 14, weight="bold")]

    def column(x, title, rows, sp_row):
        out = [text(x + 60, 40, title, 13, weight="bold")]
        for i, (addr, val) in enumerate(rows):
            y = 55 + 30 * i
            out.append(rect(x + 40, y, 80, 30, rx=0))
            out.append(text(x + 30, y + 15, addr, 12, anchor="end"))
            out.append(text(x + 80, y + 15, val, 13, color=BLUE if val in ("12", "34") else "currentColor"))
        y = 55 + 30 * sp_row + 15
        out += [line(x + 170, y, x + 128, y, f'stroke="{RED}" fill="none" stroke-width="1.6"'), arrow(x + 122, y, "left", color=RED),
                text(x + 175, y, "SP", 13, anchor="start", color=RED)]
        return out

    rows0 = [("1FFDH", "··"), ("1FFEH", "··"), ("1FFFH", "··"), ("2000H", "··")]
    rows1 = [("1FFDH", "··"), ("1FFEH", "34"), ("1FFFH", "12"), ("2000H", "··")]
    p += column(20, "Before", rows0, 3)
    p += column(320, "After", rows1, 1)
    p.append(text(300, 195, "SP − 1 ← B (high byte), SP − 2 ← C (low byte), then SP = SP − 2 = 1FFEH", 12))
    p.append(text(300, 215, "POP B does the opposite: C ← (SP), B ← (SP + 1), SP = SP + 2", 12))
    write("mp1-stack", svg(600, 230, *p))


def nand_cs(name, title=None, bubble="12"):
    """NAND address decoder: four address lines into a NAND gate, one of them (bubble) through an inverting bubble,
    output CS-bar. GATE 2002 Q1.14 has the bubble on A12."""
    p = []
    if title:
        p.append(text(200, 14, title, 13, weight="bold"))
    gx, gy = 150, 30
    g, ox = and_gate(gx, gy, h=100, nand=True)
    p += g
    for i, lab in enumerate(["15", "14", "13", "12"]):
        y = gy + 18 + 21 * i
        p.append(sub(40, y, "A", lab, anchor="start"))
        if lab == bubble:
            p.append(line(70, y, gx - 10, y))
            p.append(circle(gx - 5, y, 5))
        else:
            p.append(line(70, y, gx, y))
    p.append(line(ox, gy + 50, ox + 50, gy + 50))
    p.append(over(ox + 70, gy + 50, "CS"))
    write(name, svg(360, 150, *p))


def decoder14(name):
    """GATE 2014 Set 1 Q52: 3-to-8 decoder (I2 = A15, I1 = A14, I0 = A13), E1 = A12 AND (NOT A11), E2-bar = IO/M-bar,
    E3-bar = WR-bar, output 2 drives the output port."""
    p = []
    # buses
    p += [line(40, 20, 640, 20), arrow(646, 20, "right"), text(655, 20, "AB", 12, anchor="start")]
    p += [line(40, 45, 640, 45), arrow(646, 45, "right"), arrow(500, 45, "left"), text(655, 45, "BDB", 12, anchor="start")]
    # decoder box
    p += [rect(300, 80, 120, 200, rx=0), text(360, 70, "3L×8L decoder", 13)]
    ins = [("2", 100, "15", 270), ("1", 125, "14", 240), ("0", 150, "13", 210)]
    for idx, y, a, xv in ins:
        p += [poly([(xv, 20), (xv, y), (300, y)]), sub(305, y, "I", idx, size=12, anchor="start"), sub(xv - 30, y - 9, "A", a, size=12, anchor="start")]
    # AND gate for E1
    g, ox = and_gate(200, 180, h=44)
    p += g
    p += [poly([(150, 20), (150, 190), (200, 190)]), sub(156, 180, "A", "12", size=12, anchor="start")]
    p += [poly([(110, 20), (110, 214), (190, 214)]), circle(195, 214, 5), sub(116, 204, "A", "11", size=12, anchor="start")]
    p += [line(ox, 202, 300, 202), sub(305, 202, "E", "1", size=12, anchor="start")]
    # E2, E3
    p += [poly([(80, 330), (80, 240), (290, 240)]), circle(295, 240, 5), over(318, 240, "E2", size=12)]
    p += [poly([(230, 330), (230, 265), (290, 265)]), circle(295, 265, 5), over(318, 265, "E3", size=12)]
    p += [text(72, 300, "IO/", 12, anchor="end"), over(73, 300, "M", size=12, anchor="start")]
    p.append(over(246, 315, "WR", size=12))
    p += [line(40, 330, 640, 330), text(655, 330, "BCB", 12, anchor="start")]
    # outputs 0..7
    for k in range(8):
        y = 95 + 24 * k
        p += [text(410, y, str(k), 11, anchor="end"), circle(425, y, 4)]
    # output 2 to the port
    p += [poly([(429, 143), (470, 143), (470, 115), (480, 115)]), circle(484, 115, 4)]
    p += [rect(488, 95, 100, 40, rx=0), text(538, 115, "Output port", 12)]
    p += [line(538, 45, 538, 95), arrow(538, 95, "down")]
    p += [line(538, 135, 538, 165), arrow(538, 170, "down"), rect(498, 172, 80, 22, rx=0), text(538, 205, "Output device", 11)]
    write(name, svg(700, 345, *p))


def rotate07(name):
    """GATE 2007 Q82-83: R1 = rotate right through carry (9-bit loop); R2 = rotate right, LSB goes to MSB and to C."""
    p = []
    for k, (lab, y) in enumerate([("R1:", 40), ("R2:", 120)]):
        p.append(text(40, y, lab, 14, weight="bold"))
        p += [rect(100, y - 14, 150, 28, rx=0), text(175, y, "Reg", 13)]
        p += [rect(290, y - 14, 30, 28, rx=0), text(305, y, "C", 13)]
        p += [line(250, y, 284, y), arrow(290, y, "right")]
        if k == 0:
            p += [poly([(320, y), (340, y), (340, y + 30), (75, y + 30), (75, y), (94, y)]), arrow(100, y, "right")]

        else:
            p += [circle(268, y, 2.5, "currentColor"), poly([(268, y), (268, y + 30), (75, y + 30), (75, y), (94, y)]),
                  arrow(100, y, "right")]

    write(name, svg(370, 165, *p))


if __name__ == "__main__":
    block()
    flags()
    demux()
    stack()
    nand_cs("mp1-nand-decode", "Chip select from a NAND gate", bubble="15")
    nand_cs("q-gate2002-1-14")
    decoder14("q-gate2014-s1-52")
    rotate07("q-gate2007-82")
    rotate07("q-gate2007-82-s")  # the linked question: a figure belongs to one question
    print("figures written")
