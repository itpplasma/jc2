"""Small independent algebraic oracle for the node-free audit.

This is deliberately not a topology or source-applicability checker.  It
reconstructs the finite monomial-curve identities used by the review without
importing the candidate text or its checker.
"""

from math import gcd

import sympy as sp


U, V, t, s = sp.symbols("U V t s", positive=True)


def check_pair(n: int, m: int) -> None:
    assert n > m > 0 and gcd(n, m) == 1
    f = U**n - V**m

    # The normalization parameter lies on the curve and has the claimed
    # weighted action.
    assert sp.expand(f.subs({U: t**m, V: t**n}, simultaneous=True)) == 0
    assert sp.simplify(
        f.subs({U: s**m * U, V: s**n * V}, simultaneous=True)
        - s ** (m * n) * f
    ) == 0

    # The affine singular ideal has radical (U,V): the only common zero of
    # the two partials and f is the origin for these coprime exponents.
    gu = sp.diff(f, U)
    gv = sp.diff(f, V)
    basis = sp.groebner([f, gu, gv], U, V, domain=sp.QQ)
    if m > 1:
        assert any(g.as_expr() == U ** (n - 1) for g in basis.polys)
        assert any(g.as_expr() == V ** (m - 1) for g in basis.polys)
    else:
        assert gv == -1


for pair in ((2, 1), (3, 2), (5, 2), (5, 3), (7, 3), (8, 3)):
    check_pair(*pair)

# The source-Euler rearrangement used at the marked point is exact:
# mu-1 = e + (mu-e-n_a) iff n_a=1.
mu, e, n_a = sp.symbols("mu e n_a")
assert sp.expand((mu - 1) - (e + (mu - e - n_a))) == n_a - 1

print("NODE_FREE_ORACLE_OK")
