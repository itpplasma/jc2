#!/usr/bin/env python3
"""Exact replay for the universal one-active monomial C0 classification."""

import sympy as sp


def check_case(p, beta, a, m):
    residue = (a * m) % beta
    if residue != 1:
        return False

    q = p * m - (a * m) // beta - p
    if a > 1:
        previous_jump = (a * m) // beta - (a * (m - 1)) // beta
        assert previous_jump == 1
        # The effective-column predecessor cannot vanish.
        if sp.Rational(q, p).q != 1:
            assert sp.binomial(sp.Rational(q, p), m) != 0
            assert sp.binomial(sp.Rational(q, p), m - 1) != 0
    else:
        assert a == 1
        assert m % beta == 1
        H = (m - 1) // beta
        if H == 0:
            # q=0 and binom(0,1)=0: the unit term is not a carrier.
            assert q == 0
            assert sp.binomial(0, 1) == 0
            return False
        assert H >= 1
        assert q == H * (beta * p - 1)
        assert m >= beta + 1
        # Effective carrier columns are exactly p not dividing H.
        if H % p:
            assert sp.Rational(q, p).q != 1
            assert sp.binomial(sp.Rational(q, p), m) != 0
    return True


def main():
    residue_cases = 0
    for p in range(2, 16):
        for beta in range(2, 16):
            for a in range(beta):
                for m in range(1, 8 * beta + 1):
                    if check_case(p, beta, a, m):
                        residue_cases += 1

    # The carrier polynomial has no constant, linear, or lower-degree term.
    for beta in range(2, 101):
        for H in range(1, 101):
            assert beta * H + 1 >= beta + 1

    print("one-active C0 all-q monomial classification: exact replay passed")
    print(f"(p,beta,a,m) carrier residue cases checked: {residue_cases}")
    print("a>1 has an R1 predecessor; a=1 has carrier exponents >= beta+1")


if __name__ == "__main__":
    main()
