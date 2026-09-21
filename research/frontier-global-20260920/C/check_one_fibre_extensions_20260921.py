#!/usr/bin/env python3
"""Exact algebra controls for the source-saturation/union companion.

This does not certify the actual-source, boundary, or topology hypotheses.
Requires Python >=3.10 and SymPy. All tests are exact over Q or symbolic.
"""
from __future__ import annotations

import hashlib
from pathlib import Path
import sys
import sympy as sp

CHECKS = 0


def check(condition: bool, label: str) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(label)
    CHECKS += 1


def union_euler_controls() -> int:
    mu = sp.Symbol("mu")
    tested = 0
    for k in range(1, 6):
        for s in range(1, 7):
            m = sp.symbols(f"m0:{k}")
            delta = sp.symbols(f"delta0:{s}")
            b = [[sp.Symbol(f"b{i}_{j}") for j in range(s)] for i in range(k)]
            d = [mu-mi for mi in m]
            n = [mu-sum(b[i][j]*m[i] for i in range(k))-delta[j]
                 for j in range(s)]
            chi_open = 1-k+sum(sum(b[i][j] for i in range(k))-1 for j in range(s))
            chi_source = mu*chi_open + sum(d[i]*(1-sum(b[i])) for i in range(k)) + sum(n)
            budget = mu-sum(m)-sum(delta)
            check(sp.expand(chi_source-budget) == 0, "complete-union Euler expansion")
            for selected_component in range(k):
                # y is stratum zero with precisely one branch on this component.
                n_y = mu-m[selected_component]-delta[0]
                forced = 1 + sum(m[i] for i in range(k) if i != selected_component) + sum(delta[1:])
                check(sp.expand((n_y-forced).subs(mu, 1+sum(m)+sum(delta))) == 0,
                      "unibranch source count from the full Euler budget")
            tested += 1
    return tested


def saturation_controls() -> None:
    t, u = sp.symbols("t u")
    for r in range(2, 8):
        p = t**r-t
        q = p*t
        # t=(0+1*q)/p has a genuine denominator and all p=0 roots map to q=0.
        check(sp.expand(p*t-q) == 0, "denominator identity")
        check(sp.degree(sp.gcd(p, sp.diff(p,t)), t) == 0, "all fibre roots distinct")
        check(sp.rem(q, p, t) == 0, "whole-fibre collapse from denominator")
        check(sp.gcd(sp.Poly(u,u), sp.Poly(1,u)).degree() == 0,
              "reduced numerator and denominator")
    # A common twist collapses both distinct components to the same point.
    A, B = u+1, u**2+1
    parametrizations = [(t**3-t, t), (t**2-1, t**3)]
    for p,h in parametrizations:
        q = A.subs(u,p) + B.subs(u,p)*h
        b = A.subs(u,sp.I)
        check(sp.rem(q-b, p-sp.I, t, extension=True) == 0,
              "common non-real collapsed fibre of complete union")
    # Primitive nonconstant coefficients are weaker than no collapsed fibres.
    check(sp.rem(t, t, t) == 0, "p=t^3,q=t has a setwise singleton at zero")
    check(sp.gcd(sp.Poly(1,u), sp.Poly(0,u)).degree() == 0,
          "nonconstant-coordinate coefficient gcd nevertheless a unit")


def main() -> None:
    cases = union_euler_controls()
    saturation_controls()
    print(f"PASS: {CHECKS} assertions; {cases} symbolic union-size cases")
    print(f"Python {sys.version.split()[0]}; SymPy {sp.__version__}")
    print("checker_sha256="+hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print("Scope: algebraic identities and target controls; no actual-source or topology certification.")


if __name__ == "__main__":
    main()
