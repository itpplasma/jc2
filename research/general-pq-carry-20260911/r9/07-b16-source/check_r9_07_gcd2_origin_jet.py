#!/usr/bin/env python3
"""Exact low-jet oracle for R9-07 gcd-two actual-source work.

No Groebner bases.  The script expands the corrected normalized GGV square
through y^9 in the parity variables

    q=m+y R(y^2),
    A=P(y^2)-m^2/4 + y*m*S(y^2),

with b=m*beta and the corrected scalar identities
mu1=-m*eta/3, mu0=b*eta/3.  It then prints/fixes the exact residual rows.
The actual source eta=-3*m*beta is imposed only after the generic parity
rows have been formed.
"""

import sympy as sp


def main():
    y = sp.symbols("y")
    m, beta, eta = sp.symbols("m beta eta", nonzero=True)
    r1, r2, r3 = sp.symbols("r1 r2 r3")
    s1, s2, s3 = sp.symbols("s1 s2 s3")
    p2, p3, p4 = sp.symbols("p2 p3 p4")

    q = m + r1*y**3 + r2*y**5 + r3*y**7
    A = (
        -m**2/sp.Integer(4)
        + m*beta*y + eta*y**2
        + m*s1*y**3 + p2*y**4
        + m*s2*y**5 + p3*y**6
        + m*s3*y**7 + p4*y**8
    )
    b = m*beta
    mu1 = -m*eta/sp.Integer(3)
    mu0 = b*eta/sp.Integer(3)
    B0 = m*q/sp.Integer(4) - b*y/sp.Integer(6)

    E = sp.expand(
        6*(A-q**2/sp.Integer(4)+B0)**2
        - 4*y*A*sp.diff(A, y)
        - 6*B0**2
        + b*y*q**2
        - 3*mu1*y**2*q
        + 6*mu0*y**3
    )

    rows = {k: sp.factor(E.coeff(y, k)) for k in range(10)}
    for k in range(4):
        assert rows[k] == 0

    expected = {
        4: -6*beta*m**2*s1 - 2*eta**2 + m**2*p2,
        5: -2*m*(5*beta*p2 + eta*r1 + 4*eta*s1 - m**2*s2),
        6: -(56*beta*m**2*s2 + 48*eta*p2 - 12*m**2*p3
             - 3*m**2*r1**2 + 12*m**2*r1*s1
             + 24*m**2*s1**2)/4,
        7: -m*(36*beta*p3 + 3*beta*r1**2 + 4*eta*r2
               + 32*eta*s2 - 8*m**2*s3 + 6*p2*r1
               + 32*p2*s1)/2,
        8: -(44*beta*m**2*s3 + 40*eta*p3 + 6*eta*r1**2
             - 10*m**2*p4 - 3*m**2*r1*r2
             + 6*m**2*r1*s2 + 6*m**2*r2*s1
             + 40*m**2*s1*s2 + 20*p2**2)/2,
        9: -m*(104*beta*p4 + 12*beta*r1*r2 + 8*eta*r3
               + 96*eta*s3 + 12*p2*r2 + 96*p2*s2
               + 12*p3*r1 + 96*p3*s1 - 3*r1**3
               + 12*r1**2*s1)/4,
    }
    for k, rhs in expected.items():
        assert sp.expand(rows[k] - rhs) == 0, (k, sp.factor(rows[k]-rhs))

    source = {eta: -3*m*beta}
    row4_source = sp.factor(rows[4].subs(source) / m**2)
    assert sp.expand(row4_source - (p2 - 6*beta*s1 - 18*beta**2)) == 0

    row5_source = sp.factor(rows[5].subs(source) / (-2*m))
    expected5 = 5*beta*p2 - 3*m*beta*r1 - 12*m*beta*s1 - m**2*s2
    assert sp.expand(row5_source - expected5) == 0

    print("PASS: marked rows y^0..y^3 vanish")
    print("PASS: exact parity residual rows y^4..y^9")
    print("PASS: fixed-source y^4 row = p2-6*beta*s1-18*beta^2")
    print("PASS: fixed-source y^5 row =", expected5)


if __name__ == "__main__":
    main()
