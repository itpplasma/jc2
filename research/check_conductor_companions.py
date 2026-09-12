#!/usr/bin/env python3
"""Exact replay of the named conductor/companion local models.

This is finite regression evidence for the formulas in
``docs/conductor-companion-intersection.md``.  It is deliberately not a
checker for the universal normalization or boundary theorems, and none of
the models below is an unknown plane Keller map.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import math
from pathlib import Path

import sympy as sp


CHECKS = 0


def require(value: object, label: str) -> None:
    global CHECKS
    if not bool(value):
        raise AssertionError(label)
    CHECKS += 1


def zero(expression: sp.Expr, label: str) -> None:
    require(sp.cancel(sp.expand(expression)) == 0, label)


def order(expression: sp.Expr, variable: sp.Symbol) -> int:
    polynomial = sp.Poly(sp.expand(expression), variable)
    if polynomial.is_zero:
        raise ValueError("zero has no finite order")
    return min(mon[0] for mon in polynomial.monoms())


def divide_by_linear_power(
    expression: sp.Expr,
    variable: sp.Symbol,
    linear: sp.Expr,
    power: int,
) -> sp.Expr:
    """Divide exactly by a power of a linear polynomial in ``variable``."""
    domain = sp.QQ.frac_field(*sorted(
        expression.free_symbols - {variable}, key=str
    ))
    quotient = sp.Poly(sp.expand(expression), variable, domain=domain)
    divisor = sp.Poly(sp.expand(linear), variable, domain=domain)
    for _ in range(power):
        quotient, remainder = sp.div(quotient, divisor)
        if sp.expand(remainder.as_expr()) != 0:
            raise AssertionError("claimed transverse divisor does not divide")
    return sp.expand(quotient.as_expr())


def semigroup_conductor(a: int, b: int) -> int:
    require(a >= 1 and b >= 1 and math.gcd(a, b) == 1,
            "cusp parameters must be coprime")
    return (a - 1) * (b - 1)


def main() -> None:
    x, y, u, v, r, s, t = sp.symbols("x y u v r s t")
    smooth_models = []

    # (z,w) -> (r,s)=(z, z*w-w^(m+1)/(m+1)).  The critical image has
    # normalization parameter t=w and semigroup <m,m+1>.
    for m in range(1, 9):
        source_r = x
        source_s = x * y - y ** (m + 1) / sp.Integer(m + 1)
        critical = x - y ** m
        jacobian = sp.Matrix([source_r, source_s]).jacobian([x, y]).det()
        zero(jacobian - critical, f"smooth m={m}: Jacobian")

        image_r = source_r.subs(x, y ** m)
        image_s = source_s.subs(x, y ** m)
        zero(image_r - y ** m, f"smooth m={m}: image r")
        zero(image_s - sp.Rational(m, m + 1) * y ** (m + 1),
             f"smooth m={m}: image s")

        image_equation = (m + 1) ** m * s ** m - m ** m * r ** (m + 1)
        pullback = image_equation.subs(
            {r: source_r, s: source_s}, simultaneous=True
        )
        companion = divide_by_linear_power(
            pullback, x, critical, 2
        ).subs(x, y ** m)
        conductor = semigroup_conductor(m, m + 1)
        require(order(companion, y) == conductor,
                f"smooth m={m}: companion contact")
        psi = y
        h = t ** conductor
        # h=H(psi)/psi' in the normalization coordinate.
        zero(h.subs(t, psi) - y ** conductor,
             f"smooth m={m}: h=H(psi)/psi prime")
        require(conductor == 1 * (conductor - 1) + 1,
                f"smooth m={m}: C7 length")
        smooth_models.append({
            "m": m,
            "e": 2,
            "f": 1,
            "conductor": conductor,
            "companion_order": order(companion, y),
            "length_formula": conductor,
        })

    # H(x,y)=(x^2-4*y^6/3, x*y+y^4).  Its critical curve is smooth, but
    # e=3 and the map to the target normalization has f=k=2.
    P = x ** 2 - sp.Rational(4, 3) * y ** 6
    Q = x * y + y ** 4
    critical_e3 = x + 2 * y ** 3
    jacobian_e3 = sp.Matrix([P, Q]).jacobian([x, y]).det()
    zero(jacobian_e3 - 2 * critical_e3 ** 2, "e=3 model: Jacobian")
    image_r = P.subs(x, -2 * y ** 3)
    image_s = Q.subs(x, -2 * y ** 3)
    zero(image_r - sp.Rational(8, 3) * y ** 6, "e=3 model: image r")
    zero(image_s + y ** 4, "e=3 model: image s")
    image_equation = 9 * r ** 2 + 64 * s ** 3
    pullback = image_equation.subs({r: P, s: Q}, simultaneous=True)
    companion = divide_by_linear_power(
        pullback, x, critical_e3, 3
    ).subs(x, -2 * y ** 3)
    # The target normalization is t=y^2, with semigroup <2,3>.
    conductor = semigroup_conductor(2, 3)
    psi = y ** 2
    h = t ** conductor / sp.diff(psi, y)
    require(order(companion, y) == 2 * (conductor - 1) + 1,
            "e=3 model: f*(c-1)+1 contact")
    require(order(h.subs(t, psi), y) == 2 * (conductor - 1) + 1,
            "e=3 model: h contact")
    e3_model = {
        "e": 3,
        "f": 2,
        "k": 2,
        "conductor": conductor,
        "companion_order": order(companion, y),
        "length_formula": 2 * (conductor - 1) + 1,
    }

    # Cyclic quotient-cover family from the sharp all-index local model.
    # The critical image has normalization t=v^n and semigroup <l,m>,
    # where l=n*m-1.  The direct division keeps the transverse multiplicity
    # e=n+1 and checks the actual companion order upstairs.
    quotient_models = []
    for n, m in itertools.product(range(2, 6), range(2, 5)):
        l = n * m - 1
        coefficients = [
            sp.binomial(n, j) / sp.Integer(m * j - l)
            for j in range(n + 1)
        ]
        target_r = sp.expand(sum(
            coefficients[j] * u ** j * v ** (l * (n - j))
            for j in range(n + 1)
        ))
        target_s = u * v
        critical = u + v ** l
        jacobian = sp.Matrix([target_r, target_s]).jacobian([u, v]).det()
        zero(jacobian - n * critical ** n,
             f"quotient n={n} m={m}: Jacobian")

        kappa = ((-1) ** n * sp.Integer(m) ** n * sp.factorial(n)
                 / sp.prod(m * i - 1 for i in range(1, n + 1)))
        image_r = target_r.subs(u, -v ** l)
        image_s = target_s.subs(u, -v ** l)
        zero(image_r - kappa * v ** (n * l),
             f"quotient n={n} m={m}: image r")
        zero(image_s + v ** (l + 1),
             f"quotient n={n} m={m}: image s")

        # r=kappa*t^l and s=-t^m, t=v^n.
        image_equation = r ** m - kappa ** m * (-1) ** l * s ** l
        pullback = image_equation.subs(
            {r: target_r, s: target_s}, simultaneous=True
        )
        companion = divide_by_linear_power(
            pullback, u, critical, n + 1
        ).subs(u, -v ** l)
        conductor = semigroup_conductor(l, m)
        expected = n * (conductor - 1) + 1
        require(order(companion, v) == expected,
                f"quotient n={n} m={m}: companion contact")
        psi = v ** n
        h = (t ** conductor / sp.diff(psi, v)).subs(t, psi)
        require(order(h, v) == expected,
                f"quotient n={n} m={m}: h contact")
        quotient_models.append({
            "n": n,
            "m": m,
            "l": l,
            "e": n + 1,
            "f": n,
            "conductor": conductor,
            "companion_order": order(companion, v),
            "length_formula": expected,
        })

    # Positive polynomial composition control: all four inverse identities
    # remain a separate exact sanity check, not a Keller counterexample.
    P = x + y ** 2
    Q = y + P ** 3
    gx = r - (s - r ** 3) ** 2
    gy = s - r ** 3
    zero(sp.Matrix([P, Q]).jacobian([x, y]).det() - 1,
         "positive control: Jacobian")
    zero(gx.subs({r: P, s: Q}, simultaneous=True) - x,
         "positive control: g1(F)=x")
    zero(gy.subs({r: P, s: Q}, simultaneous=True) - y,
         "positive control: g2(F)=y")
    zero(P.subs({x: gx, y: gy}, simultaneous=True) - r,
         "positive control: P(g)=r")
    zero(Q.subs({x: gx, y: gy}, simultaneous=True) - s,
         "positive control: Q(g)=s")

    result = {
        "status": "pass",
        "assertions": CHECKS,
        "smooth_models": smooth_models,
        "higher_index_model": e3_model,
        "quotient_models": quotient_models,
        "scope": (
            "exact named rational conductor/companion models and a positive "
            "four-inverse control; not a universal theorem or JC2 proof"
        ),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "independent_review": False,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
