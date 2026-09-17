#!/usr/bin/env python3
"""Native and independent coefficient checks for note 05, not a universal solver.

The unbounded proof is in the note and remains AUTHOR-PROOF.  This checker
calibrates its formulas and exceptional strata against direct differentiation
and a separate integer-binomial implementation of the eliminant.
"""
import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import json
from math import comb, gcd
from pathlib import Path
import platform
import time
import sympy as S

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parents[1]
U2 = REPO / "research/general-pq-carry-20260911/r15/u2-arbitrary-degree-fibre/continuation/02-arbitrary-mixed-subring-classification.md"
x, y, t, c, C = S.symbols("x y t c C")
counts = Counter()


def check(label, assertion):
    if not bool(assertion):
        raise AssertionError(label)
    counts[label] += 1


def zero(expr):
    return S.cancel(S.expand(expr)) == 0


def jac(P, Q):
    return S.diff(P, x) * S.diff(Q, y) - S.diff(P, y) * S.diff(Q, x)


def linear_power(slope, intercept, degree, shift=0):
    return {k + shift: comb(degree, k) * slope**k * intercept**(degree-k)
            for k in range(degree+1)}


def eval_coefficients(poly, value):
    return sum(coefficient * value**k for k, coefficient in poly.items())


def eliminant_strata():
    strata = Counter()
    for a in range(2, 7):
        for b in range(2, 7):
            for d in range(1, b+1):
                for i in range(1, a+1):
                    for j in range(1, b+1):
                        if (i, j) == (a, b):
                            continue
                        N, M = d*(a-1)+b, d*(i-1)+j
                        g = gcd(N, M)
                        n, m = N//g, M//g
                        delta = (a-1)*j-b*(i-1)
                        check("reduced_integer_exponents", 1 <= M < N and delta % g == 0 and gcd(n, m) == 1)
                        h, D = delta//g, a*j-b*i
                        check("compatibility_exponent_identity", h == (a-1)*m-(i-1)*n)
                        if not D:
                            strata["D_zero_retained"] += 1
                            continue
                        # Construct coefficients without SymPy's expansion.
                        L = linear_power(i*d, -j, m, max(h, 0))
                        R = linear_power(-a*d, b, n, max(-h, 0))
                        t1, t2 = Fraction(j, i*d), Fraction(b, a*d)
                        check("forbidden_nonzero_roots_excluded", t1 != t2 and
                              eval_coefficients(L, t1) == 0 and eval_coefficients(R, t1) != 0 and
                              eval_coefficients(L, t2) != 0 and eval_coefficients(R, t2) == 0)
                        degree = max(max(L), max(R))
                        # Exact criterion for F=C*L-R to be a constant at a
                        # nonzero complex C: every nonconstant coefficient
                        # must vanish. Rational coefficients force C rational.
                        pivot = next(k for k in sorted(L) if k and L[k])
                        candidate = Fraction(R.get(pivot, 0), L[pivot])
                        constant = candidate != 0 and all(candidate*L.get(k, 0) == R.get(k, 0)
                                                        for k in range(1, degree+1))
                        exceptional = d == b and 2*i == a and j == b
                        check("complete_constant_eliminant_classification", constant == exceptional)
                        if constant:
                            check("exception_parameter_exact", candidate == 2*a*b and n == 2 and m == h == 1
                                  and D == a*b//2 and candidate/D == 4)
                            check("exception_is_nonzero_constant", candidate*L.get(0, 0)-R.get(0, 0) == -b*b)
                            strata["repeated_factor_exception"] += 1
                        elif h < 0:
                            check("negative_h_nonzero_constant_and_degree", L[0] != 0 and R.get(0, 0) == 0
                                  and max(R) == n-h > max(L))
                            strata["h_negative"] += 1
                        elif h == 0:
                            C0 = Fraction(b**n, (-j)**m)
                            derivative = C0*L.get(1, 0)-R.get(1, 0)
                            check("zero_h_simple_zero", b*m == j*n and a != i and n >= 2 and
                                  derivative == n*d*b**(n-1)*(a-i) and derivative != 0)
                            strata["h_zero"] += 1
                        else:
                            check("positive_h_nonzero_constant", L.get(0, 0) == 0 and R[0] == b**n)
                            strata["h_positive"] += 1
    return dict(strata)


def native_oracle():
    # No sparse-system generator is imported: all derivatives are taken in
    # the native source ring. Compare reduced compatibility independently.
    for a, b in [(2, 2), (2, 4), (3, 4), (4, 3), (4, 6), (6, 6)]:
        for d in sorted({1, b, max(1, b-1)}):
            for i, j in sorted({(1, 1), (a, 1), (1, b), (a-1, b), (a//2, b), (a, b-1)}):
                P = x+y**d+x**a*y**b+c*x**i*y**j
                X, Y = x**(a-1)*y**b, x**(i-1)*y**j
                check("native_logarithmic_gradient_x", zero(S.diff(P, x)-(1+a*X+c*i*Y)))
                check("native_logarithmic_gradient_y", zero(y*S.diff(P, y)-x*(d*y**d/x+b*X+c*j*Y)))
                D = a*j-b*i
                N, M = d*(a-1)+b, d*(i-1)+j
                if not D:
                    native = S.diff(P, x).subs(x, S.Rational(a*d, b)*y**d)
                    expected = 1+a*S.Rational(a*d, b)**(a-1)*y**N+c*i*S.Rational(a*d, b)**(i-1)*y**M
                    check("D_zero_native_polynomial", zero(native-expected))
                    check("D_zero_logarithmic_identity", zero(b*x*S.diff(P, x)-a*y*S.diff(P, y)-(b*x-a*d*y**d)))
                    continue
                XX, YY = (i*d*t-j)/D, (b-a*d*t)/(c*D)
                check("native_solved_gradient_pair", zero(1+a*XX+c*i*YY) and zero(d*t+b*XX+c*j*YY))
                g = gcd(N, M)
                n, m = N//g, M//g
                h = ((a-1)*j-b*(i-1))//g
                # These are the monomials obtained from the native substitution.
                check("native_torus_substitution_X", zero(X.subs(x, y**d/t)-y**N/t**(a-1)))
                check("native_torus_substitution_Y", zero(Y.subs(x, y**d/t)-y**M/t**(i-1)))
                A, B = t**(a-1)*XX, t**(i-1)*YY
                F = c**n*D**(n-m)*t**h*(i*d*t-j)**m-(b-a*d*t)**n
                # Avoid a gratuitous high-degree expansion: cancel factors first.
                check("reduced_compatibility_exact", S.factor((A**m-B**n)*c**n*D**n/t**((i-1)*n)-F) == 0)
                if n <= 12:
                    scaled = S.Poly(S.expand(t**max(-h, 0)*F.subs(c**n, C/D**(n-m))), t)
                    L = linear_power(i*d, -j, m, max(h, 0))
                    R = linear_power(-a*d, b, n, max(-h, 0))
                    check("binomial_implementation_independent", all(zero(scaled.nth(k)-(C*L.get(k, 0)-R.get(k, 0)))
                          for k in range(max(max(L), max(R))+1)))


def exceptional_and_axis_controls():
    for a in [2, 4, 6, 8]:
        for b in [2, 3, 6]:
            for sign in [-1, 1]:
                L = x**(a//2)+sign
                P = x+y**b*L**2
                check("exception_native_reconstruction", zero(P-(x+y**b+x**a*y**b+2*sign*x**(a//2)*y**b)))
                check("exception_noncritical_y_axis", S.diff(P, x).subs(y, 0) == 1)
                check("exception_noncritical_factor", S.rem(S.diff(P, x)-1, L, x) == 0 and
                      zero(S.diff(P, y)-b*y**(b-1)*L**2))
                check("U2_actual_constant_source_line", S.rem(P-x, L, x) == 0 and S.degree(P, y) == b and
                      L.subs(x, 0) != 0)
    for a, b in [(2, 2), (2, 3), (4, 6), (5, 3)]:
        for G in [y, y**2, y**3+2*y+5, y**4-y**2]:
            P = x+G+x**a*y**b
            GP = S.diff(G, y)
            X = S.Rational(a, b)*y*GP
            equation = y**(a+b-1)*GP**(a-1)+S.Rational(b**(a-1), a**a)
            px = S.expand(S.diff(P, x).subs(x, X))
            py = S.expand(S.diff(P, y).subs(x, X))
            check("axis_native_derivatives_divisible", S.rem(px, equation, y) == 0 and S.rem(py, equation, y) == 0)
            check("axis_admissible_nonzero_roots", equation.subs(y, 0) != 0 and S.degree(equation, y) > 0 and
                  S.degree(S.gcd(equation, GP), y) == 0)
        for d in [2, b]:
            P = x+y**d+x**a*y**b+c*x**2
            check("pure_x_critical_stratum", S.diff(P, y).subs(y, 0) == 0 and zero(S.diff(P, x).subs(y, 0)-(1+2*c*x)))
        # Normalize a deliberately nonunit coefficient family without taking
        # approximate roots: choose rho, alpha and beta satisfying the relation.
        for d in [1, b]:
            N = d*(a-1)+b
            rho, alpha, beta = S.Integer(2), S.Integer(2)**N, S.Integer(2)**N
            tau, sigma = beta*rho**d, rho**d
            P = x**a*y**b+alpha*x+beta*y**d+3*x*y
            normalized = S.Poly(S.expand(P.subs({x:sigma*x, y:rho*y}, simultaneous=True)/tau), x, y)
            check("legal_scalar_normalization", normalized.coeff_monomial(x**a*y**b) == 1 and
                  normalized.coeff_monomial(x) == 1 and normalized.coeff_monomial(y**d) == 1)
    # Boundary controls: omitted northeast hypothesis cannot be discarded.
    check("triangular_automorphism_control", jac(x+y**4, y+(x+y**4)**3) == 1)
    check("nonlinear_repeated_control_not_a_critical_point", S.groebner([S.diff(x+y**2*(x+1)**2, z) for z in (x, y)], x, y).is_zero_dimensional is False)
    check("exception_gradient_unit_ideal", list(S.groebner([S.diff(x+y**2*(x+1)**2, z) for z in (x, y)], x, y)) == [1])


def reduced_lift_control():
    # False shortcut: unreduced compatibility introduces a roots-of-unity
    # component that has no solution even over C.
    N, M, A, B = 6, 4, S.Integer(1), S.Integer(-1)
    g = gcd(N, M)
    check("unreduced_false_positive_rejected", A**M == B**N and A**(M//g) != B**(N//g))
    check("native_unreduced_ideal_empty", list(S.groebner([y**N-A, y**M-B], y)) == [1])
    for n in range(2, 10):
        for m in range(1, n):
            if gcd(n, m) != 1:
                continue
            e, f, one = S.gcdex(S.Integer(n), S.Integer(m))
            check("bezout_lift_exponents", one == 1 and e*n+f*m == 1 and
                  e*n == 1-f*m and f*m == 1-e*n)
            A, B = S.Integer(3)**n, S.Integer(3)**m
            Z = A**e*B**f
            check("bezout_lift_exact", Z**n == A and Z**m == B)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    started = time.monotonic()
    strata = eliminant_strata()
    native_oracle()
    exceptional_and_axis_controls()
    reduced_lift_control()
    inputs = [Path(__file__), ROOT/"05-three-lower-term-theorem.md", U2]
    report = {"status":"PASS", "terminal_verdict":"OPEN", "evidence_status":"AUTHOR-PROOF; independent mathematical review pending",
              "scope":"Exact calibrations of arbitrary-exponent sparse-component proof, not full RNS",
              "python":platform.python_version(), "sympy":S.__version__, "wall_seconds":round(time.monotonic()-started, 3),
              "assertions_total":sum(counts.values()), "assertions":dict(counts), "eliminant_strata":strata,
              "inputs_sha256":{str(p.relative_to(REPO)):hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs}}
    if args.output:
        args.output.write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
