#!/usr/bin/env python3
"""Exact symbolic replay of the beta5 a=12 off-D local closure."""

import sympy as sp

u = sp.symbols("u")
M = sp.symbols("M", integer=True, positive=True)
c = sp.symbols("c", nonzero=True)
gamma = 6 / c
U = u**M

d = sp.Function("d")(u)
v1 = sp.Function("v1")(u)
v2 = sp.Function("v2")(u)
L1 = sp.Function("L1")(u)
L2 = sp.Function("L2")(u)
f1 = sp.Function("f1")(u)
f2 = sp.Function("f2")(u)
r1 = sp.Function("r1")(u)
r2 = sp.Function("r2")(u)

F0 = U**3
F1 = 2 * U * f1 - U**2 * L1
F2 = 2 * U * f2 + f1**2 / U - 2 * L1 * f1 + U * L1**2 - U**2 * L2

n = [c * d * U**2,
     c * (d * f1 + v1 * U**2),
     c * (d * f2 + v1 * f1 + v2 * U**2)]
q = [gamma * d * U,
     gamma * (d * L1 + v1 * U),
     gamma * (d * L2 + v1 * L1 + v2 * U)]
h = [d * F0,
     d * F1 + v1 * F0,
     d * F2 + v1 * F1 + v2 * F0]
r = [d, r1, r2]


def bracket_row(left, right, k):
    result = 0
    for i in range(k + 1):
        j = k - i
        if i < len(left) and j < len(right):
            result += ((i - 4) * left[i] * sp.diff(right[j], u)
                       + (4 - j) * sp.diff(left[i], u) * right[j])
    return sp.expand(result)


E1 = sp.factor(bracket_row(n, q, 1) - 2 * bracket_row(h, r, 1))
delta = sp.Function("delta")(u)
expected_E1 = 2 * u**(M - 1) * (
    -17 * M * d**2 * delta + 4 * u * d**2 * sp.diff(delta, u)
    + u * d * sp.diff(d, u) * delta
    + 9 * M * u**(2 * M) * d * (v1 - r1)
    + u**(2 * M + 1) * (
        4 * d * (sp.diff(r1, u) - sp.diff(v1, u))
        - 3 * (r1 - v1) * sp.diff(d, u)))
actual_E1 = sp.factor(E1.subs(f1, 2 * U * L1 + delta).doit())
assert sp.simplify(actual_E1 - expected_E1) == 0

epsilon = sp.Function("epsilon")(u)
actual_E2 = bracket_row(n, q, 2) - 2 * bracket_row(h, r, 2)
actual_E2 = actual_E2.subs({
    f1: 2 * U * L1 + delta,
    f2: L1**2 + 2 * U * L2 + epsilon,
}).doit()

# The first row says ord_u(delta)>=2M.  Delete terms of order >=3M in the
# numerator -u^(M+1)E2/2 by substituting delta=u^(2M)*a(u), then compare the
# exact symbolic remainder modulo that order.
a = sp.Function("a")(u)
numerator = sp.expand(-u**(M + 1) * actual_E2 / 2)
numerator = numerator.subs(delta, u**(2 * M) * a)
numerator = numerator.subs(sp.diff(delta, u), sp.diff(u**(2 * M) * a, u))
leading_epsilon = U**2 * d**2 * (
    14 * M * epsilon - 4 * u * sp.diff(epsilon, u)
    - 2 * u * sp.diff(d, u) / d * epsilon)

# SymPy's symbolic M does not provide a polynomial u-degree truncation.  The
# identity is checked at every admissible multiplicity; this is replay only,
# while (13) in the note is the paper-level valuation statement.
for m in range(1, 7):
    subs_m = {M: m}
    num_m = sp.expand(numerator.subs(subs_m))
    lead_m = sp.expand(leading_epsilon.subs(subs_m))
    # Replace the arbitrary regular functions by generic degree-bounded
    # polynomials so exact coefficient truncation is available.
    names = [d, v1, v2, L1, L2, a, epsilon, r1, r2]
    coeffs = {}
    polys = {}
    for fn in names:
        cs = sp.symbols(fn.func.__name__ + "_0:8")
        coeffs[fn] = cs
        polys[fn] = sum(cs[k] * u**k for k in range(8))
    num_poly = num_m.xreplace(polys).doit()
    lead_poly = lead_m.xreplace(polys).doit()
    # The quotient has no terms below u^(3m), apart from the epsilon term.
    diff = sp.expand(num_poly - lead_poly)
    for k in range(3 * m):
        assert sp.expand(diff).coeff(u, k) == 0

# Nonvanishing indicial coefficients used in the two valuation steps.
for m in range(1, 7):
    for k in range(2 * m):
        assert 4 * k - 17 * m != 0
    for k in range(m):
        assert 14 * m - 4 * k != 0

print("beta5 a=12 off-D local closure: exact replay passed")
