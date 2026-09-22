"""Clean-room exact checks for the AR46 algebraic core.

This deliberately reconstructs the displayed identities instead of importing
check_exact.py.  It is a behavioural oracle for the identities/resultants and
the two calibration families; it is not a proof of the formal-series or
source-admission arguments.
"""

import json
import sympy as sp


def eq(lhs, rhs=0):
    rem = sp.cancel(sp.expand(lhs - rhs))
    assert rem == 0, rem


def main():
    t, p, q, r = sp.symbols("t p q r")
    dp, dq, dr, de = sp.symbols("dp dq dr de")

    def D(expr):
        return (sp.diff(expr, p) * dp + sp.diff(expr, q) * dq
                + sp.diff(expr, r) * dr)

    F = t**4 + p*t**2 + q*t + r
    B0 = (t**6 + sp.Rational(3, 2)*p*t**4
          + sp.Rational(3, 2)*q*t**3
          + (sp.Rational(3, 2)*r + sp.Rational(3, 8)*p**2)*t**2
          + sp.Rational(3, 4)*p*q*t
          + sp.Rational(3, 4)*p*r + sp.Rational(3, 8)*q**2
          - p**3/sp.Integer(16))
    v = p**2 - 4*r
    k = q*v
    L = v**2 - 8*p*q**2
    W = t**2 + p/2
    jac = D(F)*sp.diff(B0, t) - sp.diff(F, t)*(D(B0) + de)
    expected = (-4*de*t**3 - sp.Rational(3, 4)*D(k)*t**2
                + (sp.Rational(3, 32)*D(L) - 2*p*de)*t
                + sp.Rational(3, 16)*(k*dp - 4*q**2*dq) - q*de)
    eq(jac, expected)
    eq(4*W**3 - 12*F*W + 8*B0 - 3*q**2)
    eq(16*q**2*(F - W**2)**2 + 8*k*q*(F - W**2)
       + 2*k**2 - 16*q**4*W - L*q**2)

    w, z, X, Y, K, L0, T, ell = sp.symbols("w z X Y K L0 T ell")
    E1 = 4*w**3 - 12*X*w + 8*Y - 3*z**2
    E2 = (16*z**2*(X-w**2)**2 + 8*K*z*(X-w**2) + 2*K**2
          - 16*z**4*w - L0*z**2)
    resultant = sp.Poly(sp.resultant(E1, E2, w), z)
    assert resultant.degree() == 14
    assert resultant.LC() == -12288

    quartic = (-3*T**4 - 64*Y*T**3
               + 96*(4*X**3 - X*ell - 4*Y**2)*T**2
               + 256*(16*X**6 - 24*X**4*ell - 32*X**3*Y**2
                       + 9*X**2*ell**2 + 24*X*Y**2*ell
                       + 16*Y**4 - ell**3))
    eq(sp.resultant(4*w**3 - 12*X*w + 8*Y - 3*T,
                    (X-w**2)**2 - T*w - ell, w), quartic)

    # Rebuild the nonsquare leading calibration from the packet.
    u, c = sp.symbols("u c")
    H = u
    Z = u
    V = Z*c + 1
    Wc = (V**2 - 1)/H
    Fc = sp.expand(Wc**2 + V)
    Gc = sp.expand(Wc**3 + sp.Rational(3, 2)*V*Wc
                   + sp.Rational(3, 8)*H)
    eq(sp.diff(Fc, u)*sp.diff(Gc, c)
       - sp.diff(Fc, c)*sp.diff(Gc, u), -sp.Rational(3, 8)*u)
    eq(quartic.subs({X: Fc, Y: Gc, T: H, ell: 1}))
    assert sp.Poly(Fc, c).LC() == u**2
    assert sp.Poly(Gc, c).LC() == u**3

    # Rebuild the monic even sector and its monomial-J specialization.
    lam, m = sp.symbols("lam m", nonzero=True, integer=True, positive=True)
    qpoly = lam*u**m
    Fm = c**4 + qpoly*c
    Gm = c**6 + sp.Rational(3, 2)*qpoly*c**3 + sp.Rational(3, 8)*qpoly**2
    eq(sp.diff(Fm, u)*sp.diff(Gm, c)
       - sp.diff(Fm, c)*sp.diff(Gm, u), -sp.Rational(3, 4)*qpoly**2*sp.diff(qpoly, u))

    # Theorem 5's obstruction: the forced D(T) has a nonzero linear term
    # after the square-root high coefficients have been forced to vanish.
    eps, kk, ll, T0 = sp.symbols("eps kk ll T0", nonzero=True)
    D6 = (9*T0**6/eps**2 - 6*kk*T0**2/eps
          - sp.Rational(32, 3)*eps*T0 + ll)
    root = 3*T0**3/eps
    assert sp.expand(D6 - root**2).coeff(T0, 1) == -sp.Rational(32, 3)*eps

    print(json.dumps({
        "status": "PASS-INDEPENDENT-EXACT-ALGEBRA",
        "identities": "(4.1), (4.2), (4.3), (6.3)",
        "resultant_degree": 14,
        "resultant_leading_coefficient": -12288,
        "nonsquare_calibration": "passed",
        "monic_even_monomial": "passed",
        "theorem5_square_obstruction": "passed",
    }, sort_keys=True))


if __name__ == "__main__":
    main()
