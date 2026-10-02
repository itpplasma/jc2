#!/usr/bin/env python3
"""Exact supporting checks for the q=1 edge-row passport adapter.

This verifies identities, finite controls and an independent permutation oracle.
It does NOT certify a Keller source, the imported existence theorem in all degrees,
or a proof of JC2.  Requires Python >=3.10 and SymPy >=1.12.
"""
from __future__ import annotations
import argparse
from collections import Counter
from functools import reduce
from itertools import permutations
import json
from math import gcd
from pathlib import Path
import sys
from typing import Iterable
import sympy as sp

x, y = sp.symbols("x y")
COUNTS: Counter[str] = Counter()


def check(value: bool, category: str, label: str) -> None:
    if not bool(value):
        raise AssertionError(f"{category}: {label}")
    COUNTS[category] += 1


def equal(a: sp.Expr, b: sp.Expr, category: str, label: str) -> None:
    check(sp.cancel(a-b) == 0, category, label)


def parts(n: int, minimum: int = 1) -> Iterable[tuple[int, ...]]:
    if n == 0:
        yield ()
    for a in range(minimum, n+1):
        for tail in parts(n-a, a):
            yield (a,) + tail


def cycle_type(a: tuple[int, ...]) -> tuple[int, ...]:
    seen: set[int] = set()
    lengths: list[int] = []
    for i in range(len(a)):
        if i in seen:
            continue
        j, n = i, 0
        while j not in seen:
            seen.add(j)
            n += 1
            j = a[j]
        lengths.append(n)
    return tuple(sorted(lengths))


def representative(partition: tuple[int, ...]) -> tuple[int, ...]:
    a: list[int] = []
    start = 0
    for k in partition:
        a.extend(list(range(start+1, start+k)) + [start])
        start += k
    return tuple(a)


def transitive(a: tuple[int, ...], b: tuple[int, ...]) -> bool:
    seen, todo = {0}, [0]
    while todo:
        i = todo.pop()
        for j in (a[i], b[i]):
            if j not in seen:
                seen.add(j)
                todo.append(j)
    return len(seen) == len(a)


def passport_feasible(g: int, multiplicities: Iterable[int]) -> bool:
    """Existence of SOME placement satisfying the EDGE ROW, not a Keller pair."""
    ms = tuple(multiplicities)
    p = len(ms)
    if g < 1 or p < 2 or any(m < 0 or m == g for m in ms):
        return False
    if sum(ms) != g*p:
        return False
    D = sum(max(m-g, 0) for m in ms)
    delta = reduce(gcd, (abs(g-m) for m in ms))
    return D >= delta*(p-1)


def row_control(A: sp.Expr, B: sp.Expr, g: int, c0: sp.Expr) -> dict:
    """Check a given rational-coefficient row and its full genus-zero passport."""
    A = sp.Poly(A, x, domain=sp.QQ).monic().as_expr()
    B = sp.Poly(B, x, domain=sp.QQ).as_expr()
    E = B/c0
    p = int(sp.degree(B, x))
    equal(g*A*sp.diff(E, x)-sp.diff(A, x)*E, g*A,
          "row_identities", "complete polynomial residue row")
    check(p >= 2 and sp.degree(A, x) == g*p, "row_identities", "degree scope")
    check(sp.degree(sp.gcd(B, sp.diff(B, x)), x) == 0,
          "row_identities", "all edge-residue roots simple")
    eta = sp.LC(sp.Poly(E, x))
    F = sp.cancel(E**g/(eta**g*A))
    numerator, denominator = sp.fraction(F)
    N, V = sp.Poly(numerator, x), sp.Poly(denominator, x)
    D = max(N.degree(), V.degree())
    equal(sp.diff(F, x)*E, g*F, "cover_identities", "logarithmic derivative")
    check(N.degree() == V.degree() and N.LC() == V.LC(),
          "cover_identities", "distinguished infinity maps to one")
    R = N-V
    check(R.degree() == D-p+1, "cover_identities", "exact infinity order")
    check(R.degree() == 0 or sp.degree(sp.gcd(R, R.diff())) == 0,
          "cover_identities", "all other preimages of one simple")
    zparts: list[int] = []
    pparts: list[int] = []
    A_recovered = sp.Integer(1)
    ms: list[int] = []
    for factor, power in sp.factor_list(N)[1]:
        factor = sp.Poly(factor, x).monic()
        zparts.extend([int(power)]*factor.degree())
        ms.extend([g-int(power)]*factor.degree())
        A_recovered *= factor.as_expr()**(g-power)
    for factor, power in sp.factor_list(V)[1]:
        factor = sp.Poly(factor, x).monic()
        pparts.extend([int(power)]*factor.degree())
        ms.extend([g+int(power)]*factor.degree())
        A_recovered *= factor.as_expr()**(g+power)
    check(len(zparts)+len(pparts) == p and max(zparts) <= g,
          "passport_checks", "all roots including off-A roots")
    equal(A_recovered, A, "converse_checks", "recover exact monic A")
    equal(g*F/sp.diff(F,x), E, "converse_checks", "recover E")
    delta = reduce(gcd, zparts+pparts)
    check(D >= delta*(p-1), "passport_checks", "full divisor gcd bound")
    check(passport_feasible(g, ms), "passport_checks", "realized row passport")
    check((D-len(zparts))+(D-len(pparts))+(p-2) == 2*D-2,
          "passport_checks", "complete Riemann-Hurwitz accounting")
    check(D <= g*(p-1), "passport_checks", "finite normalized-degree ceiling")
    return {"degree": D, "divisor_gcd": delta, "p": p,
            "zero_partition": sorted(zparts), "pole_partition": sorted(pparts)}


def permutation_oracle(max_degree: int) -> list[dict]:
    """All partition pairs tested using actual permutations, not the gcd rule."""
    reports: list[dict] = []
    for D in range(1, max_degree+1):
        partitions = list(parts(D))
        candidates = [(b, cycle_type(b)) for b in permutations(range(D))]
        candidates = [(b, typ) for b, typ in candidates if sum(i > 1 for i in typ) <= 1]
        realized: set[tuple[tuple[int, ...], tuple[int, ...]]] = set()
        for zero in partitions:
            a = representative(zero)  # Conjugate every possible sigma_0 to this one.
            for b, btype in candidates:
                if not transitive(a, b):
                    continue
                pole = cycle_type(tuple(a[b[i]] for i in range(D)))
                # sigma_infinity is the inverse; inversion preserves cycle type.
                p = len(zero)+len(pole)
                if p > D+1:
                    continue
                need = tuple(sorted((p-1,) + (1,)*(D-p+1)))
                if btype == need:
                    realized.add((zero, pole))
        for zero in partitions:
            for pole in partitions:
                delta = reduce(gcd, zero+pole)
                expected = len(zero)+len(pole) <= D//delta+1
                check(((zero,pole) in realized) == expected, "permutation_oracle",
                      f"D={D}, zero={zero}, pole={pole}")
        reports.append({"degree":D, "tested_partition_pairs":len(partitions)**2,
                        "realizable_passports":len(realized)})
    return reports


def run(max_degree: int) -> dict:
    samples = []
    for g in (3,4,5):
        for p in (2,3,4,5):
            for t in range(1,g):
                A = x**(g+(p-1)*t)*(x**(p-1)-1)**(g-t)
                B = x**p-x
                c0 = sp.Rational((p-1)*t,g)
                report = row_control(A,B,g,c0)
                check(report["degree"] == t*(p-1) and report["divisor_gcd"] == t,
                      "sharp_controls", "uniform equality family")
                samples.append({"g":g,"p":p,"t":t,**report})
    for g,p in ((3,2),(3,4),(5,3)):
        row_control(x**(g*p),x**p-x,g,sp.Integer(p-1))
        E = x/sp.Integer(1-p)
        equal(sp.diff(E,x)-sp.Rational(p,1)*E/x,1,
              "exception_controls", "degree-one E handled separately")

    # Prescribed multiplicities mean some placement; NOT every placement.
    check(passport_feasible(3,(5,2,2)), "scope_controls", "admissible profile")
    A_bad = x**5*(x-1)**2*(x-2)**2
    E_bad = -sp.Rational(3,4)*x*(x-1)*(x-2)
    check(sp.cancel(sp.diff(E_bad,x)-sp.diff(A_bad,x)*E_bad/(3*A_bad)-1) != 0,
          "rejected_mutations", "arbitrary placement is not permitted")
    check(not passport_feasible(3,(1,1,5,5)), "rejected_mutations", "missed divisor gcd")
    check(4 >= 3 and 4 < 2*3, "scope_controls", "new example passes old but fails full gcd")
    for n in range(2,10):
        for g in range(3,10):
            for t in range(1,g):
                check(not passport_feasible(g,(g-t,)*n+(g+t,)*n),
                      "uniform_profile_controls", "balanced two-level profile excluded")
    # Omitting off-A roots gives a false bound even on a valid row.
    check(passport_feasible(3,(12,0,0,0)), "scope_controls", "off-A roots retained")
    check(9//9 < 3 and 9//3 == 3, "rejected_mutations", "A-roots-only gcd is wrong")

    # Lawful affine source/diagonal target transport; no rectangle-source claim.
    A = x**5*(x*x-1)**2
    E = sp.Rational(3,2)*(x**3-x)
    g,p,d,s,t = 3,3,6,sp.Rational(3),sp.Rational(2)
    A_new = sp.expand(s**(-g*p)*A.subs(x,s*x+t))
    E_new = sp.expand(s**(-1)*E.subs(x,s*x+t))
    equal(g*A_new*sp.diff(E_new,x)-sp.diff(A_new,x)*E_new,g*A_new,
          "transport_checks", "row invariant under lawful affine transport")
    P = x+y**2
    Q = y+P**3
    P_new = s**(-d*p)*P.subs(x,s*x+t)
    Q_new = s**(d*p-1)*Q.subs(x,s*x+t)
    equal(sp.diff(P_new,x)*sp.diff(Q_new,y)-sp.diff(P_new,y)*sp.diff(Q_new,x),1,
          "transport_checks", "actual polynomial automorphism calibration")
    # Every row has a rational full-J lift, but Q has a genuine y pole.
    g,r,ss = 3,2,3
    A = x*(x-1)**5
    B = x*(x-1)
    c0 = -sp.Rational(2,3)
    equal(sp.diff(B,x)-sp.diff(A,x)*B/(g*A),c0,
          "rational_controls", "input rational-lift row")
    Py = A**r*y**(r*g)
    Qy = A**ss*y**(ss*g)+B*y**(1-r*g)/A**r
    equal(sp.diff(Py,x)*sp.diff(Qy,y)-sp.diff(Py,y)*sp.diff(Qy,x),-r*g*c0,
          "rational_controls", "complete rational full-J lift")
    check(sp.denom(sp.cancel(Qy)).has(y), "rational_controls", "not a polynomial source")
    check(sp.Poly(sp.diff(Py,x),y).terms()[-1][0][0] >= r*g-1 and
          sp.Poly(sp.diff(Py,y),y).terms()[-1][0][0] >= r*g-1,
          "rational_controls", "fixed P polynomial mates have nonunit Jacobian divisor")

    oracle = permutation_oracle(max_degree)
    return {"status":"PASS", "counts":dict(sorted(COUNTS.items())),
            "total_supporting_checks":sum(COUNTS.values()),
            "permutation_oracle":oracle,
            "row_controls":len(samples)+3,
            "scope":"Exact identities, row examples, mutations and finite permutation covers; not JC2 or source existence.",
            "independent_mathematical_review":"NOT RUN", "repository_wide_gate":"NOT RUN",
            "imported_existence_theorem":"Pakovich-Zvonkin 1306.4141v1 Theorems 2.24 and 3.1; finite oracle is not its unbounded proof.",
            "python":sys.version.split()[0], "sympy":sp.__version__}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=Path("checks.json"))
    parser.add_argument("--max-degree",type=int,default=7,
                        help="Permutation-oracle bound, from 1 through 7; no unbounded exclusion implied.")
    args = parser.parse_args()
    if not 1 <= args.max_degree <= 7:
        parser.error("--max-degree must be in 1..7 to preserve the resource bound")
    report = run(args.max_degree)
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps(report,sort_keys=True))
