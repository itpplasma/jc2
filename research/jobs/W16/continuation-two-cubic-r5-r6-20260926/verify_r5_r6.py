#!/usr/bin/env python3
"""Exact symbolic check of the R5/R6 coefficient formulas."""

import sympy as sp


z = sp.symbols("z")
x = sp.symbols("x1:7")
series = sp.series(
    (1 + sum(x[i - 1] * z**i for i in range(1, 7))) ** sp.Rational(5, 2),
    z,
    0,
    7,
).removeO().expand()
c5 = sp.Poly(series.coeff(z, 5), *x)
c6 = sp.Poly(series.coeff(z, 6), *x)

assert c5.coeff_monomial(x[0] ** 5) == sp.Rational(3, 256)
assert c5.coeff_monomial(x[0] ** 3 * x[1]) == -sp.Rational(5, 32)
assert c5.coeff_monomial(x[0] * x[1] ** 2) == sp.Rational(15, 16)
assert c5.coeff_monomial(x[0] ** 2 * x[2]) == sp.Rational(15, 16)
assert c5.coeff_monomial(x[1] * x[2]) == sp.Rational(15, 4)
assert c5.coeff_monomial(x[0] * x[3]) == sp.Rational(15, 4)
assert c5.coeff_monomial(x[4]) == sp.Rational(5, 2)

y = sp.symbols("y")
boundary = sp.expand(
    c6.coeff_monomial(x[0] ** 6)
    + c6.coeff_monomial(x[0] ** 4 * x[1]) * y
    + c6.coeff_monomial(x[0] ** 2 * x[1] ** 2) * y**2
    + c6.coeff_monomial(x[1] ** 3) * y**3
)
expected = -sp.Rational(5, 1024) + sp.Rational(15, 256) * y - sp.Rational(15, 64) * y**2 + sp.Rational(5, 16) * y**3
assert sp.expand(boundary - expected) == 0
assert sp.factor(1024 * boundary / 5) == (4 * y - 1) ** 3
assert sp.expand(boundary.subs(y, sp.Rational(1, 4))) == 0

print("PASS exact R5 pure-term coefficient and all degree-five partitions")
print(f"PASS exact R6 polar carrier: {sp.factor(boundary)}")
print("PASS cubic boundary is the triple-root condition (4*y-1)^3")
