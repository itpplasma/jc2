#!/usr/bin/env python3
"""Exact finite checks for two AUTHOR-PROOF CANDIDATE notes.

No samples establish universal source coverage, Newton--Puiseux lifting,
a polynomial Keller pair, independent review, or the repository gate.
Run with Python and SymPy; no network or filesystem mutations are needed.
"""
from __future__ import annotations

import json
import platform
from math import factorial

import sympy as sp

x, y, t = sp.symbols("x y t")
Hn, Kn = sp.symbols("Hn Kn")
lam = sp.symbols("lambda")


def validate_orders(n: int, r: int) -> None:
    if not (isinstance(n, int) and isinstance(r, int)
            and n >= r >= 1 and n % 2 == r % 2 == 1):
        raise ValueError("Require odd integers n >= r >= 1.")


def source_keys(n: int, r: int, c: sp.Expr, d: sp.Expr):
    validate_orders(n, r)
    c, d = sp.sympify(c), sp.sympify(d)
    if c == 0 or d == 0:
        raise ValueError("Both coefficients must be nonzero.")
    H = y**2 - c**2*x**n - 2*c*d*x**((n-r)//2)
    return H, x**r*H-d**2


def direct_period(F: sp.Expr, n: int, r: int,
                  c: sp.Expr = sp.Integer(2),
                  d: sp.Expr = sp.Integer(3)) -> sp.Expr:
    """Compute 2[z^2] int_0^(c z^-n+d z^r) F(z^-2,s) ds."""
    validate_orders(n, r)
    c, d = sp.sympify(c), sp.sympify(d)
    value = sp.S.Zero
    for (i, j), coefficient in sp.Poly(sp.expand(F), x, y).terms():
        numerator = 2 + 2*i + n*(j+1)
        denominator = n+r
        if numerator % denominator:
            continue
        k = numerator // denominator
        if 0 <= k <= j+1:
            value += (2*coefficient*sp.binomial(j+1, k)
                      * c**(j+1-k)*d**k/sp.Integer(j+1))
    return sp.cancel(value)


def source_basis(n: int, r: int, c: sp.Expr, d: sp.Expr):
    validate_orders(n, r)
    c, d = sp.sympify(c), sp.sympify(d)
    return sp.groebner(
        [y**2-Hn-c**2*x**n-2*c*d*x**((n-r)//2),
         x**r*Hn-Kn-d**2],
        y, x, Hn, Kn, order="lex", domain="EX")


def normal_period(F: sp.Expr, basis, r: int, d: sp.Expr) -> sp.Expr:
    """Independent normal reduction followed by the exceptional coefficients."""
    normal = basis.reduce(sp.expand(F))[1]
    answer = sp.S.Zero
    for (j, i, ell, k), coefficient in sp.Poly(
            normal, y, x, Hn, Kn).terms():
        if (j, i, ell) == (1, r-1, 0):
            answer += coefficient*(-1)**k*d**(2*k+2)/sp.Integer(k+1)
    return sp.cancel(answer)


def scalar_residue_screen(f: sp.Expr, h: sp.Expr) -> dict:
    """Only a necessary scalar test: callers must supply the source bridge."""
    fp, hp = sp.Poly(f, t), sp.Poly(h, t)
    if fp.degree() < 1 or fp.eval(0) == 0 or hp.is_zero:
        raise ValueError("Require deg(f)>=1, f(0)!=0, and h!=0.")
    sf = fp.sqf_part().monic().as_expr()
    primitive = sp.integrate(hp.as_expr(), t)
    primitive -= primitive.subs(t, 0)
    remainder = sp.rem(primitive, sf, t)
    mu0 = min(power[0] for power, coefficient in hp.terms() if coefficient != 0)
    supported = sp.gcd(hp.as_expr(), sf**max(1, hp.degree()))
    off = hp.degree() - mu0 - sp.degree(supported, t)
    return {"remainder": sp.expand(remainder),
            "off": int(off), "required": int(sp.degree(sf, t))}


def signed_degree(F: sp.Expr, a: int = 1, b: int = 2) -> int:
    poly = sp.Poly(sp.expand(F), x, y)
    if poly.is_zero:
        raise ValueError("The zero polynomial has no finite signed degree.")
    return max(a*i-b*j for (i, j), coefficient in poly.terms()
               if coefficient != 0)


def main() -> None:
    counts = {"period_formula": 0, "normal_projection": 0,
              "countercontrol": 0, "residue_screen": 0, "cubic": 0}
    for n, r in [(1, 1), (3, 1), (3, 3), (5, 1), (5, 3)]:
        H, K = source_keys(n, r, 2, 3)
        basis = source_basis(n, r, 2, 3)
        indices = [(0, 0, 0, 0), (0, 1, 0, 0), (r-1, 1, 0, 1),
                   (r-1, 1, 0, 3), (2*r-1, 1, 1, 1),
                   (3*r-1, 1, 2, 1), (r, 1, 0, 2), (r-1, 0, 1, 2)]
        for i, j, ell, k in indices:
            F = x**i*y**j*H**ell*K**k
            expected = (
                sp.Integer(3)**(2*(ell+k+1))*(-1)**k
                * sp.Rational(factorial(ell)*factorial(k),
                              factorial(ell+k+1))
                if j == 1 and i == r*(ell+1)-1 else sp.S.Zero)
            actual = direct_period(F, n, r)
            assert sp.cancel(actual-expected) == 0, (n, r, i, j, ell, k)
            counts["period_formula"] += 1
            assert sp.cancel(normal_period(F, basis, r, sp.Integer(3))
                             - expected) == 0
            counts["normal_projection"] += 1

    H, K = source_keys(3, 1, 1, 1)
    P = H*(1-sp.Rational(8, 5)*K)+lam*x*K**2
    Q = y*H**2*(-(27+22*H**2)/5+K*(298+792*H**2)/25)
    expected = -sp.Rational(257, 2100)*lam**2
    assert sp.cancel(direct_period(P**2*Q, 3, 1, 1, 1)-expected) == 0
    counts["countercontrol"] += 1
    assert sp.cancel(normal_period(P**2*Q, source_basis(3, 1, 1, 1),
                                   1, sp.Integer(1))-expected) == 0
    counts["countercontrol"] += 1

    f = (t-1)*(t-2)
    result = scalar_residue_screen(f, sp.diff(t*(t-1)*(t-2), t))
    assert result == {"remainder": 0, "off": 2, "required": 2}
    counts["residue_screen"] += 1
    result = scalar_residue_screen(f, f**2)
    assert result["remainder"] != 0 and result["off"] < result["required"]
    counts["residue_screen"] += 1

    tau = x**2*y
    H = x*(1+tau)
    R0 = x*y
    P = H**2+R0
    q = H**3+sp.Rational(3, 2)*H*R0
    T = sp.expand(q**2-P**3)
    assert sp.expand(T+sp.Rational(3, 4)*H**2*R0**2+R0**3) == 0
    counts["cubic"] += 1
    jac = sp.diff(P, x)*sp.diff(q, y)-sp.diff(P, y)*sp.diff(q, x)
    assert sp.expand(jac+sp.Rational(3, 2)*tau*(1+2*tau)) == 0
    counts["cubic"] += 1
    for F, expected_degree in [
            (P, 2), (q, 3), (T, 0), (T**2+3*T+1, 0),
            (P*T+q*T**2, 3)]:
        assert signed_degree(F) == expected_degree
        counts["cubic"] += 1

    print(json.dumps({
        "status": "PASS for the displayed finite exact checks only",
        "counts": counts, "total": sum(counts.values()),
        "python": platform.python_version(), "sympy": sp.__version__,
        "independent_review": False, "repository_gate_run": False,
        "unrestricted_JC2_proved": False
    }, indent=2))


if __name__ == "__main__":
    main()
