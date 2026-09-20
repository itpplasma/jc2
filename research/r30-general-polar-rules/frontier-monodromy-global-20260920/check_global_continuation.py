#!/usr/bin/env python3
"""Exact bounded author replay; not an unrestricted JC2 certificate.

Requires Python >= 3.10 and SymPy. The unbounded statements are proved in
notes 03--05; these checks test their formulas and selected controls only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
from pathlib import Path

import sympy as sp

r, y, x, z, w, X, Y, T = sp.symbols("r y x z w X Y T")
checks = 0


def require(condition: bool, name: str) -> None:
    global checks
    if not condition:
        raise AssertionError(name)
    checks += 1


def determinant_operator(A: sp.Expr, q: sp.Expr) -> sp.Expr:
    return sp.expand(
        (1 + 4*r*y**2)*(2*r*sp.diff(q, y) - sp.diff(A, y)*sp.diff(q, r))
        + q*(8*r**2*y - 2*sp.diff(A, y)*y**2)
    )


def jet(depth: int) -> tuple[sp.Expr, sp.Expr, int]:
    A = sp.Integer(0)
    q = r**3-r
    for n in range(depth):
        old = determinant_operator(A, q)
        B = sp.expand((1 if n == 0 else 0)-old.coeff(y, n))
        b0 = B.subs(r, 0)
        a_next = b0/sp.Integer(n+1)
        numerator = sp.expand(B+b0*(3*r**2-1))
        q_next, remainder = sp.div(numerator, 2*r*(n+1), r)
        require(remainder == 0, f"polynomial correction at row {n}")
        A = sp.expand(A+a_next*y**(n+1))
        q = sp.expand(q+q_next*y**(n+1))
        defect = sp.Poly(determinant_operator(A, q)-1, y)
        require(all(defect.nth(j) == 0 for j in range(n+1)),
                f"all rows through {n}")
    a = sp.degree(A, y)
    b = max(sp.Rational(i*a, 2)+j for (i, j), _ in sp.Poly(q, r, y).terms())
    bound = b+sp.Rational(a, 4)+1
    M = int(max(depth+1, sp.floor(bound)+1))
    require(M > bound and M >= depth+1, "finiteness threshold")
    require(A.subs(y, 0) == 0 and sp.diff(A, y).subs(y, 0) == 1,
            "first target-axis data")
    require(q.subs(y, 0) == r**3-r, "second target-axis data")
    return A, q, M


def native_pair(depth: int) -> tuple[sp.Expr, sp.Expr, sp.Expr, int]:
    A, q, M = jet(depth)
    rr = x**2*y**2-x
    ss = 2*x*y**2-1
    P = sp.expand(rr**2+A)
    Q = sp.expand(ss*q.subs(r, rr)+y**M)
    native = sp.expand(sp.diff(P, x)*sp.diff(Q, y)-sp.diff(P, y)*sp.diff(Q, x))
    formula = sp.expand(determinant_operator(A, q).subs(r, rr)
                        + 2*M*rr*ss*y**(M-1))
    require(native == formula, f"native determinant at depth {depth}")
    require(native.subs(y, 0) == 1, "whole retained axis has Jacobian one")
    require(P.subs(y, 0) == x**2 and Q.subs(y, 0) == x**3-x,
            "fixed retained-axis parametrization")
    for xx in [-1, 1]:
        require(P.subs({x: xx, y: 0}) == 1 and Q.subs({x: xx, y: 0}) == 0,
                f"affine collision at x={xx}")
    require(native != 1, "non-Keller global determinant")
    return P, Q, native, M


def order_and_initial(expression: sp.Expr) -> tuple[int, sp.Expr]:
    terms = sp.Add.make_args(sp.expand(expression))
    nonzero = [t for t in terms if t != 0]
    if not nonzero:
        raise ValueError("order of zero was requested")
    order = min(int(t.as_powers_dict().get(z, 0)) for t in nonzero)
    initial = sp.expand(sum(t/z**order for t in nonzero
                            if t.as_powers_dict().get(z, 0) == order))
    return order, initial


def norm_key(m: int, n: int, e: int, phi: sp.Expr) -> dict[str, object]:
    require(sp.gcd(m, n) == 1 and e <= min(m, n), "key hypotheses")
    phi_T = sp.Integer(0)
    c = sp.Integer(0)
    for term in sp.Add.make_args(sp.expand(phi)):
        exponent = int(term.as_powers_dict().get(z, 0))
        coefficient = term/z**exponent
        require(exponent < m+e and exponent != m, "allowed Laurent support")
        phi_T += coefficient*z**exponent*T**(exponent % m)
        if exponent == -n:
            c += coefficient
    require(c != 0, "nonzero leading Laurent coefficient")
    norm = sp.expand(sp.resultant(T**m-1, Y-phi_T, T))
    H = sp.Integer(0)
    for term in sp.Add.make_args(norm):
        exponent = int(term.as_powers_dict().get(z, 0))
        require(exponent % m == 0, "Kummer-invariant norm coefficient")
        if exponent <= 0:
            H += term/z**exponent*X**(-exponent//m)
    H = sp.expand(H)
    require(sp.Poly(H, Y).LC() == 1 and sp.degree(H, Y) == m, "monic key")
    order, initial = order_and_initial(H.subs({X: z**(-m), Y: phi+z**(m+e)*w}))
    require(order == m+e-(m-1)*n, "key exponent")
    require(sp.diff(initial, w) == m*c**(m-1), "uncancelled transverse residue")
    require(not sp.diff(initial, w).has(w), "affine-linear initial")
    return {"m": m, "n": n, "e": e, "order": order, "initial": str(initial)}


def run() -> dict[str, object]:
    # Correct rank-one replacement for the invalid smooth-to-immersive step.
    s, t = sp.symbols("s t")
    U, V = s+t**2, s*t+sp.Rational(2, 3)*t**3
    require(sp.expand(sp.diff(U, s)*sp.diff(V, t)-sp.diff(U, t)*sp.diff(V, s)) == s,
            "finite cusp determinant")
    require(sp.expand(t**3-3*U*t+3*V) == 0, "finite cusp cubic equation")
    require(sp.diff(U.subs(s, 0), t).subs(t, 0) == 0
            and sp.diff(V.subs(s, 0), t).subs(t, 0) == 0,
            "smooth critical line has nonimmersive cusp image")

    depth_rows = []
    for depth in range(1, 7):
        A, q, M = jet(depth)
        depth_rows.append({"depth": depth, "degree_A": int(sp.degree(A, y)),
                           "degree_r_q": int(sp.degree(q, r)), "M": M,
                           "field_degree_from_author_theorem": 4*M})
    P1, Q1, _, M1 = native_pair(1)
    native_pair(2)
    require(M1 == 3, "explicit degree-twelve instance")
    h = sp.Poly(sp.expand(Q1**2-P1*(P1-1)**2), x, y, domain=sp.QQ)
    g = sp.gcd(sp.gcd(h, h.diff(x)), h.diff(y))
    require(g.total_degree() == 0, "complete nodal pullback is squarefree")
    require(h.diff(y).as_expr().subs(y, 0) == x**2-1, "node-axis derivative")
    require(sp.total_degree(P1) == 8 and sp.total_degree(Q1) == 15,
            "explicit source degrees")

    cases = [
        (2, 3, 1, z**-3+2*z**-1+3+5*z),
        (3, 2, 2, z**-2+2*z**-1+3+z+4*z**2+5*z**4),
        (3, 1, 1, z**-1+2*z+3*z**2),
        (4, 3, 2, z**-3+z**-1+z+z**2+z**5),
    ]
    norm_rows = [norm_key(*case) for case in cases]
    return {"evidence_class": "AUTHOR-REPLAY; independent review pending",
            "status": "PASS_BOUNDED_EXACT_FORMULAS_AND_CONTROLS",
            "checks": checks, "depths": depth_rows, "norm_cases": norm_rows,
            "python": platform.python_version(), "sympy": sp.__version__,
            "repository_gate": "NOT_RUN; no complete checkout",
            "unrestricted_JC2_proved": False,
            "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path, help="write an author replay receipt")
    args = parser.parse_args()
    result = run()
    text = json.dumps(result, indent=2)+"\n"
    if args.json:
        args.json.write_text(text, encoding="utf-8")
    print(text, end="")
