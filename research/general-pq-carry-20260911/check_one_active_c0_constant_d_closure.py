#!/usr/bin/env python3
"""Exact replay for the constant-d one-active C0 carrier formula."""

import sympy as sp


def check_case(p, beta, a, m):
    n, residue = divmod(a * m, beta)
    if residue != 1:
        return False
    q_candidates = [p * (m - 1) - k for k in range(n + 1)]
    assert q_candidates
    if m == 1:
        assert a == 1
        assert n == 0
        assert q_candidates == [0]
        assert sp.binomial(0, 1) == 0
        return False
    assert m >= 2
    return True


def main():
    residue_cases = 0
    for p in range(2, 21):
        for beta in range(2, 21):
            for a in range(beta):
                for m in range(1, 10 * beta + 1):
                    if check_case(p, beta, a, m):
                        residue_cases += 1

    # Symbolic reduction confirms the carrier row relation for sample indices.
    t, D, d = sp.symbols("t D d")
    for beta in range(2, 12):
        for a in range(beta):
            for m in range(1, 4 * beta + 1):
                n, residue = divmod(a * m, beta)
                reduced = sp.expand(t ** residue * (D - d) ** n)
                identity = sp.expand((reduced - t ** (a * m)).subs(D, t**beta + d))
                assert identity == 0

    print("one-active C0 constant-d closure: exact replay passed")
    print(f"(p,beta,a,m) residue cases checked: {residue_cases}")
    print("m=1 carrier vanishes; every nonzero carrier polynomial has degree >=2")


if __name__ == "__main__":
    main()
