#!/usr/bin/env python3
"""Exact controls for 10-complete-smooth-family-cokernel.md.

The all-s proof is in the note. This script checks independent coefficient
formulas for s=1,...,6 and i,j=0,...,8. No network or repository-wide gate.
"""
from __future__ import annotations

import sympy as sp

x, y, p = sp.symbols("x y p")
checks = 0


def check(cond: bool, msg: str) -> None:
    global checks
    if not bool(cond):
        raise AssertionError(msg)
    checks += 1


def phi_coords(s: int, i: int, j: int):
    d = s * (j + 1) - i
    if d > 0:
        return (
            sp.Integer(0),
            sp.simplify(
                (-1) ** j
                * sp.factorial(j)
                * sp.factorial(d - 1)
                / sp.factorial(d + j)
                * p ** (-d)
            ),
        )
    if 0 <= j + d <= j:
        return (
            sp.simplify((-1) ** (j + d) * sp.binomial(j, j + d) * p ** (-d)),
            sp.Integer(0),
        )
    return sp.Integer(0), sp.Integer(0)


def free_oracle(s: int, i: int, j: int):
    expr = sp.expand(x**i * ((p - x) / x ** (s + 1)) ** j)
    return sp.expand(expr).coeff(x, s)


def image_poly(s: int, expr):
    poly = sp.Poly(sp.expand(expr), x, y)
    free = sp.Integer(0)
    torsion = sp.Integer(0)
    for (i, j), coeff in poly.terms():
        a, b = phi_coords(s, i, j)
        free += coeff * a
        torsion += coeff * b
    return sp.simplify(free), sp.simplify(torsion)


for s in range(1, 7):
    P = x + x ** (s + 1) * y
    c = s + 1

    def delta(f):
        return sp.expand(sp.diff(P, x) * sp.diff(f, y) - sp.diff(P, y) * sp.diff(f, x))

    bezout = sp.expand(
        (1 - c * x**s * y) * sp.diff(P, x)
        + c**2 * x ** (s - 1) * y**2 * sp.diff(P, y)
    )
    check(sp.expand(bezout - 1) == 0, f"smooth Bezout s={s}")

    for i in range(9):
        for j in range(9):
            F, T = phi_coords(s, i, j)
            check(sp.simplify(F - free_oracle(s, i, j)) == 0,
                  f"free Laurent oracle s={s} i={i} j={j}")

            f = x**i * y**j
            predicted = (
                (j * x**i * y ** (j - 1) if j else 0)
                + ((s + 1) * j - i) * x ** (i + s) * y**j
            )
            check(sp.expand(delta(f) - predicted) == 0,
                  f"derivative formula s={s} i={i} j={j}")

            dF, dT = image_poly(s, delta(f))
            check(sp.simplify(dF) == 0,
                  f"Phi kills derivative free s={s} i={i} j={j}")
            check(sp.simplify(dT) == 0,
                  f"Phi kills derivative torsion s={s} i={i} j={j}")

            pF, pT = image_poly(s, sp.expand(P * f))
            check(sp.simplify(pF - p * F) == 0,
                  f"R-linearity free s={s} i={i} j={j}")
            remainder = sp.simplify(pT - p * T)
            check(remainder == 0 or bool(remainder.is_polynomial(p)),
                  f"R-linearity torsion mod R s={s} i={i} j={j}")

    source_free, source_torsion = image_poly(s, sp.Integer(1))
    check(source_free == 0, f"source free component s={s}")
    check(sp.simplify(source_torsion - p ** (-s) / s) == 0,
          f"source pole s={s}")

    Z = 1 + x**s * y
    check(sp.expand(delta(Z) - P * x ** (s - 1)) == 0,
          f"socle boundary s={s}")
    socle = phi_coords(s, s - 1, 0)
    check(socle == (sp.Integer(0), 1 / p), f"socle detector s={s}")

print(f"PASS {checks} exact checks")
