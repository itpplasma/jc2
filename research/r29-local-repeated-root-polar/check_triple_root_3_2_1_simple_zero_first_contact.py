#!/usr/bin/env python3
"""Exact first-contact replay for the [3,2,1] simple-zero chart.

This checker imports the position-honest packet-13 reconstruction from note
19, computes the literal smooth critical branch through g5, and verifies the
first pivot split.  It is intentionally not a closure checker: contacts
after g5 and the H5=0 exceptional branch remain open.
"""
from __future__ import annotations

import contextlib
import io
import runpy

import sympy as sp


HERE = __file__.rsplit("/", 1)[0]
BASE = HERE + "/check_triple_root_3_2_1_double_root_partial.py"

# The base checker reconstructs the global packet-13 C/E bands and retains
# absolute c,h,q.  Suppress only its human-readable output; its assertions
# still execute.
with contextlib.redirect_stdout(io.StringIO()):
    D = runpy.run_path(BASE)

t = D["t"]
c, h, q = D["c"], D["h"], D["q"]
m, b = D["m"], D["b"]
C0, C1, C2, d0 = D["C0"], D["C1"], D["C2"], D["d0"]
smooth_branch = D["smooth_branch"]

# The [3,2,1] partition also requires h+q != 0.  It is checked as a
# partition condition only; it is not used as a Hensel denominator.
u, a, d = D["u"], D["a"], D["d"]
A_global = D["A_global"]
assert sp.factor(sp.diff(A_global, u).subs(u, d) - (h + q) ** 3 * q**2) == 0
assert sp.expand(A_global.subs(u, d)) == 0

g = smooth_branch(m * t + b * t**2, d0 - b * (c + t), 5)
assert g[1] == 0

g2_expected = (4 * C0 * h**3 * q + m**2) / (2 * h**3 * q)
assert sp.factor(g[2] - g2_expected) == 0
assert g[4] == 0

N3 = (
    -4 * C1 * h**4 * m * q**2
    + 8 * b * c * h**7 * q**3
    - 2 * b * h * m**2 * q
    - 8 * d0 * h**7 * q**3
    - h * m**3
    + 3 * m**3 * q
)
assert sp.factor(g[3] + N3 / (8 * h**7 * q**3)) == 0

C0_forced = -m**2 / (4 * h**3 * q)
d0_forced = sp.factor(
    -C1 * m / (2 * h**3 * q)
    + b * c
    - b * m**2 / (4 * h**6 * q**2)
    - m**3 / (8 * h**6 * q**3)
    + 3 * m**3 / (8 * h**7 * q**2)
)
assert sp.factor(g[2].subs(C0, C0_forced)) == 0
assert sp.factor(g[3].subs(d0, d0_forced)) == 0

lambda_forced = sp.factor(m + d0_forced - 2 * b * c)
assert sp.factor(
    lambda_forced
    - (
        m
        - b * c
        - C1 * m / (2 * h**3 * q)
        - b * m**2 / (4 * h**6 * q**2)
        - m**3 / (8 * h**6 * q**3)
        + 3 * m**3 / (8 * h**7 * q**2)
    )
) == 0

# The g5 numerator on the forced g2=g3=0 locus is affine in C2.  Extract it
# from the literal coefficient rather than hand-entering a large polynomial.
g5_forced = sp.cancel(g[5].subs(d0, d0_forced))
g5_num, g5_den = g5_forced.as_numer_denom()
assert sp.factor(g5_den - 128 * h**15 * q**7) == 0
K5 = sp.factor(sp.diff(g5_num, C2))
R5_0 = sp.factor(g5_num.subs(C2, 0))
H5 = (
    -4 * C1 * h**4 * q**2
    - 4 * b * h * m * q
    + 4 * h**7 * q**3
    - 3 * h * m**2
    + 9 * m**2 * q
)
assert sp.factor(K5 - 16 * h**5 * m * q**3 * H5) == 0
assert sp.factor(g5_num - (K5 * C2 + R5_0)) == 0

# On the shared-band suballocation B(a)=0, m=b*h is exact.  The derivative
# there is -b*h, so it is a simple zero at a when m!=0.
B_at_a = sp.factor((m * t + b * t**2).subs(t, -h))
Bprime_at_a = sp.factor(sp.diff(m * t + b * t**2, t).subs(t, -h))
assert sp.factor(B_at_a - h * (b * h - m)) == 0
assert sp.factor(Bprime_at_a.subs(m, b * h) + b * h) == 0
H5_shared = -4 * C1 * h**2 * q**2 - 3 * b**2 * h + 5 * b**2 * q + 4 * h**5 * q**3
assert sp.factor(H5.subs(m, b * h) - h**2 * H5_shared) == 0

# No illegal localization is hidden: h,q,m are the Hensel/simple-zero
# denominators.  h+q and lambda are retained as chart conditions, and H5 is
# only divided out on its explicitly separate nonzero subchart.
assert sp.factor(sp.diff(A_global, u).subs(u, d) - (h + q) ** 3 * q**2) == 0

print("PASS R29 [3,2,1] simple-zero first-contact reduction")
print("g2=(4*C0*h^3*q+m^2)/(2*h^3*q); g3=-N3/(8*h^7*q^3); g4=0")
print("g2=g3=0 forces C0 and d0 over the legal h*q localization")
print("g5 numerator is K5*C2+R5_0, K5=16*h^5*m*q^3*H5")
print("H5!=0: C2 is uniquely fixed; H5=0: retain R5_0=0 as an exceptional branch")
print("shared allocation m=b*h: H5=-4*C1*h^2*q^2-3*b^2*h+5*b^2*q+4*h^5*q^3")
print("scope: fixed packet-13 q=3, ell=0, r=2 [3,2,1] chart through g5 only")
