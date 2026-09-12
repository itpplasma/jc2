#!/usr/bin/env python3
"""Exact replay for the p=2,beta=3 two-column moving-D closure."""

import sympy as sp


def generalized_binomial(r, n):
    return sp.prod(r - i for i in range(n)) / sp.factorial(n)


def canonical_rows(high):
    c, d, f, a, b, t = sp.symbols("c d f a b t")
    D = t**3 + d*t
    C0 = c*t**2 + f
    raw = {k: sp.Integer(0) for k in range(-8, high + 1)}
    for r, coefficient in ((1, a), (3, b)):
        for n in range(high + 10):
            block = 2*n - r
            if -8 <= block <= high:
                raw[block] += coefficient * generalized_binomial(sp.Rational(r, 2), n) * C0**n
    work = {k: sp.expand(value) for k, value in raw.items()}
    canonical = {}
    for block in range(high, 0, -1):
        quotient, remainder = sp.div(work[block], D, t, domain="EX")
        canonical[block] = sp.factor(remainder)
        work[block - 1] = sp.expand(work[block - 1] + quotient)
    return canonical


def main():
    rows6 = canonical_rows(6)
    rows8 = canonical_rows(8)
    rows10 = canonical_rows(10)
    c, d, f, a, b, t = sp.symbols("c d f a b t")
    for block in (1, 2, 3):
        assert sp.expand(rows6[block] - rows8[block]) == 0
        assert sp.expand(rows8[block] - rows10[block]) == 0

    a_over_b = (3*c*d - 6*f) / 4
    r1_sub = sp.factor(rows8[1].subs(a, b*a_over_b) / b)
    relation = c**3 - 6*c*d*f + 6*f**2
    assert sp.expand(r1_sub + relation/16) == 0
    assert sp.expand(r1_sub).coeff(t, 2) == 0
    r2_sub = sp.factor(rows8[2].subs(a, b*a_over_b))
    assert sp.expand(r2_sub - b*c**3*d*t/32) == 0

    r3_sub = sp.factor(rows8[3].subs(a, b*a_over_b))
    constant = sp.factor(r3_sub.subs(t, 0))
    t2 = sp.factor(sp.expand(r3_sub).coeff(t, 2))
    assert constant == -b*f**2*(3*c*d - 4*f)/32
    # Reduce the t^2 coefficient by the R1 constant relation c^3=...
    numerator, denominator = sp.together(t2).as_numer_denom()
    reduced = sp.rem(sp.Poly(numerator, c), sp.Poly(relation, c)).as_expr() / denominator
    target_t2 = b*c*(4*c**2*d**2 - 6*c*d*f + 6*f**2)/128
    assert sp.expand(reduced - target_t2 + b*d**2*relation/32) == 0

    # The two possible zeroes of the R3 constant both contradict its t^2 part
    # after the R1 relations, under b*c*d != 0.
    t2_resonant = sp.factor(
        (b*c*(4*c**2*d**2 - 6*c*d*f + 6*f**2)/128).subs(d, 4*f/(3*c))
    )
    assert t2_resonant == 23*b*c*f**2/576
    assert sp.expand(relation.subs(f, 0) - (c**3)) == 0
    print("G0 p=2,beta=3 two-column closure: exact replay passed")
    print("R1=0 and R3=0 are incompatible with a nonzero R2 carrier")
    print("complete-tail first-three rows stable through canonical cutoff 6..10")
    print("scope: two-column family only; higher columns/digits and plane descent remain open")


if __name__ == "__main__":
    main()
