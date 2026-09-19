#!/usr/bin/env python3
"""Exact replay for 86-q3-actual-q-mixed-polar-obstruction.md.

This checks the finite primary algebra, the literal native Q image at m=1,2,
and the sparse opposite-face capacity control.  It does not claim existence or
nonexistence for native scales m >= 3 or for a general retained-prefix P.
"""

import sympy as sp


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def factor_zero(expr, message):
    require(sp.factor(expr) == 0, message + f": {sp.factor(expr)}")


def sigma_order(expr, sigma):
    poly = sp.Poly(sp.expand(expr), sigma)
    terms = [(mon[0], coeff) for mon, coeff in poly.terms() if coeff != 0]
    require(terms, "valuation requested for zero polynomial")
    return min(exp for exp, _ in terms)


X, sigma, kappa, u, mvar = sp.symbols("X sigma kappa u m")

# Sparse q=3, r=2 seed in the primary chart.
Phi = X**4 - 2 * X**2 * sigma**3 + sigma**6 + X * sigma**9
F = sp.diff(Phi, X)
G = sp.expand(10 * Phi - sigma * sp.diff(Phi, sigma) - X * sp.diff(Phi, X))
Delta = 27 * sigma**9 - 32
require(F == 4 * X**3 - 4 * X * sigma**3 + sigma**9, "primary F")
require(G == 6 * X**4 - 10 * X**2 * sigma**3 + 4 * sigma**6, "primary G")

# The inverse is checked in the fraction-field finite algebra.
inverse_G = (
    -24 / (sigma**6 * Delta)
    + 64 * X / (sigma**12 * Delta)
    + 72 * X**2 / (sigma**9 * Delta)
)
factor_zero(sp.rem(sp.together(G * inverse_G), F, X) - 1, "G inverse modulo F")

res_primary = sp.factor(sp.resultant(F, G, X))
require(res_primary == 8 * sigma**27 * Delta, "primary resultant")
require(sigma_order(res_primary, sigma) == 27, "primary resultant order")

# Check the multiplication determinant in the monic normalization F/4.
F_monic = sp.expand(F / 4)


def basis_coordinates(poly):
    reduced = sp.rem(sp.expand(poly), F_monic, X)
    reduced_poly = sp.Poly(reduced, X)
    return [reduced_poly.coeff_monomial(X**i) for i in range(3)]


M_G = sp.Matrix.hstack(
    *[sp.Matrix(basis_coordinates(G * X**j)) for j in range(3)]
)
require(
    sp.factor(M_G.det()) == sigma**27 * Delta / 32,
    "finite-algebra multiplication determinant",
)


def native_FQ(native_scale):
    """Full native rectangle image after declared-degree homogenization."""
    d0 = 5 * native_scale
    q = {}
    Phi_q = 0
    for i in range(2 * native_scale + 1):
        for j in range(3 * native_scale + 1):
            coeff = sp.symbols(f"q_{native_scale}_{i}_{j}")
            q[i, j] = coeff
            Phi_q += coeff * X**i * sigma ** (d0 - i - j)
    return sp.diff(Phi_q, X), q


def reduced_x2(F_q):
    reduced = sp.rem(sp.expand(F_q), F, X)
    return sp.Poly(reduced, X).coeff_monomial(X**2)


# m=1: F_Q has X-degree <= 1, so the forced X^2 coordinate is zero.
F_q1, _ = native_FQ(1)
h2_1 = reduced_x2(F_q1)
require(h2_1 == 0, "m=1 restricted image has h2=0")
eq_1 = sp.factor(Delta * h2_1 + 72 * kappa * sigma**4)
require(eq_1 == 72 * kappa * sigma**4, "m=1 mixed-polar equation")

# m=2: the full image has exactly sigma-orders 1,...,7 in its X^2 row.
F_q2, q2 = native_FQ(2)
h2_2 = sp.expand(reduced_x2(F_q2))
expected_h2_2 = sum(
    3 * q2[3, j] * sigma ** (7 - j) for j in range(7)
)
require(sp.expand(h2_2 - expected_h2_2) == 0, "m=2 native X^2 image")
h2_poly = sp.Poly(h2_2, sigma)
exponents_h2 = {mon[0] for mon, coeff in h2_poly.terms() if coeff != 0}
require(exponents_h2 == set(range(1, 8)), "m=2 h2 support")
require(
    all(sp.denom(coeff) == 1 for coeff in h2_poly.coeffs()),
    "m=2 h2 has no coefficient denominators",
)
eq_2 = sp.Poly(sp.expand(Delta * h2_2 + 72 * kappa * sigma**9), sigma)
require(eq_2.coeff_monomial(sigma**9) == 72 * kappa, "m=2 sigma^9 obstruction")

# Opposite-face exact sparse control.
Psi = u**6 - 2 * sigma**2 * u**5 + sigma**4 * u**4 + sigma**3
H_op = sp.expand(4 * Psi - sigma * sp.diff(Psi, sigma))
B_op = sp.diff(Psi, u)
res_opposite = sp.factor(sp.resultant(H_op, B_op, u))
require(
    res_opposite == -64 * sigma**15 * (128 * sigma**9 - 729),
    "opposite resultant",
)
require(sigma_order(res_opposite, sigma) == 15, "opposite extra capacity")

A0 = u**6
H0 = u ** (3 * mvar)
factor_zero(
    mvar * sp.diff(A0, u) * H0 - 2 * A0 * sp.diff(H0, u),
    "odd/even opposite-face leading row",
)

primary_order = 27
opposite_order = 6 * 5 + 15
affine_length = 81 - primary_order - opposite_order
require(opposite_order == 45, "opposite polar order")
require(affine_length == 9, "sparse affine residual length")
require(15 + 4 * 2 + 1 - 15 == affine_length, "budget identity")

print("PASS: exact finite-algebra mixed-polar obstruction and sparse opposite control")
print("  Res_X(F,G) =", res_primary)
print("  m=1 forced equation =", eq_1)
print("  m=2 h2 =", h2_2)
print("  Res_u(H,B) =", res_opposite)
print("  primary/opposite/affine orders =", primary_order, opposite_order, affine_length)
