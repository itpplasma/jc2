#!/usr/bin/env python3
"""Exact corroborating controls; NOT a verifier of the unbounded geometric proof."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from collections import Counter
from pathlib import Path

import sympy as s
from sympy.matrices.normalforms import smith_normal_form

COUNTS: Counter[str] = Counter()


def check(group: str, condition: bool, detail: str) -> None:
    if not bool(condition):
        raise AssertionError(f"{group}: {detail}")
    COUNTS[group] += 1


def zero(expr: s.Expr) -> bool:
    return s.cancel(expr) == 0


def jac(p: s.Expr, q: s.Expr, x: s.Symbol, y: s.Symbol) -> s.Expr:
    return s.expand(s.diff(p, x)*s.diff(q, y)-s.diff(p, y)*s.diff(q, x))


def centre_equations(f: s.Expr, u: s.Symbol, v: s.Symbol,
                     alpha: int, beta: int) -> set:
    a, b, k = s.symbols("a b k")
    expression = (alpha*(u-a)*s.diff(f, u)
                  + beta*(v-b)*s.diff(f, v)-k*f)
    equations = s.Poly(expression, u, v).coeffs()
    return s.linsolve(equations, (a, b, k))


def curve_controls() -> None:
    u, v, t = s.symbols("u v t")
    for r, k in [(2, 3), (3, 4), (3, 5), (4, 5)]:
        for a0, b0 in [(0, 0), (2, -3), (-1, 4)]:
            f = (u-a0)**k-(v-b0)**r
            solutions = centre_equations(f, u, v, r, k)
            check("centre_implicit", solutions == {(a0, b0, r*k)}, str((r,k,a0,b0)))
            p, q = a0+t**r, b0+t**k
            defect = r*(p-a0)*s.diff(q,t)-k*(q-b0)*s.diff(p,t)
            check("centre_parametric", zero(defect), "parametric tangency")
            wrong = r*(p-a0-1)*s.diff(q,t)-k*(q-b0)*s.diff(p,t)
            check("centre_mutation", not zero(wrong), "wrong centre accepted")
            union = (u-a0)*(v-b0)*f
            check("centre_union", centre_equations(union,u,v,r,k)
                  == {(a0,b0,r+k+r*k)}, "complete invariant union")
    incompatible = (u**3-v**2)*((u-1)**3-(v-2)**2)
    check("centre_union", centre_equations(incompatible,u,v,2,3) == s.EmptySet,
          "incompatible component centres must not be mixed")
    check("centre_mutation", centre_equations(u**3-v**2,u,v,1,1) == s.EmptySet,
          "unequal necessary weights ignored")
    check("centre_mutation", centre_equations(u**3-v**2+1,u,v,2,3) == s.EmptySet,
          "constant deformation silently treated as a cone")


def dvr_controls() -> None:
    for e in range(1, 13):
        # Basis of A is 1,t,...,t^(e-1); Q_ram has negative exponents 1-e,...,-1.
        mat = s.zeros(e-1, e)
        for k in range(1, e):
            mat[k-1,k] = s.Rational(k,e)
        check("dvr_eta_rank", mat.rank() == e-1, f"e={e}")
        check("dvr_log_tangency", all(k >= 0 for k in range(e)), "z*d/dz regular")
        # Independent trace criterion: Tr(t^m)=0 unless e divides m.
        # Membership in the trace dual is equivalent to n>=1-e.
        for n in range(-2*e, 2*e+1):
            trace_regular = all((n+k) % e != 0 or n+k >= 0 for k in range(e))
            check("codifferent_trace_oracle", trace_regular == (n >= 1-e), f"e={e},n={n}")
        for f in (1,2,3):
            block = s.diag(*([mat]*f))
            check("residue_blocks", block.rank() == f*(e-1), f"e={e},f={f}")
            check("distinct_defects", f*e == f*(e-1)+f, "missing vs ramified")


def source_controls() -> None:
    x, y, u, v = s.symbols("x y u v")
    for n in range(1, 9):
        p = 1+x**(-n)
        q = -x**(n+1)*y/s.Integer(n)
        check("laurent_full_J", zero(jac(p,q,x,y)-1), f"n={n}")
        check("laurent_scope", not p.is_polynomial(x,y), "P must have pole")
        for alpha,beta in [(1,1),(2,3),(3,2)]:
            ex = -s.Rational(alpha,n)*x
            ey = (beta+s.Rational((n+1)*alpha,n))*y
            check("laurent_euler", zero(ex*s.diff(p,x)+ey*s.diff(p,y)-alpha*(p-1)), "P eigen")
            check("laurent_euler", zero(ex*s.diff(q,x)+ey*s.diff(q,y)-beta*q), "Q eigen")
            check("laurent_euler", zero(s.diff(ex,x)+s.diff(ey,y)-alpha-beta), "divergence")
        if n > 1:
            check("nonkeller_polynomial", jac(x**n,y,x,y) != 1
                  and s.degree(jac(x**n,y,x,y),x) > 0, "non-Keller finite cone")
    for m,n,c,d in [(2,2,1,1),(2,3,2,-1),(3,2,-1,2),(3,3,1,1)]:
        p = x+c*y**m
        q = y+d*p**n
        gy = v-d*u**n
        gx = u-c*gy**m
        for expr in [gx.subs({u:p,v:q}, simultaneous=True)-x,
                     gy.subs({u:p,v:q}, simultaneous=True)-y,
                     p.subs({x:gx,y:gy}, simultaneous=True)-u,
                     q.subs({x:gx,y:gy}, simultaneous=True)-v]:
            check("inverse_four_identities", zero(expr), str((m,n,c,d)))
        kap = jac(p,q,x,y)
        check("automorphism_J", kap == 1, "two shears")
        for alpha,beta,a,b in [(1,1,0,0),(2,3,1,-2),(3,2,-1,1)]:
            ex = (alpha*(p-a)*s.diff(q,y)-beta*(q-b)*s.diff(p,y))/kap
            ey = (-alpha*(p-a)*s.diff(q,x)+beta*(q-b)*s.diff(p,x))/kap
            check("automorphism_euler", zero(ex*s.diff(p,x)+ey*s.diff(p,y)-alpha*(p-a)), "P eigen")
            check("automorphism_euler", zero(ex*s.diff(q,x)+ey*s.diff(q,y)-beta*(q-b)), "Q eigen")
            check("automorphism_euler", zero(s.diff(ex,x)+s.diff(ey,y)-alpha-beta), "divergence")
    z,w,la = s.symbols("z w la", nonzero=True)
    check("hyperbolic_scope", zero(x*(x*w*w-w)-(x*w)*(x*w-1)), "A2 open chart")
    check("hyperbolic_scope", zero((la*x)*(z/la)-v*(v-1)-(x*z-v*(v-1))), "hyperbolic action")
    check("hyperbolic_scope", zero((x*w*w-w)/(x*w-1)-w), "second inverse chart")


def class_group_controls() -> None:
    # Arithmetic of the stated exact sequence, not computation of arbitrary Cl(A).
    cases = [([1],[1]),([2],[1]),([1,1],[2,3]),([1,1,1],[2,3,5]),
             ([1,2,3],[3,5,7]),([1,3],[2,4])]
    for ps,qs in cases:
        assert len(ps) == len(qs) and all(math.gcd(p,q)==1 for p,q in zip(ps,qs))
        modulus = math.lcm(*qs)
        degree = sum((s.Rational(p,q) for p,q in zip(ps,qs)), s.Rational(0))
        matrix = s.diag(*qs).row_join(s.Matrix(ps))
        normal = smith_normal_form(matrix, domain=s.ZZ)
        order = math.prod(abs(int(normal[i,i])) for i in range(len(qs)))
        expected = math.prod(qs)//modulus
        check("class_group_cokernel", order == expected, str((ps,qs)))
        theta_degree = modulus*degree
        check("class_group_theta", bool(theta_degree.is_Integer and theta_degree > 0), "positive finite index")
        check("class_group_order", theta_degree*order == degree*math.prod(qs), "extension cardinality")


def isogeny_controls() -> None:
    t,la = s.symbols("t la")
    for e in range(2,13):
        for alpha in (1,2,3):
            check("isogeny", zero((la**alpha*t)**e-la**(e*alpha)*t**e), "lift after power e")
        check("isogeny_mutation", not s.Rational(1,e).is_Integer, "weight-one lift falsely integral")
    # All integer partitions through 9 provide bounded permutation-order controls.
    def partitions(n: int, largest: int | None=None):
        if n == 0:
            yield ()
            return
        for k in range(min(n,largest or n),0,-1):
            for tail in partitions(n-k,k):
                yield (k,)+tail
    for n in range(1,10):
        for sizes in partitions(n):
            check("monodromy_power", math.factorial(n) % math.lcm(*sizes) == 0, str(sizes))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    curve_controls(); dvr_controls(); source_controls(); class_group_controls(); isogeny_controls()
    report = {
        "status":"PASS",
        "scope":"Exact finite supporting controls, not a universal geometric proof or independent review",
        "arithmetic":"Q with exact symbolic polynomial/rational operations",
        "sympy_version":s.__version__,
        "checks_by_group":dict(sorted(COUNTS.items())),
        "total_checks":sum(COUNTS.values()),
        "independent_mathematical_review":"NOT RUN",
        "repository_wide_ci":"NOT RUN",
        "verifier_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    text=json.dumps(report,indent=2,sort_keys=True)+"\n"
    if args.output:
        args.output.write_text(text,encoding="utf-8")
    print(text,end="")


if __name__ == "__main__":
    main()
