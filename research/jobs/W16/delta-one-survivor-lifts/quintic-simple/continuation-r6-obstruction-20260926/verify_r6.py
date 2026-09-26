#!/usr/bin/env python3
"""Exact R6 recurrence and same-array obstruction checks."""

from hashlib import sha256
import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
s, z = sp.symbols("s z")
x, y = s - 2, s - 5
rho = x**5 * y


def check_formal_row():
    r, S, L, b4, b5, b6, a6 = sp.symbols("r S L b4 b5 b6 a6")
    b0, b1 = r**4, 8 * r**5 * S
    b2 = 8 * r**2 * S**2 + sp.Rational(2, 3) * r * L
    b3 = -sp.Rational(4, 3) * S * (12 * r * S**2 - L)
    a0, a1 = r**6, 12 * r**5 * S
    a2 = 36 * r**4 * S**2 + r**3 * L
    a3 = sp.Rational(3, 2) * r**2 * b3 + 16 * r**3 * S**3 + 4 * r**2 * S * L
    a4 = (sp.Rational(3, 2) * r**2 * b4 + 6 * r * S * b3
          + 4 * S**2 * (6 * r**2 * S**2 - r * L) + L**2 / 6)
    a5 = sp.Rational(3, 2) * r**2 * b5 + 6 * r * S * b4
    row = (3 * b0**2 * b6 + 6 * b0 * b1 * b5 + 6 * b0 * b2 * b4
           + 3 * b0 * b3**2 + 3 * b1**2 * b4 + 6 * b1 * b2 * b3 + b2**3
           - 2 * a0 * a6 - 2 * a1 * a5 - 2 * a2 * a4 - a3**2)
    solved = sp.cancel(sp.solve(sp.together(row), a6)[0])
    formula = (-L**3 / (54 * r**3) + sp.Rational(64, 3) * L**2 * S**2
               - 20 * L**2 * S**2 / r**2 - 24 * L * S**4 / r
               - 3072 * r**2 * S**6 + 3200 * S**6
               + b4 * (L / (2 * r) - 102 * S**2 + 96 * r**4 * S**2)
               + b5 * (24 * r**3 * S - 18 * r * S)
               + sp.Rational(3, 2) * r**2 * b6)
    assert sp.cancel(solved - formula) == 0
    assert sp.expand((54 * r**3 * formula).subs(r, 0) + L**3) == 0

    T, C = sp.symbols("T C")
    W = sp.Rational(8, 3) * S * (T**2 - 144 * S**4) + 3 * r * C
    grouped = (-T**3 / 54 - 20 * T**2 * S**2 - 24 * T * S**4
               + 3200 * S**6 + b4 * (T / 2 - 102 * S**2)
               - 18 * r * S * b5 + sp.Rational(3, 2) * r**2 * b6
               + 8 * r**2 * S * W)
    assert sp.cancel(formula.subs(L, r * T)
                     - grouped.subs(C, b5 + 4 * r * S * b4)) == 0


def coeff(poly, n):
    return sp.Poly(sp.expand(poly), s).nth(n)


def order_at(poly, alpha):
    shifted = sp.Poly(sp.expand(poly.subs(s, s + alpha)), s)
    for i in range(shifted.degree() + 1):
        if shifted.nth(i) != 0:
            return i
    return float("inf")


def check_degree_bounded_positive_row():
    S = s**4 + 1
    T = 30 * s**8 + 1
    L = sp.expand(rho * T)
    H = sp.expand(rho**2 * S)
    assert coeff(L, 14) == 30
    assert coeff(L, 13) == 60 * coeff(H, 15) + 1350
    P = sp.expand(S * (T**2 - 144 * S**4))
    Q = sp.div(sp.Poly(P, s), sp.Poly(rho, s))[0].as_expr()
    B4, B5, B6 = sp.Integer(0), sp.expand(-sp.Rational(8, 9) * Q), sp.Integer(0)
    b0, b1 = rho**4, 8 * rho**5 * S
    b2 = 8 * rho**2 * S**2 + sp.Rational(2, 3) * rho * L
    b3 = -sp.Rational(4, 3) * S * (12 * rho * S**2 - L)
    a0, a1 = rho**6, 12 * rho**5 * S
    a2 = 36 * rho**4 * S**2 + rho**3 * L
    a3 = sp.Rational(3, 2) * rho**2 * b3 + 16 * rho**3 * S**3 + 4 * rho**2 * S * L
    a4 = (6 * rho * S * b3 + 4 * S**2 * (6 * rho**2 * S**2 - rho * L)
          + L**2 / 6)
    a5 = sp.Rational(3, 2) * rho**2 * B5
    b2n = sp.expand(b2)
    row_without_a6 = (3 * b0**2 * B6 + 6 * b0 * b1 * B5
                      + 6 * b0 * b2n * B4 + 3 * b0 * b3**2
                      + 3 * b1**2 * B4 + 6 * b1 * b2n * b3 + b2n**3
                      - 2 * a1 * a5 - 2 * a2 * a4 - a3**2)
    A6 = sp.cancel(row_without_a6 / (2 * a0))
    assert sp.denom(A6) == 1
    assert sp.Poly(A6, s).degree() <= 24


def check_survivor_obstruction():
    S = s**4 + 1
    J = sp.expand(rho * S)
    H = sp.expand(rho * J)
    H15 = coeff(H, 15)
    L = 30 * s**14 + (60 * H15 + 1350) * s**13 + 1
    eta, gamma, kappa = sp.Integer(1), sp.Integer(0), sp.Integer(-2)
    Z = eta * (2 * x + 3) / (27 * x**4)
    A0, B0, G0 = rho**6, rho**4, rho**3
    A1, B1 = 12 * rho**4 * J, 8 * rho**2 * J
    A2 = 36 * rho**2 * J**2 + rho**3 * L
    B2 = 8 * J**2 + sp.Rational(2, 3) * rho * L
    G1 = sp.cancel(6 * rho * J + rho**3 * Z)
    G2 = sp.expand(L / 2 + sp.Rational(5, 27) * x * y * (2 * x + 3) * J)
    B3 = sp.expand(-sp.Rational(4, 3) * S * (12 * rho * S**2 - L))
    A3 = sp.expand(sp.Rational(3, 2) * rho**2 * B3 + 16 * J**3 + 4 * rho * J * L)
    A4 = sp.cancel(6 * J * B3 + 4 * J**2 * (6 * J**2 - rho * L) / rho**2 + L**2 / 6)
    A5 = sp.Integer(0)
    B4 = B5 = B6 = B7 = sp.Integer(0)
    B8 = sp.Integer(1)
    A6 = sp.expand((3 * B2 - G0) / 2)
    A7 = sp.expand((3 * B3 - G1) / 2)
    A8 = sp.expand(-G2 / 2)
    A9 = A10 = A11 = sp.Integer(0)
    A12 = sp.Integer(1)
    Avec = [A0,A1,A2,A3,A4,A5,A6,A7,A8,A9,A10,A11,A12]
    Bvec = [B0,B1,B2,B3,B4,B5,B6,B7,B8]
    Ap = sum(c * z**i for i,c in enumerate(Avec))
    Bp = sum(c * z**i for i,c in enumerate(Bvec))
    R = sp.Poly(sp.expand(Bp**3 - Ap**2), z)
    assert all(sp.cancel(R.nth(i)) == 0 for i in range(6))
    assert sp.cancel(R.nth(18) - G0) == 0
    assert sp.cancel(R.nth(19) - G1) == 0
    assert sp.cancel(R.nth(20) - G2) == 0
    assert sp.cancel(R.nth(6)) != 0

    J2 = (4 * sp.diff(A0,s) * G2 - 12 * A0 * sp.diff(G2,s)
          + 5 * sp.diff(A1,s) * G1 - 11 * A1 * sp.diff(G1,s)
          + 6 * sp.diff(A2,s) * G0 - 10 * A2 * sp.diff(G0,s)
          - 6 * kappa * B0 * B1)
    assert sp.cancel(J2) == 0
    assert -6 * eta * rho**8 == 3 * kappa * B0**2
    assert coeff(L,14) == 30 and coeff(L,13) == 60 * H15 + 1350
    assert L.subs(s,2) == -3194879

    # The numerator has nonzero value -L(2)^3 for every polynomial B4,B5,B6.
    general_num_at_x = (-L**3 + 27 * B4 * L * rho**2
                        + 5184 * B4 * S**2 * rho**7
                        - 5508 * B4 * S**2 * rho**3
                        + 1296 * B5 * S * rho**6 - 972 * B5 * S * rho**4
                        + 81 * B6 * rho**5 + 1152 * L**2 * S**2 * rho**3
                        - 1080 * L**2 * S**2 * rho - 1296 * L * S**4 * rho**2
                        - 165888 * S**6 * rho**5 + 172800 * S**6 * rho**3)
    assert sp.expand(general_num_at_x.subs(s,2) + L.subs(s,2)**3) == 0
    assert order_at(rho,2) == 5


check_formal_row()
check_degree_bounded_positive_row()
check_survivor_obstruction()

freeze = json.loads((HERE / "freeze.json").read_text())
for rel, expected in freeze["inputs_sha256"].items():
    assert sha256((ROOT / rel).read_bytes()).hexdigest() == expected, rel
for rel, expected in freeze["artifacts"].items():
    assert sha256((ROOT / rel).read_bytes()).hexdigest() == expected, rel

print("PASS: direct same-array R6 convolution gives the exact forced A6")
print("PASS: R6 polynomiality iff rho divides L; degree-capped choices exist there")
print("PASS: a top-cap R0-R5/R18-R20 survivor has an unavoidable R6 pole")
print("LIMIT: positive-branch R18 compatibility and R7 onward remain unresolved")
