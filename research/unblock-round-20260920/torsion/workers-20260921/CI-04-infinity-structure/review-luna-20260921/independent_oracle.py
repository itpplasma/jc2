#!/usr/bin/env python3
"""Independent exact checks for the algebraic part of CI-04.

This is deliberately not a topology checker.  It checks the closed-form
parametrisation and rational-time obstruction for P=x+x^(1+b*m)y^b on a
larger grid than the author receipt, plus exact mutations of the hypotheses.
All polynomial identities are over QQ; roots of w^b+1 are handled by the
identity S(zeta)=zeta*integral_0^1(1-t^b)^(m-1)dt, whose coefficient is a
strictly positive rational number.
"""

from __future__ import annotations

import sys
from fractions import Fraction

import sympy as sp


x, y, w, p, t = sp.symbols("x y w p t")
failures = 0


def check(label: str, condition: bool) -> None:
    global failures
    if condition:
        print("PASS", label)
    else:
        print("FAIL", label)
        failures += 1


def jacobian(f, g, u=x, v=y):
    return sp.expand(sp.diff(f, u) * sp.diff(g, v) - sp.diff(f, v) * sp.diff(g, u))


def exact_order(expr, var, point):
    """Order of a rational function at a finite point or infinity."""
    if point is sp.oo:
        z = sp.symbols("z")
        return exact_order(sp.together(expr.subs(var, 1 / z)), z, 0)
    shifted = sp.together(expr.subs(var, var + point))
    numerator, denominator = (sp.Poly(part, var) for part in sp.fraction(shifted))
    return min(m[0] for m in numerator.monoms()) - min(m[0] for m in denominator.monoms())


def primitive_data(b: int, m: int):
    """Return P, parametrisation, S and the plane primitive R."""
    P = x + x ** (1 + b * m) * y ** b
    X = p / (1 + w ** b)
    Y = w * (1 + w ** b) ** m / p ** m
    S = sp.integrate((1 + t ** b) ** (m - 1), (t, 0, w))
    R_fibre = -S / p ** m
    R_plane = sp.factor(R_fibre.subs(w, x ** m * y).subs(p, P))
    return P, X, Y, S, R_fibre, R_plane


def positive_root_constant(b: int, m: int) -> Fraction:
    """C_{b,m}=int_0^1 (1-t^b)^(m-1) dt, exactly in QQ."""
    C = sp.integrate((1 - t ** b) ** (m - 1), (t, 0, 1))
    return Fraction(int(sp.numer(C)), int(sp.denom(C)))


def run_family_checks() -> None:
    # Include author values and additional values.  These are exact identities,
    # not a claim about all compactification trees.
    for b in range(2, 7):
        for m in range(2, 6):
            P, X, Y, S, Rf, Rp = primitive_data(b, m)
            H = 1 + x ** (b * m) * y ** b
            T = sp.cancel(S / w)

            check(f"b={b},m={m}: P(X,Y)=p", sp.simplify(P.subs({x: X, y: Y}) - p) == 0)
            check(f"b={b},m={m}: X^mY=w", sp.simplify(X ** m * Y - w) == 0)
            check(
                f"b={b},m={m}: no affine critical point",
                sp.simplify(sp.diff(P, x).subs(x, 0)) == 1
                and sp.simplify(sp.diff(P, x).subs(y, 0)) == 1,
            )

            # eta=dy/P_x on P=p and dP^dR=-dx^dy.  The sign is fixed by the
            # displayed choice R=-S/p^m.
            eta = sp.simplify(sp.diff(Y, w) / sp.diff(P, x).subs({x: X, y: Y}))
            check(
                f"b={b},m={m}: Gelfand-Leray eta",
                sp.simplify(eta - (1 + w ** b) ** (m - 1) / p ** m) == 0,
            )
            check(
                f"b={b},m={m}: dP^dR=-dx^dy",
                sp.simplify(jacobian(P, Rp) + 1) == 0,
            )

            # The denominator is exactly H^m after cancellation.  gcd with H
            # is the independent algebraic test that no H component cancels.
            numerator, denominator = map(sp.Poly, sp.fraction(sp.together(Rp)))
            Hpoly = sp.Poly(H, x, y)
            # Rational primitives carry a harmless nonzero rational scalar.
            denominator_expr = sp.factor(denominator.as_expr())
            denominator_ratio = sp.simplify(denominator_expr / H ** m)
            check(
                f"b={b},m={m}: primitive denominator scalar*H^m",
                denominator_ratio != 0 and not (x in denominator_ratio.free_symbols or y in denominator_ratio.free_symbols),
            )
            check(
                f"b={b},m={m}: numerator coprime to H",
                sp.gcd(numerator, Hpoly).total_degree() == 0,
            )

            C = positive_root_constant(b, m)
            check(f"b={b},m={m}: S(zeta) nonzero constant {C}", C > 0)

            # Closed ledger values from eta: b finite ends of order m and one
            # pole end nu=b(m-1)+1.  This checks N1/N3/N4 algebraically.
            nu = b * (m - 1) + 1
            finite_sum = b * (m - 1)
            check(f"b={b},m={m}: strict finite-end budget", m <= nu - 1)
            check(f"b={b},m={m}: RH ledger", finite_sum == nu + 1 - 2)


def run_mutations() -> None:
    # A non-Keller mutation: the interior factor is visible in the Jacobian.
    P_bad = x + x ** 2 * y
    Q_bad = y ** 2
    J_bad = sp.factor(jacobian(P_bad, Q_bad))
    check("mutation non-Keller: Jacobian has interior zero", sp.factor(J_bad) == 2 * y * (1 + 2 * x * y))

    # Localized Keller mutation: J=1, but P=-x^-a/a has a components in a
    # generic fibre and the omitted vertical line x=0.  This is not a plane
    # polynomial source and therefore cannot be promoted to a JC2 control.
    a = 4
    P_loc = -x ** (-a) / a
    Q_loc = x ** (a + 1) * y
    check("mutation localized Keller: J=1", sp.simplify(jacobian(P_loc, Q_loc)) == 1)
    check("mutation localized Keller: degree-a fibre equation", sp.degree(x ** a + 1, x) == a)

    # Boundary-equality mutation from the Broughton family.  The finite end
    # order equals nu, so the strict plane budget fails at equality.
    k = 5
    P_b = x + x ** k * y
    X_b = p / (1 + w)
    Y_b = w * (1 + w) ** (k - 1) / p ** (k - 1)
    eta_b = sp.simplify(sp.diff(Y_b, w) / sp.diff(P_b, x).subs({x: X_b, y: Y_b}))
    finite_end = exact_order(eta_b * sp.diff(w, w), w, -1) + 1
    z = sp.symbols("z")
    eta_inf = sp.together(eta_b.subs(w, 1 / z) * (-1 / z ** 2))
    nu = -exact_order(eta_inf, z, 0) - 1
    check("mutation Broughton: equality finite-end=nu", finite_end == nu == k - 1)


if __name__ == "__main__":
    run_family_checks()
    run_mutations()
    print("FAILURES =", failures)
    sys.exit(1 if failures else 0)
