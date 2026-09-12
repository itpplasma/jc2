"""Exact replay of the p=2 pre-scalar defect countercontrol."""

import sympy as sp


def main() -> None:
    t, c, d, a2 = sp.symbols("t c d a2", nonzero=True)
    D = t**2 + d
    C = c * t
    a_minus_1 = sp.Rational(3, 8) * c**2 * d

    # For A=D^2+C, the coefficient of D^(r/2-2*n) is
    # binomial(r/2,n)*C^n. Compile the three retained columns.
    def block(r: int, k: int) -> sp.Expr:
        terms = []
        for n in range(10):
            if 2 * n - r == k:
                terms.append(sp.binomial(sp.Rational(r, 2), n) * C**n)
        return sp.expand(sum(terms, sp.Integer(0)))

    F1 = sp.expand(block(3, 1) + a_minus_1 * block(-1, 1) + a2 * block(-2, 1))
    F2 = sp.expand(block(3, 2) + a_minus_1 * block(-1, 2) + a2 * block(-2, 2))
    F3 = sp.expand(block(3, 3) + a_minus_1 * block(-1, 3) + a2 * block(-2, 3))

    assert sp.expand(F1 - sp.Rational(3, 8) * c**2 * D) == 0
    assert sp.expand(F2 - a2) == 0
    assert sp.expand(F3 - ((-c**3 * t / 16) * D - c**3 * d * t / 8)) == 0

    q1, r1 = sp.div(F1, D, domain="QQ[c,d]")
    q3, r3 = sp.div(F3, D, domain="QQ[c,d]")
    assert sp.expand(r1) == 0
    assert sp.expand(q1 - sp.Rational(3, 8) * c**2) == 0
    assert sp.expand(q3 + c**3 * t / 16) == 0
    assert sp.expand(r3 + c**3 * d * t / 8) == 0

    # These are the exact necessary degree tests for contributions to R1/R2.
    for j, allowed in ((1, (1, 2)), (2, (1, 2, 3))):
        for k in range(1, 12):
            degree_bound = (k + 3) // 2
            can_reach = degree_bound >= 2 * (k - j)
            assert can_reach == (k in allowed)

    print("verified R1=0 and R2=a_(-2)-c^3*t/16 with C0=c*t != 0")


if __name__ == "__main__":
    main()
