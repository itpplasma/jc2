#!/usr/bin/env python3
"""Exact checks for the square-resonance first-layer handoff.

This verifies displayed ODE and row algebra at the minimal retained sample
(d,h,k)=(3,2,3). It does not solve or search the full coefficient system.
"""

from math import gcd

import sympy as sp


s, t, z = sp.symbols("s t z")
nu, C, c0, alpha, beta, gamma, kappa = sp.symbols(
    "nu C c0 alpha beta gamma kappa", nonzero=True
)

# The three rational ODE solutions, with the homogeneous constant retained.
ode_cases = [
    (0, c0, nu * s / (2 * c0) + C),
    (2, c0 * s**4, -nu / (2 * c0 * s**3) + C / s**2),
    (3, c0 * s**6, -nu / (4 * c0 * s**5) + C / s**3),
]
for _e, S, Z in ode_cases:
    assert sp.cancel(2 * S * sp.diff(Z, s) + sp.diff(S, s) * Z - nu) == 0

# The minimal coprime key-form degrees left by the source filter.
d, h, k = 3, 2, 3
p, q = d * h, d * k
L = h * k - h - k
w, D = d * L + 2, d * (h + k) - 2
assert (p, q, w, D) == (6, 9, 5, 13)
assert D >= 10 and w >= 5
lam = beta**h / alpha**k
nu_for_kappa = -2 * c0 * kappa * beta ** (h - 1) / (d * alpha * gamma)

for e in (0, 2, 3):
    if e == 0:
        A0, B0, G0 = alpha, beta, gamma
        Z = nu * s / (2 * c0) + C
        H = 0
    elif e == 2:
        A0, B0, G0 = alpha * s ** (2 * p), beta * s ** (2 * q), gamma * s ** (2 * w)
        Z = -nu / (2 * c0 * s**3) + C / s**2
        H = p / s**2
    else:
        A0, B0, G0 = alpha * s ** (3 * p), beta * s **(3 * q), gamma * s ** (3 * w)
        Z = -nu / (4 * c0 * s**5) + C / s**3
        H = p / s**2

    A1 = sp.cancel(A0 * H)
    B1 = sp.cancel(sp.Rational(k, h) * B0 * H)
    G1 = sp.cancel(G0 * (Z + sp.Rational(w, p) * H))
    UP = sp.expand(s**2 * A1 - p * A0)
    UQ = sp.expand(s**2 * B1 - q * B0)
    UW = sp.cancel(s**2 * G1 - w * G0)

    # Exact z^1 coefficient of R.
    R1 = h * B0 ** (h - 1) * B1 - lam * k * A0 ** (k - 1) * A1
    assert sp.cancel(R1) == 0

    # Exact z^1 coefficient of J, after the forced nonzero nu/kappa relation.
    E1 = (
        (w - 1) * sp.diff(A0, s) * G1
        - p * A0 * sp.diff(G1, s)
        + w * sp.diff(A1, s) * G0
        - (p - 1) * A1 * sp.diff(G0, s)
    )
    assert sp.cancel(E1.subs(nu, nu_for_kappa) - h * kappa * B0 ** (h - 1)) == 0

    # First membership compatibility and the three degree bounds.
    M1 = A0 * UW - sp.Rational(w, p) * G0 * UP - s**2 * A0 * G0 * Z
    assert sp.cancel(M1) == 0
    for f in (A1, B1, G1, UW):
        assert sp.Poly(sp.cancel(f), s, domain="EX") is not None
    deg_up = sp.Poly(UP, s, domain="EX").degree()
    deg_uq = sp.Poly(UQ, s, domain="EX").degree()
    deg_uw = sp.Poly(UW, s, domain="EX").degree()
    assert deg_up <= 3 * p - 1
    assert deg_uq <= 3 * q - 1
    assert deg_uw <= 3 * w - 1

# The actual high endpoint indices and the support of E_N.
N = p + w - 1
assert N == q * (h - 1) + 1
assert N - 1 == q * (h - 1)
active = [(i, j) for i in range(p + 1) for j in range(w + 1) if i + j == N]
assert active == [(p - 1, w), (p, w - 1)]
assert D + w == d * h * k

Acoef = [sp.Function(f"A{i}")(s) for i in range(p + 1)]
Bcoef = [sp.Function(f"B{i}")(s) for i in range(q + 1)]
Gcoef = [sp.Function(f"G{i}")(s) for i in range(w + 1)]
E_top = sum(
    (w - j) * sp.diff(Acoef[i], s) * Gcoef[j]
    - (p - i) * Acoef[i] * sp.diff(Gcoef[j], s)
    for i, j in active
)
assert sp.simplify(
    E_top
    - (sp.diff(Acoef[p], s) * Gcoef[w - 1] - Acoef[p - 1] * sp.diff(Gcoef[w], s))
) == 0
assert sp.simplify(
    h * kappa * Bcoef[q] ** (h - 1)
    - h * kappa * sp.expand(sum(Bcoef[i] * z**i for i in range(q + 1)) ** (h - 1)).coeff(z, N - 1)
) == 0

Apoly = sum(Acoef[i] * z**i for i in range(p + 1))
Bpoly = sum(Bcoef[i] * z**i for i in range(q + 1))
R_top = sp.expand(Bpoly**h - lam * Apoly**k).coeff(z, d * h * k)
assert sp.simplify(R_top - (Bcoef[q] ** h - lam * Acoef[p] ** k)) == 0

# The low ordinary-t Jacobian endpoint is exact evaluation at t=0.
a0, a1, a2, b0, b1, b2 = (sp.Function(name)(s) for name in ("a0", "a1", "a2", "b0", "b1", "b2"))
P = a0 + a1 * t + a2 * t**2
Q = b0 + b1 * t + b2 * t**2
J = sp.diff(P, s) * sp.diff(Q, t) - sp.diff(P, t) * sp.diff(Q, s)
assert sp.simplify(J.subs(t, 0) - (sp.diff(a0, s) * b1 - a1 * sp.diff(b0, s))) == 0
assert sp.expand((Q**h - lam * P**k).subs(t, 0) - (b0**h - lam * a0**k)) == 0

# The reviewed source filter leaves g=d for e=0,2,3.
for d0 in range(3, 8):
    for e0 in (0, 2, 3):
        assert gcd(d0, e0 * d0) == d0

print("PASS: exact ODE, R1/J1/M1, first membership bounds, endpoint indices, and source cutoff sample")
print("LIMIT: no R2/J2, later H rows, full endpoint solving, or full-array verdict is encoded")
