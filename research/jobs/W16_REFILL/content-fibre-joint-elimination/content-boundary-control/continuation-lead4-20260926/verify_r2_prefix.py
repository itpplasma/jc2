#!/usr/bin/env python3
"""Exact independent check of the R2-P0-prefix coefficient identity."""
from fractions import Fraction as F

# Polynomials are low-to-high coefficient lists over Q.
def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a

def add(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
                 for i in range(n)])

def scale(c, a):
    return trim([F(c) * x for x in a])

def mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)

def derivative(a):
    return trim([i * a[i] for i in range(1, len(a))] or [F(0)])

def value(a, x):
    out = F(0)
    for c in reversed(a):
        out = out * x + c
    return out

def exact_quotient(a, b):
    rem = trim(a)
    q = [F(0)] * max(1, (len(a) - len(b) + 1))
    while rem != [F(0)] and len(rem) >= len(b):
        i = len(rem) - len(b)
        c = rem[-1] / b[-1]
        q[i] = c
        sub = [F(0)] * i + scale(c, b)
        rem = add(rem, scale(-1, sub))
    assert rem == [F(0)]
    return trim(q)

s = [F(0), F(1)]
r = mul(mul(mul(s, s), s), add(s, [F(-1)]))
f = mul(mul(s, s), add(s, [F(-1)]))
a2 = [F(0)]
b2 = scale(F(3, 8), mul(s, add(s, [F(-1)])))
b1 = scale(F(3, 2), mul(r, f))

# Independently expand [z^2](B^2-A^3) for A0=r^2, B0=r^3.
r2 = mul(r, r)
r3 = mul(r2, r)
r4 = mul(r3, r)
coefficient = add(add(scale(2, mul(r3, b2)), mul(b1, b1)),
                  add(scale(-3, mul(r4, a2)), scale(-3, mul(r2, mul(f, f)))))
assert coefficient == [F(0)]
assert exact_quotient(mul(f, f), r) == mul(s, add(s, [F(-1)]))
assert value(f, F(0)) == value(derivative(f), F(0)) == value(b1, F(0)) == 0
assert value(b1, F(1)) == 0
print("R2-P0-prefix: exact R2 identity and endpoint zero checks PASS")
