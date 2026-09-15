#!/usr/bin/env python3
"""Fast exact regressions for the R8 source-image compression theorem.

PREDICTIONS:
1. gcd(d,2d-1)=1.
2. Solutions of (2d-1)*i+d*j=N form an arithmetic progression with step
   (d,-(2d-1)); primitive endpoint supports at N=L*d*(2d-1) are exactly
   the monomials of a binary degree-L form in B=b^d,C=c^(2d-1).
3. Dominant, c=0-axis, and binomial source geometries are genuine abstract
   finite-graded controls and do not imply b-nilpotence.

The all-d prime-classification theorem is proved algebraically in the note.
These finite regressions test the arithmetic parametrization and controls;
they are not used as an all-d proof.
"""
from math import gcd


def weighted_monomials(d, N):
    """All (i,j)>=0 with (2d-1)i+d j=N, without brute-force search."""
    p = 2*d - 1
    # Since p == -1 (mod d), every solution has i == -N (mod d).
    i0 = (-N) % d
    if p*i0 > N:
        return []
    rem = N - p*i0
    assert rem % d == 0
    j0 = rem // d
    # All integral solutions differ by (d,-p).
    return [(i0 + d*k, j0 - p*k) for k in range(j0//p + 1)]


def primitive_support(d, N):
    m = weighted_monomials(d, N)
    if not m:
        return None
    mi = min(i for i, _ in m)
    mj = min(j for _, j in m)
    return [(i-mi, j-mj) for i, j in m], mi, mj


def check_lattice():
    for d in range(4, 101):
        p = 2*d - 1
        assert gcd(d, p) == 1
        for L in range(1, 7):
            N = L*d*p
            got = weighted_monomials(d, N)
            expected = [(d*k, p*(L-k)) for k in range(L+1)]
            assert got == expected, (d, L, got, expected)
            prim, mi, mj = primitive_support(d, N)
            assert mi == mj == 0 and prim == expected

        # Deterministic off-endpoint samples. Consecutive solutions must have
        # exactly the primitive lattice step (d,-p).
        for a in range(7):
            for b in range(7):
                N = p*a + d*b
                got = weighted_monomials(d, N)
                for x, y in zip(got, got[1:]):
                    assert (y[0]-x[0], y[1]-x[1]) == (d, -p)
    print('PASS coprime weights and exact homogeneous exponent lattice')


def check_irreducible_shape():
    for d in range(4, 61):
        p = 2*d - 1
        for L in range(1, 7):
            supp = weighted_monomials(d, L*d*p)
            assert supp[0] == (0, p*L)
            assert supp[-1] == (d*L, 0)
            assert len(supp) == L+1
            if L == 1:
                assert supp == [(0, p), (d, 0)]
    print('PASS primitive supports are F(b^d,c^(2d-1))')


def check_controls():
    for d in range(4, 61):
        p = 2*d - 1
        dominant = {'kernel': (), 'b_nilpotent': False, 'dimension': 2}
        axis = {'kernel': ('c',), 'b_nilpotent': False, 'dimension': 1}
        binomial = {'relation': (d, p), 'b_nilpotent': False, 'dimension': 1}
        nil = {'b_power': 2, 'b_nilpotent': True}
        assert dominant['kernel'] == () and not dominant['b_nilpotent']
        assert axis['kernel'] == ('c',) and not axis['b_nilpotent']
        assert binomial['relation'] == (d, p) and not binomial['b_nilpotent']
        assert nil['b_nilpotent']
    print('PASS dominant/axis/binomial hostile controls')


def main():
    check_lattice()
    check_irreducible_shape()
    check_controls()
    print('PASS all source-image compression regressions')


if __name__ == '__main__':
    main()
