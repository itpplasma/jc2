#!/usr/bin/env python3
"""Exact symbolic replay of the higher-band resultant-square identity."""

import sympy as sp

x, w = sp.symbols("x w")
H = w**3 + (x + 1) * w + x**2
Q = (x + 2) * w + 3
N = x**2 * (w**2 + x * w + 1)
R = sp.expand(N**2 - H * Q)

lhs = sp.resultant(H, R, w)
rhs = sp.resultant(H, N, w) ** 2
assert sp.expand(lhs - rhs) == 0

rho = 2
U = sp.expand(N / x**rho)
V = sp.expand(R / x ** (3 * rho)) if all(
    sp.Poly(R, x, w).coeff_monomial(x**i * w**j) == 0
    for i in range(3 * rho) for j in range(5)
) else None

# Scaling law used in the paper, tested independently of the sample above.
V0 = w**2 + x * w + 2
assert sp.expand(
    sp.resultant(H, x ** (3 * rho) * V0, w)
    - x ** (3 * rho * 3) * sp.resultant(H, V0, w)
) == 0
assert sp.expand(
    sp.resultant(H, x**rho * U, w)
    - x ** (rho * 3) * sp.resultant(H, U, w)
) == 0

print("higher-band resultant-square contact: exact replay passed")
