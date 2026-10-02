#!/usr/bin/env python3
"""Exact identity checks for quartic-remainder-20261002.md, not a proof audit."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from math import gcd
from pathlib import Path

import sympy as s


def run() -> dict[str, object]:
    counts: Counter[str] = Counter()

    def check(condition: bool, name: str, group: str) -> None:
        if not condition:
            raise AssertionError(name)
        counts[group] += 1

    def zero(expr: s.Expr, name: str) -> None:
        check(s.cancel(s.expand(expr)) == 0, name, "symbolic_identities")

    w, A, B, a, beta, kappa, C0 = s.symbols("w A B a beta kappa C0")
    wx, wy, Ax, Ay, Bx, By = s.symbols("wx wy Ax Ay Bx By")
    variables = (w, A, B)
    xjets, yjets = (wx, Ax, Bx), (wy, Ay, By)

    def dx(f: s.Expr) -> s.Expr:
        return sum(s.diff(f, z) * t for z, t in zip(variables, xjets))

    def dy(f: s.Expr) -> s.Expr:
        return sum(s.diff(f, z) * t for z, t in zip(variables, yjets))

    def bracket(f: s.Expr, g: s.Expr) -> s.Expr:
        return s.expand(dx(f) * dy(g) - dy(f) * dx(g))

    P = w**2 + A
    Q = beta * w**3 + s.Rational(3, 2) * beta * w * A + B
    theta = 8 * w * B - 3 * beta * A**2 - 8 * a
    zero(theta - (beta*w**4 - 6*beta*P*w**2 + 8*Q*w - 3*beta*P**2 - 8*a),
         "quartic expression on the same source")
    zero(bracket(P, Q) - bracket(w, theta)/4 - bracket(A, B),
         "universal Jacobian identity")
    zero(bracket(B, theta) - 8*B*bracket(B, w) + 6*beta*A*bracket(B, A),
         "constant-remainder divisibility identity")
    zero(bracket(B*w, B) - B*bracket(w, B), "product used after B divides A")

    evalues = (kappa*w+C0, 2*kappa*A-2*w*C0,
               3*kappa*B-s.Rational(3, 2)*beta*A*C0)

    def euler(f: s.Expr) -> s.Expr:
        return sum(s.diff(f, z) * v for z, v in zip(variables, evalues))

    zero(euler(P)-2*kappa*P, "Euler equation for complete P")
    zero(euler(Q)-3*kappa*Q, "Euler equation for complete Q")
    zero(euler(theta)-4*kappa*theta-32*a*kappa-8*B*C0,
         "inhomogeneous Euler equation for theta")

    eps, delta = s.symbols("eps delta")
    rho = w + eps
    aa = 2*w*eps + eps**2
    bb = s.Rational(3, 2)*beta*w*eps**2 + beta*eps**3 + a/rho - delta
    exact = -4*beta*w*eps**3 - 3*beta*eps**4 - 8*a*eps/rho - 8*w*delta
    zero(theta.subs({A: aa, B: bb}, simultaneous=True)-exact,
         "complete Laurent remainder, including delta")
    leading_A, leading_M = s.symbols("leading_A leading_M", nonzero=True)
    zero(-4*beta*leading_M*(leading_A/(2*leading_M))**3
         + beta*leading_A**3/(2*leading_M**2), "leading cubic coefficient")
    zero(s.Rational(3, 2)*beta*leading_M*(leading_A/(2*leading_M))**2
         - 3*beta*leading_A**2/(8*leading_M), "leading quadratic coefficient")

    # These corruptions must fail; they are not alternative source hypotheses.
    bad_theta = 7*w*B - 3*beta*A**2 - 8*a
    check(s.expand(bracket(P, Q)-bracket(w, bad_theta)/4-bracket(A, B)) != 0,
          "detect 8 -> 7", "rejected_mutations")
    bad_theta = 8*w*B - 2*beta*A**2 - 8*a
    check(s.expand(bracket(P, Q)-bracket(w, bad_theta)/4-bracket(A, B)) != 0,
          "detect 3 -> 2", "rejected_mutations")
    check(s.expand(bracket(P, Q)-bracket(w, theta)/4+bracket(A, B)) != 0,
          "detect bracket sign reversal", "rejected_mutations")
    check(s.expand(euler(theta)-4*kappa*theta-8*B*C0) != 0,
          "detect omitted constant forcing", "rejected_mutations")
    check(s.cancel(exact-(-4*beta*w*eps**3-3*beta*eps**4-8*a*eps/rho)) != 0,
          "detect omitted complete gap", "rejected_mutations")

    x, y = s.symbols("x y")

    def jac(f: s.Expr, g: s.Expr) -> s.Expr:
        return s.expand(s.diff(f, x)*s.diff(g, y)-s.diff(f, y)*s.diff(g, x))

    autos = [(x, y), (x+y**2, y), (x**2+y, (x**2+y)**2+x)]
    for pi, (pp, qq) in enumerate(autos):
        jj = jac(pp, qq)
        check(jj.is_number and jj != 0, f"Keller control {pi}", "keller_controls")
        for wi, ww in enumerate((s.Integer(0), s.Integer(2), x, x*y+1)):
            av = s.expand(pp-ww**2)
            bv = s.expand(qq-2*ww**3-3*ww*av)
            tv = s.expand(8*ww*bv-6*av**2-24)
            check(s.Poly(tv, x, y).total_degree() > 0,
                  f"nonconstant universal quartic {pi},{wi}", "keller_controls")
            check(s.expand(jj-jac(ww, tv)/4-jac(av, bv)) == 0,
                  f"source Jacobian reconstruction {pi},{wi}", "keller_controls")

    # The coefficient and divisibility checks below corroborate universal proofs;
    # their finite ranges are not a theorem cutoff or source realizations.
    for p in range(3, 26):
        for q in range(2, p):
            if gcd(p, q) != 1:
                continue
            D = p+q
            lower = (2*p+2)//3 + (2*q+2)//3
            check(3*lower > 2*D, "strict two-thirds endpoint", "integer_controls")
            for m in range(1, D):
                check(all(p*(m-i)-q*i != 0 for i in range(m+1)),
                      "primitive monomial kernel", "integer_controls")
            for m in range(lower, D):
                check(3*m-2*D >= 1 and 2*m-D >= 1 and m-2 >= 1,
                      "new remainder degrees", "integer_controls")
                check(4*m-4*D < 0 and m-2*D < 0 and 2-D < 0,
                      "every discarded degree is negative", "integer_controls")
                check(3*m-D-2 == D+(3*m-2*D)-2 > 0,
                      "smaller pair is not Keller", "integer_controls")

    # Coprimality is load-bearing in the centralizer/degree argument.
    check(jac(x**4*y**2, x**2*y) == 0,
          "nonprimitive kernel mutation is detected", "rejected_mutations")

    # Compatible leading data is deliberately NOT labelled a Keller source.
    M, atop = x**4*y**3, x**3*y**3
    btop = s.Rational(3, 8)*x**2*y**3
    ttop = -s.Rational(1, 2)*x*y**3
    ctop = -12*x**2*y**2
    zero(btop-3*atop**2/(8*M), "leading-data B relation")
    zero(ttop+atop**3/(2*M**2), "leading-data theta relation")
    zero(ctop+4*jac(M, atop)/M, "leading-data C0 relation")
    for u, v in ((1, 1), (1, 2), (2, 1), (2, 3), (3, 2), (1, 5)):
        Dw, mw = 4*u+3*v, 3*u+3*v
        check(3*mw-2*Dw == u+3*v > 0 and 2*mw-Dw == 2*u+3*v,
              "nonempty leading-data residual", "weighted_controls")
        check(mw-u-v == 2*u+2*v,
              "Euler defect face degree", "weighted_controls")

    return {
        "status": "PASS",
        "counts": dict(sorted(counts.items())),
        "total_checks": sum(counts.values()),
        "scope": "Exact identities, mutations and finite arithmetic controls only.",
        "independent_mathematical_review": "NOT RUN",
        "repository_wide_gate": "NOT RUN",
        "compatible_leading_data": "Not a Keller witness or a full-system solution.",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path,
                        default=Path("quartic-remainder-checks.json"))
    args = parser.parse_args()
    report = run()
    args.output.write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
