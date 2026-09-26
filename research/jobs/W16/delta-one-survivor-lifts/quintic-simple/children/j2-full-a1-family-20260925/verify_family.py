#!/usr/bin/env python3
"""Exact corrected-J2 gate check for the full degree-34 A1 family slice."""

from hashlib import sha256
import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[6]
s, eta = sp.symbols("s eta")
x, y = s - 2, s - 5
rho = x**5 * y
p, q, w, h, k = 12, 8, 6, 3, 2
A0, B0, G0 = rho**6, rho**4, rho**3


def zero(expr):
    assert sp.cancel(expr) == 0


def generic_family_identities():
    """Check R2, J1, and the corrected-J2 normal form for arbitrary H,K."""
    H, K = sp.Function("H")(s), sp.Function("K")(s)
    A1 = 12 * rho**3 * H
    B1 = sp.Rational(2, 3) * rho**-2 * A1
    A2 = 24 * H**2 + rho**2 * K
    B2 = sp.Rational(2, 3) * K
    Z = eta * (2 * x + 3) / (27 * x**4)
    G1 = 6 * H + G0 * Z
    kappa = -2 * eta

    zero(B1 - sp.Rational(2, 3) * rho**-2 * A1)
    zero(3 * B0**2 * B2 + 3 * B0 * B1**2 - 2 * A0 * A2 - A1**2)
    E1 = (5 * sp.diff(A0, s) * G1 - 12 * A0 * sp.diff(G1, s)
          + 6 * sp.diff(A1, s) * G0 - 11 * A1 * sp.diff(G0, s))
    zero(E1 - 3 * kappa * B0**2)

    a1 = sp.cancel(A1 / A0)
    M = sp.cancel(6 * A2 / A0 - sp.Rational(3, 2) * a1**2 + 5 * a1 * Z)
    F2 = (5 * sp.diff(A1, s) * G1 - 11 * A1 * sp.diff(G1, s)
          + 6 * sp.diff(A2, s) * G0 - 10 * A2 * sp.diff(G0, s)
          - 6 * kappa * B0 * B1)
    zero(F2 - A0 * G0 * (sp.diff(M, s) + sp.diff(rho, s) / rho * M))
    J = H / rho
    zero(rho**4 * M - 6 * (K - 12 * J**2) - 5 * rho**4 * a1 * Z)


generic_family_identities()

# A monic full-family H fixes only these two top coefficients of K.
c = sp.symbols("c0:16")
Hgen = s**16 + sum(c[i] * s**i for i in range(16))
h15 = c[15]
d = sp.symbols("d0:19")
Kgen = (42 * s**20 + (84 * h15 + 1260) * s**19
        + sum(d[i] * s**i for i in range(19)))
A1gen = 12 * rho**3 * Hgen
A2gen = 24 * Hgen**2 + rho**2 * Kgen
V2gen = sp.Poly(sp.expand(s**4 * A2gen - 11 * s**2 * A1gen
                           + 66 * A0), s)
assert V2gen.nth(36) == 0 and V2gen.nth(35) == 0

# Concrete gate survivor, with the original roots and marked coordinate.
J = (s + 1) ** 10
H = sp.expand(rho * J)
L = 30 * s**14 + 1050 * s**13
K = sp.expand(12 * J**2 + rho * L)
kappa = -2 * eta
A1 = sp.expand(12 * rho**3 * H)
B1 = sp.cancel(sp.Rational(2, 3) * rho**-2 * A1)
Z = eta * (2 * x + 3) / (27 * x**4)
G1 = sp.cancel(6 * H + G0 * Z)
A2 = sp.expand(24 * H**2 + rho**2 * K)
B2 = sp.Rational(2, 3) * K

assert sp.degree(H, s) == 16 and sp.LC(sp.Poly(H, s)) == 1
assert sp.degree(A1, s) == 34 and sp.LC(sp.Poly(A1, s)) == 12
assert sp.degree(K, s) == 20 and sp.Poly(K, s).nth(20) == 42
assert sp.Poly(K, s).nth(19) == 84 * sp.Poly(H, s).nth(15) + 1260
assert sp.rem(sp.Poly(H, s), sp.Poly(rho, s)).is_zero
assert sp.rem(sp.Poly(K - 12 * J**2, s), sp.Poly(rho, s)).is_zero

R1 = B1 - sp.Rational(2, 3) * rho**-2 * A1
R2 = 3 * B0**2 * B2 + 3 * B0 * B1**2 - 2 * A0 * A2 - A1**2
zero(R1)
zero(R2)

UP = sp.expand(s**2 * A1 - p * A0)
VP = sp.expand(s**4 * A2 - (p - 1) * s**2 * A1
               + sp.binomial(p, 2) * A0)
UQ = sp.expand(s**2 * B1 - q * B0)
VQ = sp.expand(s**4 * B2 - (q - 1) * s**2 * B1
               + sp.binomial(q, 2) * B0)
assert sp.degree(UP, s) <= 3 * p - 1
assert sp.degree(VP, s) <= 3 * p - 2
assert sp.degree(UQ, s) <= 3 * q - 1
assert sp.degree(VQ, s) <= 3 * q - 2

E1 = (5 * sp.diff(A0, s) * G1 - 12 * A0 * sp.diff(G1, s)
      + 6 * sp.diff(A1, s) * G0 - 11 * A1 * sp.diff(G0, s))
zero(E1 - 3 * kappa * B0**2)
F2 = sp.expand(5 * sp.diff(A1, s) * G1 - 11 * A1 * sp.diff(G1, s)
               + 6 * sp.diff(A2, s) * G0 - 10 * A2 * sp.diff(G0, s)
               - 6 * kappa * B0 * B1)
quotient = sp.cancel(F2 / (x**29 * y**5))
assert sp.denom(quotient) == 1
assert quotient.subs(s, 2) == 1636761600
assert quotient.subs(s, 5) == -52734375000000

a1 = sp.cancel(A1 / A0)
M = sp.cancel(6 * A2 / A0 - sp.Rational(3, 2) * a1**2 + 5 * a1 * Z)
G2 = sp.cancel(G0 * M / p)
assert sp.denom(G2) == 1
assert sp.degree(G2, s) == 14 and sp.LC(sp.Poly(G2, s)) == 15
J2 = (4 * sp.diff(A0, s) * G2 - 12 * A0 * sp.diff(G2, s)
      + 5 * sp.diff(A1, s) * G1 - 11 * A1 * sp.diff(G1, s)
      + 6 * sp.diff(A2, s) * G0 - 10 * A2 * sp.diff(G0, s)
      - 6 * kappa * B0 * B1)
zero(J2)
UG = sp.expand(s**2 * G1 - w * G0)
VG = sp.expand(s**4 * G2 - (w - 1) * s**2 * G1
               + sp.binomial(w, 2) * G0)
assert sp.degree(UG, s) <= 3 * w - 1
assert sp.degree(VG, s) <= 3 * w - 2

# Mutate only K's constant term: R2 and the top caps persist, but J2's gate fails.
Kmut = sp.expand(K + 1)
A2mut = sp.expand(24 * H**2 + rho**2 * Kmut)
B2mut = sp.Rational(2, 3) * Kmut
R2mut = (3 * B0**2 * B2mut + 3 * B0 * B1**2
         - 2 * A0 * A2mut - A1**2)
zero(R2mut)
VPmut = sp.expand(s**4 * A2mut - 11 * s**2 * A1 + 66 * A0)
VQmut = sp.expand(s**4 * B2mut - 7 * s**2 * B1 + 28 * B0)
assert sp.degree(VPmut, s) <= 3 * p - 2
assert sp.degree(VQmut, s) <= 3 * q - 2
Fmut = sp.expand(5 * sp.diff(A1, s) * G1 - 11 * A1 * sp.diff(G1, s)
                 + 6 * sp.diff(A2mut, s) * G0 - 10 * A2mut * sp.diff(G0, s)
                 - 6 * kappa * B0 * B1)
for root, bound, mutated_order in ((2, 29, 24), (5, 5, 4)):
    # Re-expand in a local indeterminate to read the exact valuation.
    t = sp.symbols("t")
    local = sp.Poly(sp.expand(Fmut.subs({s: root + t, eta: 1})), t)
    order = min(i[0] for i, coeff in local.terms() if coeff != 0)
    assert order == mutated_order < bound

freeze = json.loads((HERE / "freeze.json").read_text())
for rel, expected in freeze["inputs_sha256"].items():
    assert sha256((ROOT / rel).read_bytes()).hexdigest() == expected, rel
for rel, expected in freeze["artifacts"].items():
    assert sha256((ROOT / rel).read_bytes()).hexdigest() == expected, rel
assert sha256((HERE / "candidate.patch").read_bytes()).hexdigest() == (
    freeze["worktree_patch_digest_sha256"]
)

print("generic full-family R2/J1/corrected-J2 identities pass")
print("exact top-cap formula and the H=rho*(s+1)^10 survivor pass")
print("corrected F2 orders are exactly (29,5); polynomial G2 satisfies J2 and its G cap")
print("constant-K mutation fails the corrected gate at both roots")
