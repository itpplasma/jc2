#!/usr/bin/env python3
"""Exact author replay for the boundary-cancellation packet.

The finite tests supplement the written all-parameter proofs. They do not
certify the boundary-image theorem, global polynomial realization, or JC2.
Requires Python 3 and SymPy. No network calls or repository mutations.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
from pathlib import Path

import sympy as sp

BASE_REF = "f5dede1d1d209df8b2fc57a91ef68bd005b573e5"
u, v, x, y = sp.symbols("u v x y")


def zero(expr: sp.Expr, label: str) -> None:
    if sp.cancel(sp.expand(expr)) != 0:
        raise AssertionError(f"{label}: {sp.factor(expr)}")


def jac(f: sp.Expr, g: sp.Expr, a: sp.Symbol, b: sp.Symbol) -> sp.Expr:
    return sp.diff(f, a) * sp.diff(g, b) - sp.diff(f, b) * sp.diff(g, a)


def run_checks() -> dict:
    # The exact coefficient convolution in equation (6).
    a, b = sp.symbols("a b", integer=True)
    fs = [1 + v, 2 - v**2, v**3, 1 + v**2]
    gs = [2 - v, v + v**2, 1 - v**3, 3 * v]
    f = sum(fs[i] * u**i for i in range(4))
    g = sum(gs[j] * u**j for j in range(4))
    C = a * f * sp.diff(g, v) - b * sp.diff(f, v) * g + u * jac(f, g, u, v)
    for n in range(7):
        expected = sum(
            (a + i) * fs[i] * sp.diff(gs[j], v)
            - (b + j) * sp.diff(fs[i], v) * gs[j]
            for i in range(4) for j in range(4) if i + j == n
        )
        zero(sp.expand(C).coeff(u, n) - expected, f"convolution n={n}")
    valuation_pairs = [(a0, b0) for a0 in (-4, -1, 0, 3) for b0 in (-3, 0, 2)]
    for a0, b0 in valuation_pairs:
        zero(jac(u**a0 * f, u**b0 * g, u, v)
             - u**(a0 + b0 - 1) * C.subs({a: a0, b: b0}),
             f"source Jacobian a={a0},b={b0}")

    normal_forms = 0
    for m in range(1, 5):
        for e in range(1, 5):
            coeffs = {r: sp.Rational(r + 7, 3) for r in range(-3, m + e) if r != m}
            phi = sum(cr * u**r for r, cr in coeffs.items())
            X, Y = u**(-m), phi + u**(m + e) * v
            P, Q = -sp.Rational(m, e) * u**e, v
            A = u**e * v + sum(sp.Rational(r, r - m) * cr * u**(r - m)
                                    for r, cr in coeffs.items())
            B = P * Q + X * Y - A
            zero(jac(X, Y, u, v) + m * u**(e - 1), "normal-form volume")
            zero(jac(P, Q, u, v) - jac(X, Y, u, v), "target volume")
            for z in (u, v):
                zero(sp.diff(A, z) - Q * sp.diff(P, z) - X * sp.diff(Y, z), "Theta1")
                zero(sp.diff(B, z) - P * sp.diff(Q, z) - Y * sp.diff(X, z), "Theta2")
            zero(sp.expand(X * sp.diff(Y, u)).coeff(u, -1), "zero residue")
            zero(sp.expand(X * sp.diff(Y + u**m, u)).coeff(u, -1) - m,
                 "resonant residue")
            normal_forms += 1

    endpoint_cases = []
    for e in (1, 2, 3, 4, 7):
        for k in (1, 2, 5):
            c = sp.Rational(3, 2)
            p, H = u**e * (u - 1), (e + 1) * u - e
            X, Y = 1/u, c * u**(-k) - u**2 * sp.diff(p, u) * v
            zero(jac(X, Y, u, v) - sp.diff(p, u), "global-control volume")
            f0, g0 = sp.Integer(1), sp.expand(u**k * Y)
            bracket = -f0 * sp.diff(g0, v) + k * sp.diff(f0, v) * g0 + u * jac(f0, g0, u, v)
            zero(bracket - u**(e + k + 1) * H, "full cancellation order")
            h = e + 1 - e * x
            P, Q = (1-x)/x**(e+1), x**(e+2) * (c*x**k-y) / h
            zero(jac(P, Q, x, y) - 1, "Jacobian one")
            zero(P.subs({x: X, y: Y}, simultaneous=True) - p, "P coordinate adapter")
            zero(Q.subs({x: X, y: Y}, simultaneous=True) - v, "Q coordinate adapter")
            K = sp.cancel((p - v*(v+1)**e)/(u-v-1))
            sp.Poly(K, u, v)  # fail if the quotient is not a polynomial
            zero(K.subs({u: 0, v: 0}), "retained endpoint")
            zero(sp.diff(K, v).subs({u: 0, v: 0}) - 1, "retained smooth germ")
            zero(sp.diff(v*(v+1)**e, v).subs(v, 0)-1, "target transverse node")
            A = c * sp.Rational(k, k+1) * u**(-k-1) - u*sp.diff(p, u)*v
            B = p*v + c/sp.Integer(k+1)*u**(-k-1)
            for z in (u, v):
                zero(sp.diff(A, z)-v*sp.diff(p, z)-X*sp.diff(Y, z), "control Theta1")
                zero(sp.diff(B, z)-p*sp.diff(v, z)-Y*sp.diff(X, z), "control Theta2")
            zero(A-X*Y+c/sp.Integer(k+1)*X**(k+1), "polynomial Theta1 adapter")
            endpoint_cases.append({"e": e, "k": k, "field_degree": e+1,
                                   "cancellation_order": e+k+1})

    Pc = x**2*y**2-y
    Qc = x+x**2*Pc
    Jc = sp.factor(jac(Pc, Qc, x, y))
    zero(Jc-(1-2*x**2*y)*(1+2*x*Pc), "Pc Qc corrected sign")
    zero(Jc.subs(y, x**(-2))+1, "Pc Qc on retained curve")

    # Universal algebraic divisibility used by Theorem 4, not a degree search.
    A, B = sp.Function('A')(x,y), sp.Function('B')(x,y)
    expected = y*(sp.diff(A,x)*B-A*sp.diff(B,x)) + y**2*jac(A,B,x,y)
    zero(jac(y*A,y*B,x,y)-expected, "polynomial-source divisibility")

    return {
        "status": "PASS",
        "base_ref": BASE_REF,
        "review_status": "AUTHOR-REPLAY; independent review pending",
        "python": platform.python_version(), "sympy": sp.__version__,
        "coefficient_rows": 7, "valuation_pairs": len(valuation_pairs),
        "normal_forms": normal_forms, "endpoint_cases": endpoint_cases,
        "checked": ["Jacobian expansion", "coefficient convolution", "exact local primitives",
                    "resonant residue", "full localized node family identities",
                    "retained endpoint", "Pc Qc sign", "polynomial divisibility identity"],
        "not_certified": ["geometric boundary-image theorem by CAS", "fresh independent review",
                          "full repository gate", "uniform polynomial source realization", "JC2"]
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path, help="Write a JSON execution receipt")
    args = parser.parse_args()
    result = run_checks()
    here = Path(__file__).resolve().parent
    result['sha256'] = {}
    for name in ('check_boundary_cancellation.py', 'boundary-cancellation-and-endpoint.md'):
        path = here / name
        if path.exists():
            result['sha256'][name] = hashlib.sha256(path.read_bytes()).hexdigest()
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(f"PASS: {result['coefficient_rows']} coefficient rows; {result['valuation_pairs']} valuation pairs; "
          f"{result['normal_forms']} normal forms; {len(result['endpoint_cases'])} localized node cases.")
    print("Author exact replay only; independent review and full repository gate not certified.")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
