#!/usr/bin/env python3
"""Exact row-level checks for the quintic-simple R3/R20 narrowing."""

from hashlib import sha256
import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[6]
s, z, t = sp.symbols("s z t")
x, y = s - 2, s - 5
rho = x**5 * y


def check_r3_identity():
    J = sp.Function("J")(s)
    L = sp.Function("L")(s)
    B3 = sp.Function("B3")(s)
    A0, B0 = rho**6, rho**4
    A1, B1 = 12 * rho**4 * J, 8 * rho**2 * J
    A2 = 36 * rho**2 * J**2 + rho**3 * L
    B2 = 8 * J**2 + sp.Rational(2, 3) * rho * L
    A3 = sp.Rational(3, 2) * rho**2 * B3 + 16 * J**3 + 4 * rho * J * L
    R3 = (3 * B0**2 * B3 + 6 * B0 * B1 * B2 + B1**3
          - 2 * A0 * A3 - 2 * A1 * A2)
    assert sp.expand(R3) == 0
    # Independent mutation: a unit change in A3 changes R3 by -2*A0.
    R3_mut = (3 * B0**2 * B3 + 6 * B0 * B1 * B2 + B1**3
              - 2 * A0 * (A3 + 1) - 2 * A1 * A2)
    assert sp.expand(R3_mut - R3 + 2 * rho**6) == 0


def check_r20_reverse_map():
    # Exact integer fixtures with nonzero values at both low endpoints.
    aa = [sp.Integer(i * i - 3 * i + 2) for i in range(13)]
    bb = [sp.Integer(i**3 - 2 * i + 1) for i in range(9)]
    P = sum(aa[i] * t**i for i in range(13))
    Q = sum(bb[i] * t**i for i in range(9))
    direct = sp.Poly(sp.expand(Q**3 - P**2), t).nth(4)
    Az = sum(aa[12 - i] * z**i for i in range(13))
    Bz = sum(bb[8 - j] * z**j for j in range(9))
    reverse = sp.Poly(sp.expand(Bz**3 - Az**2), z).nth(20)
    formula = (3 * bb[0]**2 * bb[4] + 6 * bb[0] * bb[1] * bb[3]
               + 3 * bb[0] * bb[2]**2 + 3 * bb[1]**2 * bb[2]
               - 2 * aa[0] * aa[4] - 2 * aa[1] * aa[3] - aa[2]**2)
    assert direct == reverse == formula
    # Mutating the bottom P endpoint a0 by one changes this row by -2*a4.
    aa_mut = aa.copy()
    aa_mut[0] += 1
    P_mut = sum(aa_mut[i] * t**i for i in range(13))
    direct_mut = sp.Poly(sp.expand(Q**3 - P_mut**2), t).nth(4)
    assert direct_mut - direct == -2 * aa[4]


def check_full_gate_top_cap():
    j = sp.symbols("j0:10")
    ell = sp.symbols("ell0:13")
    eta, C = sp.symbols("eta C")
    J = s**10 + sum(j[i] * s**i for i in range(10))
    H = sp.expand(rho * J)
    H15 = sp.Poly(H, s).nth(15)
    L13 = 60 * H15 + 1350
    L = 30 * s**14 + L13 * s**13 + sum(ell[i] * s**i for i in range(13))
    Z = eta * (2 * x + 3) / (27 * x**4)
    G0 = rho**3
    G1 = sp.cancel(6 * H + G0 * Z)
    G2 = sp.cancel(L / 2 + 5 * rho * J * Z + C * rho**2)
    assert sp.denom(G1) == 1 and sp.denom(G2) == 1
    pG1, pG2, pG0 = sp.Poly(G1, s), sp.Poly(G2, s), sp.Poly(G0, s)
    j9 = sp.Poly(J, s).nth(9)
    assert pG2.nth(14) == 15
    assert pG2.nth(13) == 30 * j9 + 225 + sp.Rational(10, 27) * eta
    assert pG1.nth(16) == 6
    assert pG1.nth(15) == 6 * j9 - 90 + sp.Rational(2, 27) * eta
    assert pG0.nth(18) == 1 and pG0.nth(17) == -45
    cap = sp.Poly(sp.expand(s**4 * G2 - 5 * s**2 * G1 + 15 * G0), s)
    assert cap.nth(18) == 0 and cap.nth(17) == 0
    assert cap.degree() <= 16
    # Mutating the fixed L_13 cap by one breaks the s^17 cancellation by 1/2.
    Lmut = L + s**13
    G2mut = sp.cancel(Lmut / 2 + 5 * rho * J * Z + C * rho**2)
    capmut = sp.Poly(sp.expand(s**4 * G2mut - 5 * s**2 * G1 + 15 * G0), s)
    assert capmut.nth(17) == sp.Rational(1, 2)


check_r3_identity()
check_r20_reverse_map()
check_full_gate_top_cap()

freeze = json.loads((HERE / "freeze.json").read_text())
for rel, expected in freeze["inputs_sha256"].items():
    assert sha256((ROOT / rel).read_bytes()).hexdigest() == expected, rel
for rel, expected in freeze["artifacts"].items():
    assert sha256((ROOT / rel).read_bytes()).hexdigest() == expected, rel
assert sha256((HERE / "candidate.patch").read_bytes()).hexdigest() == (
    freeze["worktree_patch_digest_sha256"]
)

print("PASS: the exact R3 same-array recurrence is polynomial for arbitrary B3")
print("PASS: direct t^4 extraction agrees with reversed-array R20, including endpoints")
print("PASS: corrected-J2 G2 meets the top two H^W_4 coefficient conditions")
print("LIMIT: R4-R19, lower H rows, and the remaining R20 equation are unresolved")
