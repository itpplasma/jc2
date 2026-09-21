#!/usr/bin/env python3
"""Exact controls for torsion/42 repairs. No Keller or group certification."""
from __future__ import annotations

import hashlib
from pathlib import Path
import sys
import sympy as sp

T, Z, Y = sp.symbols("t z y")
CHECKS = 0


def check(condition: bool, label: str) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(label)
    CHECKS += 1


def positive_power_part(p: sp.Expr, exponent: sp.Rational) -> tuple[sp.Expr, sp.Expr]:
    """Formal monic branch at infinity; return positive part and constant."""
    n = int(sp.degree(p, T))
    pole = sp.Rational(n)*exponent
    if not pole.is_integer:
        raise ValueError("This checker expects integral leading parameter degree")
    normalized = sp.expand(p.subs(T, 1/Z)*Z**n)
    series = sp.expand(sp.series(normalized**exponent, Z, 0, int(pole)+5).removeO()/Z**int(pole))
    positive = sum(term for term in sp.Add.make_args(series)
                   if term.as_powers_dict().get(Z, 0) < 0)
    return sp.expand(positive.subs(Z, 1/T)), sp.expand(series).coeff(Z, 0)


def field_degree(p: sp.Expr, q: sp.Expr) -> tuple[int, sp.Expr]:
    field = sp.QQ.frac_field(T)
    a = sp.Poly(p.subs(T,Y)-p, Y, domain=field)
    b = sp.Poly(q.subs(T,Y)-q, Y, domain=field)
    g = sp.gcd(a,b).monic()
    return int(g.degree()), g.as_expr()


def remainder_matrix(polynomials: list[sp.Expr], modulus: sp.Expr) -> sp.Matrix:
    n = int(sp.degree(modulus,T))
    columns = [sp.Matrix([sp.expand(sp.rem(f,modulus,T)).coeff(T,k) for k in range(n)])
               for f in polynomials]
    return sp.Matrix.hstack(*columns)


def main() -> None:
    exponent = sp.Rational(3,2)
    p = T**4+T**2
    q, c = positive_power_part(p,exponent)
    expected = T**6+sp.Rational(3,2)*T**4+sp.Rational(3,8)*T**2
    check(q == expected, "exact deepest-level positive part")
    check(c == -sp.Rational(1,16), "Laurent constant")
    factors = sp.factor_list(p)[1]
    check(any(multiplicity % 2 for _,multiplicity in factors), "p is not a polynomial square")
    degree, gcd = field_degree(p,q)
    check(degree == 2, "non-birational despite p not square")
    check(sp.expand(gcd-(Y**2-T**2)) == 0, "exact common generic-fibre polynomial")
    check(all(k[0] % 2 == 0 for k in sp.Poly(q,T).monoms()), "q factors through t squared")

    # This second p is indecomposable: a centered quartic quadratic composite
    # would be even, whereas t^4+t has a nonzero odd part.
    p = T**4+T
    q0, c0 = positive_power_part(p,exponent)
    check(q0 == T**6+sp.Rational(3,2)*T**3, "indecomposable control positive part")
    check(c0 == sp.Rational(3,8), "constant cancelling the degree-six contact term")
    q = q0+c0
    check(field_degree(p,q)[0] == 1, "strict-contact control is birational")
    contact = sp.expand(q*q-p**3)
    check(contact == T**3/8+sp.Rational(9,64), "exact contact polynomial")
    check(sp.degree(contact,T) == 3, "contact degree strictly below six")
    check(sp.degree(q0*q0-p**3,T) == 6, "uncancelled constant gives equality")
    check(sp.gcd(p,sp.diff(p,T)) == 1, "u=0 is a squarefree p fibre")
    w1, _ = positive_power_part(p,sp.Rational(1,2))
    check(w1 == T**2, "first positive root direction")
    check(remainder_matrix([1,T**2,p],p).rank() == 2, "fibre directions are not full rank four")
    check(remainder_matrix([1,T**2,p,q0],T**3+1).rank() == 2,
          "an exact root triple fails rank three on a squarefree p fibre")
    check(sp.rem(q0,T**3+1,T) == -sp.Rational(1,2), "three branches have identical q values")
    check(remainder_matrix([sp.Integer(1),T**2,p],T**7).rank() == 3,
          "monic fixed-p deepest family has dimension s=3, not s+1=4")
    check(sp.degree(p,T) == 4, "normalization projection degree is mprime*r=4")
    print(f"PASS: {CHECKS} exact assertions")
    print(f"Python {sys.version.split()[0]}; SymPy {sp.__version__}")
    print("checker_sha256="+hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print("Scope: exact algebraic falsifiers and normal-form controls; no universal group conclusion.")


if __name__ == "__main__":
    main()
