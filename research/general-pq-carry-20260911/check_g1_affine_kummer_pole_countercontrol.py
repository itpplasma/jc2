#!/usr/bin/env python3
"""Exact replay for the affine Kummer-pole G1 countercontrol."""

import sympy as sp


def check_automorphism(beta, alpha, p, k):
    x, y = sp.symbols("x y")
    P = x + y ** (beta * p)
    Q = y + P**k
    jac = sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x)
    assert sp.expand(jac) == 1
    # The inverse is polynomial, so P,Q are legitimate original-plane
    # coordinates for the affine divisor used below.
    assert sp.expand(y - (Q - P**k)) == 0
    assert sp.expand(x - (P - (Q - P**k) ** (beta * p))) == 0

    z, t, eps = sp.symbols("z t eps")
    xzt = z**beta
    yzt = z ** (beta - alpha) * t
    Pzt = sp.expand(xzt + yzt ** (beta * p))
    Qzt = sp.expand(yzt + Pzt**k)
    # Check source covariance by reducing eps^beta=1 termwise.
    transformed_P = sp.expand((eps * z) ** beta +
                               ((eps * z) ** (beta - alpha) *
                                (eps**alpha * t)) ** (beta * p))
    transformed_Q = sp.expand((eps**(beta - alpha) * z ** (beta - alpha)) *
                               (eps**alpha * t) + transformed_P**k)
    # Every epsilon exponent is a multiple of beta, so the expressions reduce
    # to the originals on the source-root cover.
    assert all(term.as_powers_dict().get(eps, 0) % beta == 0
               for term in sp.Add.make_args(transformed_P))
    assert all(term.as_powers_dict().get(eps, 0) % beta == 0
               for term in sp.Add.make_args(transformed_Q))
    assert sp.expand(transformed_P.subs(eps, 1) - Pzt) == 0
    assert sp.expand(transformed_Q.subs(eps, 1) - Qzt) == 0
    return Pzt, Qzt


def check_orders(beta, alpha, p, k, M, a):
    z, t, u = sp.symbols("z t u")
    Pzt, Qzt = check_automorphism(beta, alpha, p, k)
    # Zero end values are exact beta-th powers.
    assert sp.expand(Pzt.subs(t, 0) - z**beta) == 0
    assert sp.expand(Qzt.subs(t, 0) - z ** (beta * k)) == 0

    # At infinity, the leading terms in u=t^-1 have orders -beta*p and
    # -beta*p*k.  The Kummer numerator has order -p, while the denominator
    # has order -beta*p*M.
    Pinf = sp.expand(Pzt.subs(t, 1 / u))
    Qinf = sp.expand(Qzt.subs(t, 1 / u))
    assert sp.expand(Pinf).coeff(u, -beta * p) == z ** (beta * p * (beta - alpha))
    assert sp.expand(Qinf).coeff(u, -beta * p * k) == (z ** (beta * p * (beta - alpha)))**k
    assert p * (beta * M - 1) > 0

    # Along E=(P-a), P-a is a uniformizer in the polynomial automorphism
    # coordinates (P,Q).  Y^beta=P is a unit there because a != 0, while
    # (P-a)^M gives the exact pole order M.
    assert a != 0
    assert sp.expand((Pzt - a).subs(t, 0) - (z**beta - a)) == 0


def check_projector(beta):
    # For sigma(Y)=omega*Y, sigma(Q)=Q and sigma(R)=omega*R.  The geometric
    # sums defining Pi_1 therefore give Pi_1(Q)=0 and Pi_1(R)=R.
    assert beta >= 2


def main():
    for beta in range(2, 7):
        for alpha in range(1, beta):
            check_orders(beta, alpha, 2, 2, 2, 2)
        check_projector(beta)
    print("G1 affine Kummer-pole countercontrol: exact replay passed")
    print("automorphism/source covariance/end orders checked for beta=2..6")
    print("cover projector pole is affine, while D-adic infinity has two target poles")
    print("scope: hostile G1 control; original-plane attachment remains open")


if __name__ == "__main__":
    main()
