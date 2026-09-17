#!/usr/bin/env python3
"""Exact finite checks for the associated-graded scalar-Faber support filter.

The computation is deliberately below the full low-digit system.  It checks
the highest total-degree form of each scalar Faber mode and compares that form
with the native RNS rectangle.  A small direct SymPy replay independently
checks the leading-form formula against the positive-part construction.
"""
from __future__ import annotations

import json
import random
from fractions import Fraction
from math import comb, gcd
from pathlib import Path

import sympy as sp

X, Y, x, y = sp.symbols("X Y x y")


def faber(P: sp.Expr, m: int) -> sp.Expr:
    """Polynomial part of P^(m/N), with P monic of Y-degree N."""
    p = sp.Poly(P, Y, domain=sp.QQ[X])
    N = p.degree()
    B = {N - i: c for (i,), c in p.terms() if i != N and N - i <= m}
    power: dict[int, sp.Expr] = {0: sp.S.One}
    result: dict[int, sp.Expr] = {0: sp.S.One}
    for ell in range(1, m + 1):
        nxt: dict[int, sp.Expr] = {}
        for i, a in power.items():
            for j, b in B.items():
                if i + j <= m:
                    nxt[i + j] = nxt.get(i + j, 0) + a * b
        power = {i: sp.expand(a) for i, a in nxt.items() if a != 0}
        if not power:
            break
        coeff = sp.binomial(sp.Rational(m, N), ell)
        for i, a in power.items():
            result[i] = sp.expand(result.get(i, 0) + coeff * a)
    return sp.expand(sum(a * Y ** (m - i) for i, a in result.items()))


def homogeneous(expr: sp.Expr, degree: int) -> sp.Expr:
    return sp.expand(sum(c * X ** a * Y ** b
                         for (a, b), c in sp.Poly(expr, X, Y).terms()
                         if a + b == degree))


def top_formula(u: int, v: int, m: int) -> sp.Expr:
    g = u + v
    alpha = sp.Rational(u * m, g)
    return sp.expand(sum(sp.binomial(alpha, j) * X ** j * Y ** (m - j)
                         for j in range(m + 1)))


def native_top_support(u: int, v: int, m: int) -> dict[tuple[int, int], Fraction]:
    """Coefficients of top_formula after X=x-y, Y=y."""
    g = u + v
    alpha = Fraction(u * m, g)
    out: dict[tuple[int, int], Fraction] = {}
    for j in range(m + 1):
        # generalized binomial, computed exactly
        b = Fraction(1)
        for q in range(j):
            b *= alpha - q
            b /= q + 1
        for a in range(j + 1):
            c = b * comb(j, a) * ((-1) ** (j - a))
            out[(a, m - a)] = out.get((a, m - a), Fraction(0)) + c
    return {mon: c for mon, c in out.items() if c}


def mode_allowed(u: int, v: int, s: int, m: int) -> bool:
    """Whether the associated-graded top form fits the native rectangle."""
    g = u + v
    support = native_top_support(u, v, m)
    return all(a <= s * u and b <= s * v for a, b in support)


def direct_formula_check() -> int:
    """Independent direct construction at a small tuple (g=4)."""
    u, v, r, s = 1, 3, 2, 3
    random.seed(220917)
    U = sum(random.randint(-2, 2) * x ** a * y ** b
            for a in range(r * u + 1)
            for b in range(r * v + 1)
            if (a, b) != (r * u, r * v))
    P = sp.expand(((x ** u * y ** v) ** r + U).subs({x: X + Y, y: Y}))
    checks = 0
    for m in range(s * (u + v) + 1):
        actual = homogeneous(faber(P, m), m)
        expected = top_formula(u, v, m)
        assert sp.expand(actual - expected) == 0, (m, actual, expected)
        native = sp.expand(expected.subs({X: x - y, Y: y}))
        assert all(a <= s * u and b <= s * v
                   for (a, b), _ in sp.Poly(native, x, y).terms()
                   if _ != 0) == mode_allowed(u, v, s, m)
        checks += 2
    return checks


def table_row(u: int, v: int, r: int, s: int) -> dict[str, object]:
    g = u + v
    modes = list(range(s * g + 1))
    allowed = [m for m in modes if mode_allowed(u, v, s, m)]
    forced = [m for m in modes if m not in allowed]
    h = g // gcd(u, v)
    expected_forced = [m for m in modes
                      if (u * m) % g != 0 and m > min(s * u, s * v)]
    assert forced == expected_forced
    return {
        "u": u, "v": v, "g": g, "r": r, "s": s,
        "h_integer_alpha": h,
        "rectangle_total_degree_cap": min(s * u, s * v),
        "native_U_coefficients": (r * u + 1) * (r * v + 1) - 1,
        "native_V_coefficients": (s * u + 1) * (s * v + 1) - 1,
        "scalar_modes": len(modes),
        "associated_graded_allowed_modes": allowed,
        "associated_graded_dimension_upper_bound": len(allowed),
        "forced_zero_modes": forced,
    }


def main() -> int:
    direct_checks = direct_formula_check()
    rows = []
    for r, s in ((2, 3), (3, 5)):
        for u in range(1, 16):
            v = 16 - u
            if u == v:
                continue
            rows.append(table_row(u, v, r, s))
    report = {
        "status": "PASS",
        "direct_formula_checks": direct_checks,
        "rows": rows,
        "scope": "associated-graded top-form support only; full scalar-Faber/native-support intersection remains open",
    }
    Path(__file__).with_name("results.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
