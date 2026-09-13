#!/usr/bin/env python3
"""Exact arithmetic checks for the bridge audit; not a universal proof."""

from math import gcd
import sympy as sp


checks = 0


def ck(value):
    global checks
    assert value
    checks += 1


# P1: degree/corner dictionary on a grid of coprime parameter pairs.
for m in range(2, 13):
    for n in range(m + 1, 16):
        if gcd(m, n) == 1:
            ck(gcd(16 * m, 16 * n) == 16)
            ck((4 * m + 12 * m, 4 * n + 12 * n) == (16 * m, 16 * n))

# P2: exact birational chart and determinant factor.
x, y, r, w, c, kappa = sp.symbols("x y r w c kappa", nonzero=True)
rxy = x * y**3 - c * y
wxy = 1 / y
ck(sp.simplify(rxy.subs({x: w**2 * (c + r * w), y: 1 / w}) - r) == 0)
ck(sp.simplify(wxy.subs(y, 1 / w) - w) == 0)
j_rw_xy = sp.det(sp.Matrix([[sp.diff(rxy, x), sp.diff(rxy, y)],
                            [sp.diff(wxy, x), sp.diff(wxy, y)]]))
ck(sp.simplify(j_rw_xy + y) == 0)
ck(sp.simplify(1 / j_rw_xy + w).subs(y, 1 / w) == 0)

# Images of the four standard descent generators.
xinv, yinv = w**2 * (c + r * w), 1 / w
generators = [
    x * y**3 - c * y,
    x * y**2 - c,
    x * y,
    x,
]
expected = [r, r * w, w * (c + r * w), w**2 * (c + r * w)]
for source, target in zip(generators, expected):
    ck(sp.expand(source.subs({x: xinv, y: yinv}) - target) == 0)

# P3: a linear functional reaches its maximum on a polygon at a vertex.
for m0 in range(1, 20):
    vertices = [(0, 0), (m0, 0), (4 * m0, 12 * m0), (0, 4 * m0)]
    values = [j - i for i, j in vertices]
    ck(values == [0, -m0, 8 * m0, 4 * m0])
    ck(values.count(max(values)) == 1)

# P4: depression of a monic degree-d polynomial by y -> y+s.
a, s, Y = sp.symbols("a s Y", nonzero=True)
# Only the two highest terms can contribute to Y^(d-1); check arbitrary
# integer degrees on a range (the binomial identity is the proof).
for d0 in range(2, 41):
    top_two = (Y + s) ** d0 + a * (Y + s) ** (d0 - 1)
    coeff = sp.expand(top_two).coeff(Y, d0 - 1)
    ck(sp.simplify(coeff - (d0 * s + a)) == 0)
    ck(sp.simplify(coeff.subs(s, -a / d0)) == 0)

print(f"PASS: {checks} exact assertions")
