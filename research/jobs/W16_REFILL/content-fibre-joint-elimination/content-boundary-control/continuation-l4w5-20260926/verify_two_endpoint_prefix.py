#!/usr/bin/env python3
"""Exact Q[s] oracle for the selected two-endpoint R2 prefix."""
from fractions import Fraction as F

def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a

def add(a, b):
    return trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
                 for i in range(max(len(a), len(b)))])

def scale(c, a):
    return trim([F(c) * x for x in a])

def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)

def deriv(a):
    return trim([i * a[i] for i in range(1, len(a))] or [F(0)])

def val(a, x):
    out = F(0)
    for c in reversed(a):
        out = out*x+c
    return out

s = [F(0), F(1)]
one_less_s = [F(1), F(-1)]
r = mul(mul(mul(s, s), s), [F(-1), F(1)])
A0, B0 = mul(r, r), mul(mul(r, r), r)
f = scale(4, mul(mul(mul(s, s), mul(s, s)),
                  mul(one_less_s, one_less_s)))  # 4 r^2/s^2
A2 = scale(-4, mul(mul(s, s), mul(one_less_s, one_less_s)))
B1 = scale(F(3, 2), mul(r, f))
B2 = [F(0)]

# Exact z^1 and z^2 coefficients of B^2-A^3.
R1 = add(scale(2, mul(B0, B1)), scale(-3, mul(mul(A0, A0), f)))
R2 = add(add(scale(2, mul(B0, B2)), mul(B1, B1)),
         add(scale(-3, mul(mul(A0, A0), A2)),
             scale(-3, mul(A0, mul(f, f)))))
assert R1 == [F(0)] and R2 == [F(0)]

# Both endpoint fibre coefficient tests through z^2: P at 0, Q at 1.
# P_j(0)=0; P_j'(0)=0 for j>=1; Q_j(0)=0 except Q_1.
for coeff in (A0, f, A2):
    assert val(coeff, 0) == 0
assert val(deriv(f), 0) == val(deriv(A2), 0) == 0
for coeff in (B0, B1, B2):
    assert val(coeff, 1) == 0
assert val(deriv(B1), 1) == val(deriv(B2), 1) == 0

# The top literal membership rows H^P_3 and H^Q_5 reduce to degree tests.
U = add(mul(mul(s, s), f), scale(-4, A0))
V = add(mul(mul(s, s), B1), scale(-6, B0))
assert len(U)-1 <= 9
assert V == scale(F(3, 2), mul(r, U)) and len(V)-1 <= 13
print("two-endpoint R1/R2 prefix and top H rows: exact checks PASS")
