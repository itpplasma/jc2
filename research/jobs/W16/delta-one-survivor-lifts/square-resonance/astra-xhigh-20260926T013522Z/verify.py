#!/usr/bin/env python3
"""Bounded behavioral oracles; the universal theorem is proved in result.md."""
import sympy as S

s, t, v, u, c = S.symbols("s t v u c")
h, k = 2, 3


def jac(P, Q):
    return S.expand(S.diff(P, s) * S.diff(Q, t)
                    - S.diff(P, t) * S.diff(Q, s))


def wronskians(P, Q):
    U = S.expand(h * P * S.diff(Q, t) - k * Q * S.diff(P, t))
    V = S.expand(h * P * S.diff(Q, s) - k * Q * S.diff(P, s))
    return U, V


def chart_polynomial(F):
    pulled = S.expand(F.subs({s: 1 / u, t: u**3 * c - u**2},
                            simultaneous=True))
    return S.denom(S.cancel(pulled)) == 1


# Positive control: an actual polynomial Keller pair, with a nonlinear shear.
# Every assertion is computed from the actual pair, not from proposed rows.
P = s + t + s**3
Q = s + 2 * t + 2 * s**3
assert jac(P, Q) == 1
U, V = wronskians(P, Q)
assert S.diff(U, t) == -2
a = S.diff(U, t)
b = U.subs(t, 0)
tau, mu = h + k, h * k
assert S.expand(S.diff(U, s) - S.diff(V, t)) == tau
assert S.expand(U * S.diff(P, s) - V * S.diff(P, t) - h * P) == 0
assert S.expand(U * S.diff(Q, s) - V * S.diff(Q, t) - k * Q) == 0

# Direct pushforward of X(U), independent of the displayed potential formula.
XU = S.expand(U * S.diff(U, s) - V * S.diff(U, t))
pushed_v = S.expand(XU.subs(t, (v - b) / a))
assert pushed_v == tau * v - mu * s
Pbar = S.expand(P.subs(t, (v - b) / a))
Qbar = S.expand(Q.subs(t, (v - b) / a))
assert S.Poly(Pbar, s, v).total_degree() == 1
assert S.Poly(Qbar, s, v).total_degree() == 1
assert S.diff(Pbar, s) * S.diff(Qbar, v) - S.diff(Pbar, v) * S.diff(Qbar, s) == 1 / a
print("PASS: full positive Keller control; pushforward; degree-one conclusion")


def eigenspace_dimension(f, eigenvalue, degree):
    """Independent finite linear algebra on polynomial eigenfunctions."""
    basis = [s**i * v**j for i in range(degree + 1)
             for j in range(degree + 1 - i)]
    output = [S.Poly(S.expand(v * S.diff(m, s)
                             + (tau * v + f) * S.diff(m, v)
                             - eigenvalue * m), s, v) for m in basis]
    exponents = sorted(set().union(*(set(p.monoms()) for p in output)))
    matrix = S.Matrix([[p.coeff_monomial(s**i * v**j) for p in output]
                       for i, j in exponents])
    return len(basis) - matrix.rank()


for eigenvalue in [h, k]:
    assert eigenspace_dimension(S.Integer(0), eigenvalue, 8) == 0
    assert eigenspace_dimension(S.Integer(1), eigenvalue, 8) == 0
    assert eigenspace_dimension(-mu * s, eigenvalue, 8) == 1
print("PASS: degree <= 8 eigenfunction oracle, constant and affine potentials")

# A nonlinear potential cannot have the required spectrum at all equilibria.
f = s**2 - 1
for root in [-1, 1]:
    derivative = S.Matrix([[0, 1], [S.diff(f, s).subs(s, root), tau]])
    assert derivative.det() != mu
assert S.rem(S.diff(f, s) + mu, f, s) != 0
print("PASS: nonlinear-potential negative control fails equilibrium spectrum")

# Mutation: constant Wronskian slope alone must not substitute for full J.
Qmut = Q + s**3
Umut, Vmut = wronskians(P, Qmut)
Jmut = jac(P, Qmut)
assert S.diff(Umut, t) == -2
assert Jmut == 1 - 3 * s**2
assert S.expand(S.diff(Umut, s) - S.diff(Vmut, t)) == tau * Jmut
assert S.expand(S.diff(Umut, s) - S.diff(Vmut, t)) != tau
print("PASS: nonconstant-J mutation breaks constant divergence")

# Reviewed hostile zero-J exact-power/membership family, h=2, m=1, d=2.
X = s**3 * t**2
P0 = X**2 + 1
Q0 = X**3 + S.Rational(3, 2) * X
W0 = S.expand(Q0**2 - P0**3)
assert W0 == -S.Rational(3, 4) * X**2 - 1
assert S.degree(W0, t) == 4
assert jac(P0, Q0) == 0
assert chart_polynomial(P0) and chart_polynomial(Q0)
U0, _ = wronskians(P0, Q0)
assert S.diff(U0, t) == 6 * s**3
print("PASS: exact zero-J hostile control fails both nonzero-J and unit-slope premises")

# Reviewed arbitrary-boundary-jet family: direct full determinant checks.
ell = 1 + s**2 * t
vv = ell**2 * (ell - 1)
aa = -S.Rational(4, 27)
for m in [1, 2]:
    Sm = (3 * ell + 1) / 4 * sum((vv / aa)**i for i in range(m))
    Pm = (s + s**3 * t) * (3 * ell - 2)
    Qm = t * Sm
    assert chart_polynomial(Pm) and chart_polynomial(Qm)
    Jm = jac(Pm, Qm)
    assert S.expand(Jm - (1 - (m + 1) * (vv / aa)**m)) == 0
    assert S.diff(Jm, t) != 0
print("PASS: arbitrary-jet hostile controls m=1,2 have nonconstant full Jacobian")
print("LIMIT: exact examples and finite eigenfunction checks; no finite test proves the theorem")
