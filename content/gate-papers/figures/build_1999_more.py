"""Figures of GATE EE 1999 (the questions added on 24 Dec 2026). Run: python3 build_1999_more.py. Text format: gridkit.py."""
from gridkit import fig

fig("q-gate1999-2-7", r"""
a 0,0 5,0
t 5.2,0 f
a 0,-0.4 0,3.4 <A (dB)
w 0,0 2.4,0
pg 0 0,0 2.4,0
w 2.4,0 4.2,3
t 1.2,0.3 0 dB
t 2.4,-0.35 f_1
tl 3.6,1.5 6 dB per octave
""")
