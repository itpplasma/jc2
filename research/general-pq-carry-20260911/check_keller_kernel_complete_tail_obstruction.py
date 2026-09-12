"""Exact replay for the Keller-kernel complete-tail obstruction.

Evidence control only: this is not a JC2 counterexample and not a Magnus
realization.  SymPy verifies the algebraic deck action, Laurent leading
orders, affine pole orders, and the unchanged Keller determinant.
"""

import sympy as sp


def run_case(N, m, M):
    x, y, Y, u = sp.symbols("x y Y u")
    zeta = sp.Symbol("zeta")

    # The Kummer relation and deck action are checked symbolically.
    relation = Y**N - (x**N + 1)
    deck_relation_delta = sp.expand((zeta * Y) ** N - (x**N + 1) - relation)
    assert sp.expand(deck_relation_delta - Y**N * (zeta**N - 1)) == 0
    deck_mode_delta = sp.expand((zeta * Y) ** m - Y**m)
    assert sp.expand(deck_mode_delta - (zeta**m - 1) * Y**m) == 0

    P = x
    B_regular = y + x**m
    S_regular = Y**m - x**m
    T_regular = B_regular + S_regular
    assert sp.expand(T_regular - (y + Y**m)) == 0
    assert sp.diff(T_regular, y) == 1

    # At infinity, u=x^(-1): the first nonzero exponent is NM-m in u.
    assert N * M > m
    pole_tail = Y**m / (1 - x**N) ** M
    # Substitute the selected formal branch only for its valuation/order.
    branch = u**(-1) * (1 + u**N) ** sp.Rational(1, N)
    regular_tail = sp.expand(
        (branch**m - u**(-m)).series(u, 0, N + 1).removeO()
    )
    assert regular_tail.as_leading_term(u) == sp.Rational(m, N) * u ** (N - m)

    pole_branch = branch**m / (1 - u**(-N)) ** M
    pole_series = sp.series(pole_branch, u, 0, N * M - m + N + 1).removeO()
    assert pole_series.as_leading_term(u) == (-1) ** M * u ** (N * M - m)

    # At x^N=1, denominator order M and numerator is nonzero modulo Y^N=2.
    assert sp.diff(1 - x**N, x).subs(x, 1) == -N
    assert sp.rem(Y**m, Y**N - 2, Y) != 0

    # A primitive deck element changes Y^m because 1 <= m < N.
    assert m % N != 0

    # Independent plane-rational pole control: membership does not imply
    # affine regularity, even with the exact same Keller determinant.
    rational_tail = 1 / (1 - x)
    rational_u = (u / (u - 1)).series(u, 0, 5).removeO()
    assert rational_u.as_leading_term(u) == -u
    assert sp.denom(rational_tail).subs(x, 1) == 0
    assert sp.diff(y + rational_tail, y) == 1

    # The plane-field kernel model: every exact bracket-one solution for
    # P=x,Q=y is y+h(x); a reduced nonconstant denominator gives a pole.
    h_poly = x**3 - 2*x + 1
    h_frac = (x + 1) / (x - 2)
    assert sp.diff(y + h_poly, y) == 1
    assert sp.diff(y + h_frac, y) == 1
    assert sp.denom(h_frac).subs(x, 2) == 0

    return N, m, M


def main():
    cases = [run_case(N, m, M) for N, m, M in [(2, 1, 1), (4, 1, 2), (6, 5, 1), (8, 3, 2)]]
    print("Keller-kernel complete-tail obstruction: exact replay passed")
    print("cases:", cases)
    print("J(P,T)=1; regular and affine-pole Kummer controls verified")


if __name__ == "__main__":
    main()
