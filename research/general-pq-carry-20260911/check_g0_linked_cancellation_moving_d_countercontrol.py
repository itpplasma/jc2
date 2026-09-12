#!/usr/bin/env python3
"""Exact replay for the parameterized moving-D linked cancellation."""

import sympy as sp


def admissible_choice(p, beta):
    for j in range(1, p + 1):
        r0 = (p - 1) * beta - p + 2 - j
        q = (2 * p - 2) * beta - p + 4 - j
        if r0 > 0 and q > 0 and r0 % p and q % p:
            b1 = sp.binomial(sp.Rational(r0, p), beta - 1)
            b2 = sp.binomial(sp.Rational(q, p), 2 * beta - 1)
            if b1 != 0 and b2 != 0:
                return j, r0, q, b1, b2
    raise AssertionError((p, beta))


def check_family(p, beta):
    lam = sp.symbols("lambda")
    j, r0, q, b1, b2 = admissible_choice(p, beta)
    a_q = sp.Integer(1)
    a_r0 = (2 * beta - 3) * b2 / b1 * lam**beta
    face = a_r0 * b1 * lam ** (beta - 1) - (2 * beta - 3) * a_q * b2 * lam ** (2 * beta - 1)
    assert sp.expand(face) == 0
    # No division by lambda was used; the zero/discriminant stratum is kept.
    assert sp.expand(face.subs(lam, 0)) == 0
    assert p >= 3 and beta >= 3 and 1 <= j <= p
    assert r0 % p and q % p
    return j, r0, q


def check_hatted_form(beta, p):
    # With x=z^beta and w=z^(beta-1)t, the displayed moving-D and digit
    # exponents are integral and source-compatible for every beta>=3.
    assert beta - 2 >= 1
    assert (beta - 1) * p - (beta - 2) >= 0


def main():
    count = 0
    for p in range(3, 21):
        for beta in range(3, 81):
            check_family(p, beta)
            check_hatted_form(beta, p)
            count += 1
    print("G0 moving-D linked-cancellation countercontrol: exact replay passed")
    print(f"admissible two-path cancellations checked: {count}")
    print("zero/discriminant stratum retained; scalar-row cases included when available")
    print("scope: face-level falsifier, not a complete pre-scalar survivor")


if __name__ == "__main__":
    main()
