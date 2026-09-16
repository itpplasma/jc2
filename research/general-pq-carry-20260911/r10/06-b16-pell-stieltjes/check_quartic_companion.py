#!/usr/bin/env python3
"""Exact symbolic controls for the R10-06 m0=0 quartic companion.

This checker verifies identities only.  It does not decide the remaining
factor-allocation/differential incompatibility by finite computation.
"""

import sympy as sp


def main():
    y, z, b, xi = sp.symbols("y z b xi", nonzero=True)
    U, Uy, C = sp.symbols("U Uy C")

    # Full actual-source residual, with b=xi^2 used only through q^2=b*y^4*C^2.
    A = b*y*U
    Ap = b*(U+y*Uy)
    q2 = b*y**4*C**2
    E = sp.expand(
        6*(A-q2/4-b*y/6)**2
        -4*y*A*Ap-b**2*y**2/6+b*y*q2-6*b**2*y**3
    )

    K = 4*Uy-2*(U-1)/y+3*y**2*C**2
    D0 = y**5*C**4+4*y**2*C**2-16
    # Exact off-shell identity; E=0 is equivalent to D0=(8/3)UK because U(0)=1.
    assert sp.factor(3*y*(D0-sp.Rational(8,3)*U*K)-8*E/(b**2*y**2)) == 0

    r = sp.symbols("r", nonzero=True)
    # r=y*C.  On U=0 the source allocation is y*r^4+4*r^2-16=0.
    zz = sp.symbols("zz", nonzero=True)
    assert sp.expand((y*r**4+4*r**2-16).subs(r, 2/zz)*zz**4/16
                     - (y+zz**2-zz**4)) == 0

    P = z**4-z**2
    h0, h1, h2, h3 = sp.symbols("h0 h1 h2 h3")
    h = h0+h1*P+h2*P**2+h3*P**3
    qP = P**2*h
    Jm = z**3*(z**2-1)*h-2*xi
    Jp = z**3*(z**2-1)*h+2*xi
    assert sp.expand(qP-2*xi*(z**3-z)-z*(z**2-1)*Jm) == 0
    assert sp.expand(qP+2*xi*(z**3-z)-z*(z**2-1)*Jp) == 0

    # Universal endpoint/source norm of the full fixed-point polynomial.
    assert sp.expand(Jm.subs(z, 0)+2*xi) == 0
    assert sp.expand(Jm.subs(z, 1)+2*xi) == 0
    assert sp.expand(Jm.subs(z, -1)+2*xi) == 0
    res = sp.factor(sp.resultant(P, Jm, z))
    assert sp.expand(res-16*xi**4) == 0

    # Pullback factorization of the base fixed-point polynomial.
    X = sp.symbols("X")
    base = (z**2-1)*X**4+X**2-z**2
    assert sp.factor(base-(X-1)*(X+1)*((z**2-1)*X**2+z**2)) == 0

    # P3 on the selected quadratic sheet zeta=1-2 z^2 gives the
    # difference-of-squares identity used to see the old sheet factor.
    zeta = 1-2*z**2
    M = sp.symbols("M")
    Up = sp.symbols("Up")
    # From P3: qP^2 = 4 b P (Up-1+z^2*(1-M)).
    source_sq = 4*b*P*(z**2-1)
    rhsdiff = 4*b*P*(Up-z**2*M)
    qsq_from_p3 = 4*b*P*(Up-1+z**2*(1-M))
    assert sp.expand(qsq_from_p3-source_sq-rhsdiff) == 0

    print("PASS: exact full-residual -> quartic allocation identity")
    print("PASS: y=z^4-z^2 and q=2*xi*(z^3-z) on the U-factor")
    print("PASS: J endpoint values and resultant Res(P,J)=16*xi^4")
    print("PASS: four-sheet pullback and selected-sheet difference of squares")


if __name__ == "__main__":
    main()
