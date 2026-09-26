import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "bb2-r7-two-active-cex-search"))
from census3 import analyze_pair_saturated

pairs = [
    ("S1_cusp_swap",       None, None, None, None),
]
import sympy as sp
t = sp.symbols('t')
pairs = [
    ("S1_cusp_swap",       t**2,     t**3,       t**3,     t**2),
    ("S2_cusp_quartic",    t**2,     t**3,       t**3,     t**4 - t),
    ("S3_shift_cusps",     t**2,     t**3 + t,   t**2 + t, t**3),
    ("S4_deg3_deg4",       t**3 - t, t**2,       t**2,     t**4 - t**2),
]
for p in pairs:
    r = analyze_pair_saturated(*p, use_g3=True)
    print(r)
