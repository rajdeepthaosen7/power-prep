"""Figures of GATE EE 2000 (the questions added on 24 Dec 2026). Run: python3 build_2000_more.py. Text format: gridkit.py."""
from gridkit import fig

fig("q-gate2000-2-6", r"""
o 2.7,4.4 5 V
r 2.7,4.4 2.7,2.7 <5 kΩ
npn 2,2 
a 0.4,2 1.2,2 I_B
w 0.4,2 2,2
w 0.4,2 0.4,0.6
g 0.4,0.6
t 3.7,2 β = 50
t 1.7,1.3 0.7 V
r 2.7,1.3 2.7,-0.4 10 kΩ
o 2.7,-0.4 −10 V
""")
