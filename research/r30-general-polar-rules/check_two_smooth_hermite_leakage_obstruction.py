#!/usr/bin/env python3
"""Exact checker for the two-smooth-root Hermite obstruction in note 11."""
from __future__ import annotations

import sympy as sp


u, s, x = sp.symbols("u s x")
h, gamma, delta, lam = sp.symbols("h gamma delta lam", nonzero=True)
C0, C1, C2 = sp.symbols("C0 C1 C2")

A = sp.expand(u**2 * (u - h) ** 2)
B = sp.expand(u * (u - h) * (gamma * u + delta))
C = C0 + C1 * u + C2 * u**2
Psi = sp.expand(A + s * B + s**2 * C + s**3 * lam)
F = sp.diff(Psi, u)
G = sp.expand(4 * Psi - s * sp.diff(Psi, s))

assert sp.factor(sp.diff(A, u).subs(u, 0)) == 0
assert sp.factor(sp.diff(A, u).subs(u, h)) == 0
assert sp.factor(sp.diff(A, u, 2).subs(u, 0) - 2 * h**2) == 0
assert sp.factor(sp.diff(A, u, 2).subs(u, h) - 2 * h**2) == 0
assert sp.factor(B.subs(u, 0)) == 0
assert sp.factor(B.subs(u, h)) == 0


def local_contacts(root):
    local = sp.expand(Psi.subs(u, root + x))
    local_F = sp.diff(local, x)
    local_G = sp.expand(4 * local - s * sp.diff(local, s))
    A2 = sp.factor(sp.diff(local_F, x).subs({x: 0, s: 0}) / 2)
    # The first three Hensel coefficients suffice for g1,g2,g3.
    branch = [sp.Integer(0)]
    for n in range(1, 4):
        current = sum(branch[j] * s**j for j in range(len(branch)))
        residual = sp.expand(local_F.subs(x, current)).coeff(s, n)
        branch.append(sp.factor(-residual / (2 * A2)))
    values = {
        n: sp.factor(
            sp.expand(
                local_G.subs(x, sum(branch[j] * s**j for j in range(len(branch))))
            ).coeff(s, n)
        )
        for n in (1, 2, 3)
    }
    return values, local


g0, local0 = local_contacts(sp.Integer(0))
gh, localh = local_contacts(h)

# Directly verify the universal local formulas (2).
for values, local in ((g0, local0), (gh, localh)):
    A_band = sp.expand(local.subs(s, 0))
    A2 = sp.factor(sp.Poly(A_band, x).coeff_monomial(x**2))
    A3 = sp.factor(sp.Poly(A_band, x).coeff_monomial(x**3))
    # ``subs`` can leave products unexpanded even though ``Psi`` itself is
    # expanded; extract the native bands only after expanding once more.
    B_local = sp.Poly(sp.expand(local).coeff(s, 1), x)
    C_local = sp.Poly(sp.expand(local).coeff(s, 2), x)
    B0 = B_local.coeff_monomial(1)
    B1 = B_local.coeff_monomial(x)
    B2 = B_local.coeff_monomial(x**2)
    C0_local = C_local.coeff_monomial(1)
    C1_local = C_local.coeff_monomial(x)
    assert sp.factor(values[1] - 3 * B0) == 0
    assert sp.factor(values[2] - (2 * C0_local - B1**2 / (2 * A2))) == 0
    predicted_g3 = (
        lam
        - B1 * C1_local / (2 * A2)
        + B2 * B1**2 / (4 * A2**2)
        - A3 * B1**3 / (8 * A2**3)
    )
    assert sp.factor(values[3] - predicted_g3) == 0

# Lower contacts force the four C Hermite data in (3).
p = sp.factor(sp.diff(B, u).subs(u, 0))
q = sp.factor(sp.diff(B, u).subs(u, h))
B2_0 = sp.factor(sp.diff(B, u, 2).subs(u, 0) / 2)
B2_h = sp.factor(sp.diff(B, u, 2).subs(u, h) / 2)
C0_0 = sp.factor(p**2 / (4 * h**2))
C0_h = sp.factor(q**2 / (4 * h**2))
C1_0 = sp.factor(2 * h**2 * lam / p + B2_0 * p / (2 * h**2) + p**2 / (2 * h**3))
C1_h = sp.factor(2 * h**2 * lam / q + B2_h * q / (2 * h**2) - q**2 / (2 * h**3))

# The quadratic C left-nullspace functional is the first actual compatibility.
K = sp.factor(2 * (C0_0 - C0_h) + h * (C1_0 + C1_h))
expected = sp.factor(-2 * gamma * h**3 * lam / (delta * (delta + gamma * h)))
assert sp.factor(K - expected) == 0
assert sp.factor(p + delta * h) == 0
assert sp.factor(q - h * (delta + gamma * h)) == 0
assert sp.factor(B2_0 - (delta - gamma * h)) == 0
assert sp.factor(B2_h - (delta + 2 * gamma * h)) == 0

# The all-quadratic B specialization has gamma=0 and therefore no obstruction.
assert sp.factor(expected.subs(gamma, 0)) == 0
assert sp.factor(K.subs(gamma, 0)) == 0

# Concrete legal rational witness for nonvanishing.
assert expected.subs({h: 1, gamma: 1, delta: 1, lam: 1}) == -1

print("PASS R30 two-smooth-root Hermite leakage obstruction")
print("K_C", expected)
print("legal witness (h,gamma,delta,lambda)=(1,1,1,1): K_C=-1")
print("degree-2 B specialization gamma=0: K_C=0 identically")
print("scope: A=u^2(u-h)^2, cubic B, quadratic C, fixed s^3 lambda")
