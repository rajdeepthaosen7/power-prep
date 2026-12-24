"""Figures of GATE EE 2016, Set 1 (the questions added on 24 Dec 2026). Run: python3 build_2016_set1_more.py. Text format: gridkit.py."""
from gridkit import fig

fig("q-gate2016-s1-qga9", r"""
bx 0,0 6,2.4 
w 0,1.2 6,1.2
w 1.5,0 1.5,2.4
w 3,0 3,2.4
w 4.5,0 4.5,2.4
""")

fig("q-gate2016-s1-qga10", r"""
a -4,0 4.4,0
a 0,-2.4 0,3
t 4.6,-0.1 x
t 0.45,2.9 f(x)
wd -4,1 4,1
wd -4,2 4,2
wd -4,-1 4,-1
wd -4,-2 4,-2
w -3,-2 1,2 3,0
. 1,2 -3,-2 3,0
t -3,-0.3 −3
t -2,-0.3 −2
t -1,-0.3 −1
t 1,-0.3 1
t 2,-0.3 2
t 3,-0.3 3
t -0.25,1.2 1
t -0.25,2.2 2
t -0.35,-0.8 −1
t -0.35,-1.8 −2
""")
