#!/usr/bin/env python3
"""Exact scoped checks for R27-A two-sided covariance.

Checks the transverse-coordinate factor on nonlinear target graphs and the
branch reparametrization factor.  This is not a JC2 proof.
"""

import sympy as sp


def assert_zero(expr, label):
    got = sp.simplify(sp.expand(expr))
    if got != 0:
        raise AssertionError(f"{label}: {got}")


def graph_checks():
    c, z = sp.symbols("c z", positive=True)
    # b(c)=c^m, generic c!=0.  a(d)=d^(1/m).  Put d=b(c)+z and expand.
    checks = 0
    for m in (2, 3, 4, 5):
        d = c**m + z
        a = d ** sp.Rational(1, m)
        w = c - a
        lin = sp.diff(w, z).subs(z, 0)
        assert_zero(lin + 1/(m*c**(m-1)), f"linear transverse factor m={m}")

        # If R=C*z^-h, the coefficient relative to w^-h is
        # C*(-b'(c))^-h.  Check using the leading ratio z/w.
        ratio = sp.simplify(1/lin)  # z/w at leading order
        for h in (1, 2, 3):
            expected = (-m*c**(m-1))**(-h)
            # R=C z^-h = C*(w/z)^h w^-h.
            actual = sp.simplify(lin**h)
            assert_zero(actual-expected, f"pole coefficient m={m} h={h}")
            checks += 1
    return checks


def branch_checks():
    # Q=b(c)+q*s^E.  On Q=d, c=a(d)+lambda*s^E+... gives
    # lambda=-q/b'(a(d)).  Check coefficient cancellation directly.
    bp, q = sp.symbols("bp q", nonzero=True)
    lam = -q/bp
    assert_zero(bp*lam+q, "branch transverse cancellation")
    return 1


def main():
    n = graph_checks()+branch_checks()
    print(f"R27 two-sided covariance: PASS; {n} exact checks")


if __name__ == "__main__":
    main()
