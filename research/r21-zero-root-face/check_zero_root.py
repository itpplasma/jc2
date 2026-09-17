#!/usr/bin/env python3
"""Exact SymPy regression for the zero-root first-face exclusion.

The universal proof is in 01-zero-root-exclusion.md. This checker exercises
its algebra through symbolic expansion and support recovery. It deliberately
includes faces with more than two terms and every intermediate zero stratum.
An independent implementation using only integer convolution and Fraction
arithmetic is in oracle_zero_root.py.
"""
from __future__ import annotations

import json
from itertools import combinations
from math import gcd
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
OUT = HERE / "results" / "checker.json"
x, y = sp.symbols("x y")
results: list[dict[str, object]] = []


def check(name: str, condition: bool, detail: str = "") -> None:
    status = "PASS" if bool(condition) else "FAIL"
    results.append({"name": name, "status": status, "detail": detail})
    print(f"[{status}] {name}" + (f" -- {detail}" if detail else ""))


def support(poly: sp.Expr) -> dict[tuple[int, int], sp.Expr]:
    ppoly = sp.Poly(sp.expand(poly), x, y)
    return {mon: coeff for mon, coeff in ppoly.terms() if coeff != 0}


# The literal tie used in the proof, checked without choosing a face family.
A, B, ru, rv, i, j = sp.symbols("A B ru rv i j")
tie = sp.expand((A*i-B*j)-(A*ru-B*rv) + A*(ru-i)-B*(rv-j))
check("weight_tie_identity", tie == 0)

# Projection on the x exponent is injective on one signed-weight line.
a, b, aa, bb = sp.symbols("a b aa bb")
weight_difference = sp.expand((A*a-B*b)-(A*aa-B*bb))
same_x_remainder = sp.expand(weight_difference.subs(aa, a))
check("signed_line_projection_identity",
      sp.expand(same_x_remainder-B*(bb-b)) == 0,
      "same x exponent and equal signed weight force b=bb because B>0")

# The inherited binomial-only route did not cover a general perfect power.
multi = sp.expand((1+x+x**2)**2)
check("old_binomial_route_is_not_general", len(sp.Poly(multi, x).terms()) == 5,
      f"(1+X+X^2)^2 has {len(sp.Poly(multi, x).terms())} terms")

family_count = 0
zero_strata_count = 0
family_failure = False
for Aval, Bval in [(1, 1), (1, 2), (2, 1), (2, 3), (3, 2)]:
    assert gcd(Aval, Bval) == 1
    for m in range(1, 4):
        for d in (1, 2):
            u = Bval*m
            v = Aval*m+d
            interior = list(range(1, m))
            for size in range(len(interior)+1):
                for chosen in combinations(interior, size):
                    active = (0,) + chosen + (m,)
                    if m == 1:
                        active = (0, 1)
                    # Nonzero signed coefficients include both signs. The
                    # endpoints are unique extreme terms in every power.
                    coeff = {k: (1 if k == 0 else (-1)**k*(k+1)) for k in active}
                    H = sp.expand(sum(coeff[k]*x**(u-Bval*k)*y**(v-Aval*k)
                                      for k in active))
                    C = sp.Poly(sp.expand(H.subs(y, 1)), x)
                    Hsupp = support(H)
                    x_exponents = [point[0] for point in Hsupp]
                    check_base = (
                        len(Hsupp) == len(active)
                        and len(set(x_exponents)) == len(x_exponents)
                        and len(C.terms()) == len(Hsupp)
                        and C.degree() > min(x_exponents)
                        and C.nth(min(x_exponents)) != 0
                    )
                    for r in (2, 3):
                        ppoly = sp.Poly(sp.expand(H**r), x, y)
                        ruval, rvval = r*u, r*v
                        ratios = []
                        for (ii, jj), cc in ppoly.terms():
                            if cc != 0 and ii < ruval:
                                ratios.append(sp.Rational(rvval-jj, ruval-ii))
                        ok = (
                            ppoly.coeff_monomial(x**ruval*y**rvval) == 1
                            and sp.Poly(ppoly.as_expr().subs(x, 0), y).degree() == r*d
                            and bool(ratios)
                            and min(ratios) == sp.Rational(Aval, Bval)
                            and len(ppoly.terms()) >= 2
                            and sp.expand(ppoly.as_expr()-H**r) == 0
                            and check_base
                        )
                        if not ok:
                            family_failure = True
                            check(f"family_{family_count}_power_r{r}", False,
                                  f"A={Aval},B={Bval},m={m},d={d},active={active}")
                    family_count += 1
                    zero_strata_count += len(interior)-len(chosen)

check("all_sparse_signed_face_families", not family_failure,
      f"{family_count} face families; {zero_strata_count} omitted intermediate coefficients")

# Sharp control: without the source-line point, the monomial case survives.
Hmono = x**6*y**7
Cmono = sp.Poly(Hmono.subs(y, 1), x)
Pmono = sp.expand(Hmono**2)
check("monomial_control_without_source_line",
      len(Cmono.terms()) == 1 and Pmono.subs(x, 0) == 0,
      "C=X^6 has no nonzero root and P(0,y)=0, so the source-line input is essential")

passed = sum(item["status"] == "PASS" for item in results)
status = "PASS" if passed == len(results) else "FAIL"
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps({
    "status": status,
    "checks": len(results),
    "passed": passed,
    "face_families": family_count,
    "omitted_intermediate_coefficients": zero_strata_count,
    "results": results,
}, indent=2) + "\n")
print(f"{passed}/{len(results)} checks PASS; {family_count} sparse face families")
raise SystemExit(0 if status == "PASS" else 1)
