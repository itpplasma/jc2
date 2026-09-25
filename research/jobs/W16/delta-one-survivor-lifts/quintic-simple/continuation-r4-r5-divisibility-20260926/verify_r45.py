#!/usr/bin/env python3
"""Exact behavioral checks for the same-array R4/R5 narrowing."""

from hashlib import sha256
import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
s, z = sp.symbols("s z")
x, y = s - 2, s - 5
rho = x**5 * y


def check_formal_recurrences():
    r, J, L, B3, B4, B5, A4, A5 = sp.symbols(
        "r J L B3 B4 B5 A4 A5"
    )
    A0, B0 = r**6, r**4
    A1, B1 = 12 * r**4 * J, 8 * r**2 * J
    A2 = 36 * r**2 * J**2 + r**3 * L
    B2 = 8 * J**2 + sp.Rational(2, 3) * r * L
    A3 = sp.Rational(3, 2) * r**2 * B3 + 16 * J**3 + 4 * r * J * L
    R3 = 3 * B0**2 * B3 + 6 * B0 * B1 * B2 + B1**3 - 2 * A0 * A3 - 2 * A1 * A2
    assert sp.expand(R3) == 0

    R4 = (3 * B0**2 * B4 + 6 * B0 * B1 * B3 + 3 * B0 * B2**2
          + 3 * B1**2 * B2 - 2 * A0 * A4 - 2 * A1 * A3 - A2**2)
    A4_formula = (sp.Rational(3, 2) * r**2 * B4 + 6 * J * B3
                  + 4 * J**2 * (6 * J**2 - r * L) / r**2 + L**2 / 6)
    solved4 = sp.solve(sp.expand(R4), A4)[0]
    assert sp.cancel(solved4 - A4_formula) == 0
    assert sp.cancel(R4.subs(A4, A4_formula)) == 0

    M = 12 * J**2 - r * L
    A5_formula = (sp.Rational(3, 2) * r**2 * B5 + 6 * J * B4
                  - M * (4 * J * M + 3 * r**2 * B3) / (6 * r**4))
    R5 = (3 * B0**2 * B5 + 6 * B0 * B1 * B4 + 6 * B0 * B2 * B3
          + 3 * B1**2 * B3 + 3 * B1 * B2**2
          - 2 * A0 * A5 - 2 * A1 * A4 - 2 * A2 * A3)
    solved5 = sp.cancel(sp.solve(sp.together(R5.subs(A4, A4_formula)), A5)[0])
    assert sp.cancel(solved5 - A5_formula) == 0
    assert sp.cancel(R5.subs(A4, A4_formula).subs(A5, A5_formula)) == 0


def coefficient(poly, n):
    return sp.Poly(sp.expand(poly), s).nth(n)


def degree(poly):
    return sp.Poly(sp.expand(poly), s).degree()


def order_at(poly, alpha):
    shifted = sp.Poly(sp.expand(poly.subs(s, s + alpha)), s)
    for n in range(shifted.degree() + 1):
        if shifted.nth(n) != 0:
            return n
    return float("inf")


def gate_L(J, lower=1):
    H = sp.expand(rho * J)
    L13 = 60 * coefficient(H, 15) + 1350
    return sp.expand(30 * s**14 + L13 * s**13 + lower)


def r4_solution(J, L, B3=0, B4=0):
    return sp.cancel(
        sp.Rational(3, 2) * rho**2 * B4 + 6 * J * B3
        + 4 * J**2 * (6 * J**2 - rho * L) / rho**2 + L**2 / 6
    )


def check_r4_divisibility_examples():
    Jgood = sp.expand(rho * (s**4 + 1))
    Lgood = gate_L(Jgood)
    assert sp.denom(r4_solution(Jgood, Lgood)) == 1
    assert sp.rem(sp.Poly(Jgood, s), sp.Poly(x**3 * y, s)).is_zero

    Jbad_x = x**2 * s**8
    A4bad_x = r4_solution(Jbad_x, gate_L(Jbad_x))
    assert sp.rem(sp.Poly(sp.denom(A4bad_x), s), sp.Poly(x, s)).is_zero

    Jbad_y = s**10
    A4bad_y = r4_solution(Jbad_y, gate_L(Jbad_y))
    assert sp.rem(sp.Poly(sp.denom(A4bad_y), s), sp.Poly(y, s)).is_zero


def check_r5_local_obstruction():
    J = sp.expand(x**3 * y * s**6)
    L = gate_L(J)
    M = sp.expand(12 * J**2 - rho * L)
    assert order_at(J, 2) == 3 and order_at(M, 2) == 5
    assert order_at(J * M, 2) == 8
    assert order_at(rho**2, 2) == 10
    assert order_at(M * J * M, 2) == 13
    assert order_at(rho**4, 2) == 20


def check_same_array_survivor():
    S = s**4 + 1
    J = sp.expand(rho * S)
    H = sp.expand(rho * J)
    L = gate_L(J, lower=7 * s**2 + 3)
    eta, gamma = sp.Integer(2), sp.Integer(3)
    kappa = -2 * eta
    Z = eta * (2 * x + 3) / (27 * x**4)
    A0, B0, G0 = rho**6, rho**4, rho**3
    A1, B1 = 12 * rho**4 * J, 8 * rho**2 * J
    A2 = 36 * rho**2 * J**2 + rho**3 * L
    B2 = 8 * J**2 + sp.Rational(2, 3) * rho * L
    G1 = sp.cancel(6 * rho * J + rho**3 * Z)
    G2 = sp.expand(
        L / 2 + sp.Rational(5, 27) * eta * x * y * (2 * x + 3) * J
        + gamma * rho**2
    )

    assert sp.expand(-6 * eta * rho**8 - 3 * kappa * B0**2) == 0
    J2 = (4 * sp.diff(A0, s) * G2 - 12 * A0 * sp.diff(G2, s)
          + 5 * sp.diff(A1, s) * G1 - 11 * A1 * sp.diff(G1, s)
          + 6 * sp.diff(A2, s) * G0 - 10 * A2 * sp.diff(G0, s)
          - 6 * kappa * B0 * B1)
    assert sp.cancel(J2) == 0

    assert coefficient(L, 14) == 30
    assert coefficient(L, 13) == 60 * coefficient(H, 15) + 1350
    K = sp.expand(12 * J**2 + rho * L)
    assert coefficient(K, 20) == 42
    assert coefficient(K, 19) == 84 * coefficient(H, 15) + 1260

    B3 = sp.expand(-sp.Rational(4, 3) * S * (12 * rho * S**2 - L))
    M = sp.expand(12 * J**2 - rho * L)
    assert sp.expand(4 * J * M + 3 * rho**2 * B3) == 0
    B4 = 2 * s**16 + s + 1
    B5 = 3 * s**14 - 2 * s**3 + 1
    B6 = B7 = sp.Integer(0)
    B8 = sp.Integer(1)
    A3 = sp.expand(sp.Rational(3, 2) * rho**2 * B3
                   + 16 * J**3 + 4 * rho * J * L)
    A4 = r4_solution(J, L, B3, B4)
    A5 = sp.expand(sp.Rational(3, 2) * rho**2 * B5 + 6 * J * B4)
    A6 = sp.expand((3 * B2 - G0) / 2)
    A7 = sp.expand((3 * B3 - G1) / 2)
    A8 = sp.expand((3 * B4 - G2) / 2)
    A9 = sp.sqrt(3) * B5
    A10 = A11 = sp.Integer(0)
    A12 = sp.Integer(1)
    Avec = [A0, A1, A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12]
    Bvec = [B0, B1, B2, B3, B4, B5, B6, B7, B8]
    Ap = sum(c * z**i for i, c in enumerate(Avec))
    Bp = sum(c * z**i for i, c in enumerate(Bvec))
    R = sp.Poly(sp.expand(Bp**3 - Ap**2), z)
    assert all(sp.cancel(R.nth(i)) == 0 for i in range(6))
    assert sp.cancel(R.nth(18) - G0) == 0
    assert sp.cancel(R.nth(19) - G1) == 0
    assert sp.cancel(R.nth(20) - G2) == 0

    assert all(degree(c) <= 36 - 2 * i for i, c in enumerate(Avec))
    assert all(degree(c) <= 24 - 2 * j for j, c in enumerate(Bvec))


check_formal_recurrences()
check_r4_divisibility_examples()
check_r5_local_obstruction()
check_same_array_survivor()

freeze = json.loads((HERE / "freeze.json").read_text())
for rel, expected in freeze["inputs_sha256"].items():
    assert sha256((ROOT / rel).read_bytes()).hexdigest() == expected, rel
for rel, expected in freeze["artifacts"].items():
    assert sha256((ROOT / rel).read_bytes()).hexdigest() == expected, rel

print("PASS: direct R3/R4/R5 coefficient recurrences match the solved formulas")
print("PASS: R4 polynomiality is witnessed and the two missing-root controls have poles")
print("PASS: an R4 survivor fails every R5 choice by the exact x-root order test")
print("PASS: one same array preserves J1/J2, top caps, R0-R5, and R18-R20")
print("LIMIT: R6-R17, lower membership rows, and ordinary-t endpoints are unresolved")
