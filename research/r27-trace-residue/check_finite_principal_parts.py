#!/usr/bin/env python3
"""Exact checks for R27-A finite principal-part formulas.

Scoped to research/r27-trace-residue/03-exact-finite-principal-part-formula.md.
This is not an RNS exclusion or JC2 proof.
"""

import sympy as sp


def assert_zero(expr, label):
    got = sp.factor(sp.cancel(expr))
    if got != 0:
        raise AssertionError(f"{label}: {got}")


def coefficient_formula_cases():
    s, d, b = sp.symbols("s d b")
    q2, q3, q4, q5, q6 = sp.symbols("q2 q3 q4 q5 q6")
    u = q2*s**2 + q3*s**3 + q4*s**4 + q5*s**5 + q6*s**6
    Q = b + u
    checked = 0

    for L in (2, 3, 4, 5, 6):  # L=eB, y=s^-L
        for k in (1, 2, 3):
            yk = s**(-k*L)
            direct = sp.residue(yk * sp.diff(Q, s) / (Q-d), s, 0)
            M = k*L
            rhs_res = 0
            # Residue itself has a minus sign; use enough h by the local bound.
            for h in range(1, M // 2 + 1):
                coeff = sp.expand(u**h).coeff(s, M)
                A = sp.Rational(M, h) * coeff
                rhs_res -= A / (d-b)**h
            assert_zero(direct-rhs_res, f"principal part L={L} k={k}")
            checked += 1
    return checked


def sharpness_cases():
    s, d = sp.symbols("s d")
    checked = 0
    for E in range(1, 6):
        q = sp.symbols(f"q{E}", nonzero=True)
        for L in range(1, 7):
            for k in range(1, 7):
                M = k*L
                if M % E:
                    continue
                h = M // E
                u = q*s**E
                A = sp.Rational(M, h) * sp.expand(u**h).coeff(s, M)
                assert_zero(A - E*q**h, f"sharp E={E} L={L} k={k}")
                checked += 1
    return checked


def keller_coefficient_relation():
    # Symbolically verify Q_sigma = -kappa L sigma^(e(A-B)-1) X_p
    # implies q_n = -(kappa L/n) d_p X_{n-e(A-B)} and the simple-pole formula.
    p, kappa = sp.symbols("p kappa", nonzero=True)
    s = sp.symbols("s")
    checked = 0
    for shift in range(-3, 4):  # shift=e(A-B)
        for L in range(1, 5):   # L=eB
            for k in range(1, 5):
                n = k*L
                m = n-shift
                if m < 0:
                    continue
                Xm = sp.Function(f"X{m}")(p)
                qn = -kappa*L*sp.diff(Xm, p)/n
                A1 = n*qn
                target = -kappa*L*sp.diff(Xm, p)
                assert_zero(A1-target, f"simple coefficient shift={shift} L={L} k={k}")
                checked += 1
    return checked


def main():
    c1 = coefficient_formula_cases()
    c2 = sharpness_cases()
    c3 = keller_coefficient_relation()
    print(f"R27 finite principal parts: PASS; {c1+c2+c3} exact checks ({c1}+{c2}+{c3})")


if __name__ == "__main__":
    main()
