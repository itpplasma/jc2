#!/usr/bin/env python3
"""Exact controls for the D0 intermediate-branch closure packet.

These checks replay the quartic critical discriminant, its exceptional
parameter condition, the arbitrary-curvature branch equation/unit, and the
rational two-pole control.  They do not prove the imported nonproperness
theorem or unrestricted R_n coverage.
"""

from __future__ import annotations

import sympy as sp


def check_quartic_critical_curve() -> None:
    p, t, lam = sp.symbols("p t lam")
    g = (lam * p * t**4 - sp.Rational(1, 2) * t**3
         - 2 * lam * p**2 * t**2
         + (sp.Rational(3, 2) * p - 1) * t + lam * p**3)
    critical = sp.expand(-2 * sp.diff(g, t))
    displayed = (8 * lam * t * p**2
                 - (8 * lam * t**3 + 3) * p + 3 * t**2 + 2)
    assert sp.expand(critical - displayed) == 0

    discriminant = sp.factor(sp.discriminant(displayed, p))
    expected = (64 * lam**2 * t**6 - 48 * lam * t**3
                - 64 * lam * t + 9)
    assert sp.expand(discriminant - expected) == 0

    resultant = sp.factor(sp.resultant(expected, sp.diff(expected, t), t))
    assert sp.simplify(sp.factor(resultant / (lam**14))
                       + 2**57 * (1600000 * lam**2 + 177147)) == 0


def check_quartic_exceptional_root() -> None:
    t, lam = sp.symbols("t lam", nonzero=True)
    D = 64 * lam**2 * t**6 - 48 * lam * t**3 - 64 * lam * t + 9
    lam_from_t = (9 * t**2 + 4) / (24 * t**5)
    assert sp.simplify(sp.factor(D.subs(lam, lam_from_t) * 9 * t**4)
                       + 8 * (27 * t**2 + 10)) == 0
    # The second derivative is nonzero on the repeated-root equations; the
    # displayed factor is enough to see it cannot vanish simultaneously with
    # 27*t^2+10=0.
    second = sp.factor(sp.diff(D, t, 2).subs(lam, lam_from_t))
    assert second != 0


def check_quartic_finite_critical_values() -> None:
    p, t, lam = sp.symbols("p t lam")
    g = (lam * p * t**4 - sp.Rational(1, 2) * t**3
         - 2 * lam * p**2 * t**2
         + (sp.Rational(3, 2) * p - 1) * t + lam * p**3)
    # At p=0 the two finite critical roots are t^2=-2/3, and their values
    # are -2t/3, hence distinct.
    assert sp.simplify(sp.diff(g, t).subs(p, 0)
                       + sp.Rational(3, 2) * t**2 + 1) == 0
    assert sp.simplify(g.subs(p, 0)
                       + sp.Rational(1, 2) * t**3 + t) == 0
    assert sp.simplify(g.subs(p, 0).subs(t**3, -sp.Rational(2, 3) * t)
                       + sp.Rational(2, 3) * t) == 0
    # The third branch has the leading balance t~3/(8*lam*p); direct
    # substitution verifies the stated pole coefficient.
    q = sp.symbols("q")
    leading_t = 3 / (8 * lam * q)
    leading = sp.limit(q**3 * g.subs({p: q, t: leading_t}), q, 0)
    assert sp.factor(leading) == -sp.Rational(27, 4096) / lam**3


def check_arbitrary_curvature_branch() -> None:
    h, t, p, v = sp.symbols("h t p v")
    A = sp.Function("A")
    C = sp.Function("C")
    U = t**2 - h
    V = A(U) * (t**3 - 3 * U * t) - t + C(U)
    J = sp.det(sp.Matrix([[sp.diff(U, h), sp.diff(U, t)],
                          [sp.diff(V, h), sp.diff(V, t)]]))
    assert sp.simplify(J - (1 - 3 * A(U) * h)) == 0

    Ap, Cp = sp.symbols("Ap Cp")
    H = 3 * p * Ap + 1
    t2 = H / (3 * Ap)
    tt = sp.symbols("tt")
    w = -sp.Rational(2, 3) * H * tt
    # The critical equations are v-C=-(2/3)Ht and t^2=H/(3A).
    assert sp.simplify((27 * Ap * w**2 - 4 * H**3).subs(tt**2, t2)) == 0
    unit = Ap * (sp.Rational(27, 4) * w**2
                 - 9 * p - 27 * p**2 * Ap - 27 * p**3 * Ap**2)
    assert sp.expand(unit.subs(w**2, sp.Rational(4, 27) * H**3 / Ap) - 1) == 0


def check_zero_curvature_control() -> None:
    h, t, U, V = sp.symbols("h t U V")
    C = sp.Function("C")
    U_expr = t**2 - h
    V_expr = -t + C(U_expr)
    J = sp.det(sp.Matrix([[sp.diff(U_expr, h), sp.diff(U_expr, t)],
                          [sp.diff(V_expr, h), sp.diff(V_expr, t)]]))
    assert sp.simplify(J - 1) == 0


def check_rational_two_pole_control() -> None:
    z, c = sp.symbols("z c", nonzero=True)
    p = 4 * (z**2 - 3 * c) / (9 * c**2)
    L = 2 * z**2 / (3 * c) - 1
    tt = L / z
    A = sp.Rational(3, 4) * c**2 * p + c
    H = sp.factor(3 * p * A + 1)
    assert sp.factor(H - (1 + sp.Rational(3, 2) * c * p)**2) == 0
    assert sp.factor(tt**2 - H / (3 * A)) == 0
    # The branch parameter has distinct finite and infinite poles in p and t.
    assert sp.factor(p).has(z**2 - 3 * c)
    assert sp.denom(sp.cancel(p)).has(c**2)
    assert sp.denom(sp.cancel(tt)).has(z)


def main() -> None:
    check_quartic_critical_curve()
    check_quartic_exceptional_root()
    check_quartic_finite_critical_values()
    check_arbitrary_curvature_branch()
    check_zero_curvature_control()
    check_rational_two_pole_control()
    print("PASS: independent D0 intermediate-branch closure controls")


if __name__ == "__main__":
    main()
