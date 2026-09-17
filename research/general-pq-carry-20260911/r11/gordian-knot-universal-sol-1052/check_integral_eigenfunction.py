#!/usr/bin/env python3
"""Exact regression controls for 02-integral-negative-eigenfunction-theorem.md.

Finite checks are only controls for signs/algebra.  The universal theorem is
proved in the note.
"""
from fractions import Fraction
import sympy as sp

u, v, y = sp.symbols("u v y")


def euler(poly, m, n):
    return sp.expand(m*u*sp.diff(poly, u) + n*v*sp.diff(poly, v))


def assert_zero(expr, name):
    if sp.expand(expr) != 0:
        raise AssertionError(f"{name}: {sp.expand(expr)}")


def main():
    checks = 0

    # Negative-weight polynomial search: coefficient comparison on bounded
    # degrees must leave only the zero polynomial.
    m, n = 2, 3
    for lam in (-1, Fraction(-1, 2), -5):
        coeffs = {}
        f = 0
        for i in range(5):
            for j in range(5):
                c = sp.symbols(f"c_{str(lam).replace('/', '_')}_{i}_{j}")
                coeffs[(i, j)] = c
                f += c*u**i*v**j
        expr = sp.Poly(euler(f, m, n) - sp.Rational(lam.numerator, lam.denominator)*f, u, v) if isinstance(lam, Fraction) else sp.Poly(euler(f, m, n) - lam*f, u, v)
        eqs = [c for c in expr.coeffs()]
        sol = sp.linsolve(eqs, list(coeffs.values()))
        only = next(iter(sol))
        if any(sp.expand(z) != 0 for z in only):
            raise AssertionError(f"negative eigenspace nonzero for lambda={lam}: {only}")
        checks += 1

    # Positive-weight ramified integral extension control: s^2=u and
    # V(s)=(m/2)s is perfectly compatible with integrality.
    s = sp.symbols("s")
    lam = sp.Rational(m, 2)
    F = s**2-u
    # Coefficient a_2=-u has weight 2*lambda=m.
    assert_zero(euler(-u, m, n) - 2*lam*(-u), "positive ramified coefficient weight")
    checks += 1

    # Homogeneous-minimal-polynomial identity on a generic degree-3 template.
    lam = sp.symbols("lam")
    a1, a2, a3 = sp.symbols("a1 a2 a3")
    T = sp.symbols("T")
    fT = T**3+a1*T**2+a2*T+a3
    Va1, Va2, Va3 = sp.symbols("Va1 Va2 Va3")
    Vcoeff = Va1*T**2+Va2*T+Va3
    g = sp.expand(Vcoeff + lam*T*sp.diff(fT, T) - 3*lam*fT)
    expected = (Va1-lam*a1)*T**2 + (Va2-2*lam*a2)*T + (Va3-3*lam*a3)
    assert_zero(g-expected, "minimal polynomial weight identity")
    checks += 1

    # R12-04 small algebraic branch: every term has total Euler weight zero
    # for wt(P0)=2, wt(Q)=3, wt(Y)=-1, but the Y^6 coefficient is nonconstant,
    # so this displayed equation is not monic over the source polynomial ring.
    P0, Q, Y = sp.symbols("P0 Q Y")
    relation = (P0**3-Q**2)*Y**6 - 3*P0*Y**2 - 2
    def weighted_euler(expr):
        return sp.expand(2*P0*sp.diff(expr, P0) + 3*Q*sp.diff(expr, Q) - Y*sp.diff(expr, Y))
    assert_zero(weighted_euler(relation), "R12-04 homogeneous algebraic relation")
    if sp.Poly(relation, Y).LC() == 1 or sp.Poly(relation, Y).LC().is_number:
        raise AssertionError("R12-04 leading coefficient unexpectedly a unit")
    checks += 1

    # An actual polynomial automorphism fixture.  P0=x+y^2, Q=y has Jacobian 1;
    # at x=y=0 the induced Euler field is conjugate to 2P0 dP+3Q dQ.
    x = sp.symbols("x")
    P = x+y**2
    Qp = y
    kappa = sp.diff(P, x)*sp.diff(Qp, y)-sp.diff(P, y)*sp.diff(Qp, x)
    if sp.expand(kappa-1) != 0:
        raise AssertionError("automorphism fixture Jacobian")
    dP_x = sp.diff(Qp, y)
    dP_y = -sp.diff(Qp, x)
    dQ_x = -sp.diff(P, y)
    dQ_y = sp.diff(P, x)
    Vx = sp.expand(2*P*dP_x + 3*Qp*dQ_x)
    Vy = sp.expand(2*P*dP_y + 3*Qp*dQ_y)
    VP = sp.expand(Vx*sp.diff(P, x)+Vy*sp.diff(P, y))
    VQ = sp.expand(Vx*sp.diff(Qp, x)+Vy*sp.diff(Qp, y))
    assert_zero(VP-2*P, "automorphism V(P)")
    assert_zero(VQ-3*Qp, "automorphism V(Q)")
    checks += 2

    print(f"PASS: {checks} exact integral-eigenfunction controls")


if __name__ == "__main__":
    main()
