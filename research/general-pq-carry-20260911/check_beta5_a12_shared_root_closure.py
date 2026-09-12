#!/usr/bin/env python3
"""Exact symbolic replay of the beta5 a=12 shared-root closure."""

import sympy as sp

u, x, c = sp.symbols("u x c", nonzero=True)
D = sp.Function("D")(u)
T = sp.Function("T")(u)
A1 = sp.Function("A1")(u)
A2 = sp.Function("A2")(u)
A3 = sp.Function("A3")(u)
A4 = sp.Function("A4")(u)
B1 = sp.Function("B1")(u)
B2 = sp.Function("B2")(u)
B3 = sp.Function("B3")(u)
C1 = sp.Function("C1")(u)
C2 = sp.Function("C2")(u)
C3 = sp.Function("C3")(u)
C4 = sp.Function("C4")(u)
r1 = sp.Function("r1")(u)

A = D * T + x * A1 + x**2 * A2 + x**3 * A3 + x**4 * A4
B = x * B1 + x**2 * B2 + x**3 * B3
C = x * C1 + x**2 * C2 + x**3 * C3 + x**4 * C4
H = T**2 * A + 2 * T * B + C
n = c * (T * A + B)
q = c**2 * A
r = D + x * r1


def b4(P, Q):
    return (x * sp.diff(P, x) - 4 * P) * sp.diff(Q, u) + sp.diff(P, u) * (
        4 * Q - x * sp.diff(Q, x)
    )


# The determinant identity is the reason the congruence is regular at a
# shared D,T root.
assert sp.simplify(H * q - n**2 - c**2 * (A * C - B**2)) == 0

square = sp.Poly(sp.expand(B**2 - A * C), x)
A0 = D * T
assert sp.simplify(square.coeff_monomial(x) + A0 * C1) == 0
assert sp.simplify(
    square.coeff_monomial(x**2)
    - (B1**2 - A0 * C2 - A1 * C1)
) == 0
assert sp.simplify(
    square.coeff_monomial(x**3)
    - (2 * B1 * B2 - A0 * C3 - A1 * C2 - A2 * C1)
) == 0
assert sp.simplify(
    square.coeff_monomial(x**4)
    - (
        2 * B1 * B3
        + B2**2
        - A0 * C4
        - A1 * C3
        - A2 * C2
        - A3 * C1
    )
) == 0
square_after_c1 = sp.Poly(sp.expand((B**2 - A * C).subs(C1, 0)), x)
assert sp.simplify(square_after_c1.coeff_monomial(x**2) - (B1**2 - A0 * C2)) == 0
assert sp.simplify(
    square_after_c1.coeff_monomial(x**3)
    - (2 * B1 * B2 - A0 * C3 - A1 * C2)
) == 0
assert sp.simplify(
    square_after_c1.coeff_monomial(x**4)
    - (2 * B1 * B3 + B2**2 - A0 * C4 - A1 * C3 - A2 * C2)
) == 0


def reduce_cubic(expr):
    num, den = sp.together(sp.expand(expr)).as_numer_denom()
    reduced = sp.rem(
        sp.Poly(num, c, domain="EX"),
        sp.Poly(c**3 - 6, c, domain="EX"),
    ).as_expr()
    return sp.cancel(reduced / den)


E1 = sp.Poly(
    sp.expand((b4(n, q) - 2 * b4(H, r)).subs(C1, 0).doit()), x
).coeff_monomial(x)
expected = 2 * (
    13 * A1 * D * T * sp.diff(T, u)
    + 3 * A1 * T**2 * sp.diff(D, u)
    - 4 * D * T**2 * sp.diff(A1, u)
    - 17 * B1 * D * sp.diff(T, u)
    - 3 * B1 * T * sp.diff(D, u)
    + 4 * D * T * sp.diff(B1, u)
    + 4 * D * T**3 * sp.diff(r1, u)
    - 9 * D * T**2 * sp.diff(T, u) * r1
    - 3 * T**3 * sp.diff(D, u) * r1
)
assert sp.simplify(reduce_cubic(E1) - expected) == 0


# Exact indicial arithmetic for the only shared-root multiplicities needed.
for m in (4, 6):
    assert (13 * m + 3) % 4 != 0
    assert (-17 * m - 3) % 4 != 0
    assert (-9 * m - 3) % 4 != 0

    # c2=1 makes the B1 group uniquely lowest.
    b = (m + 2) // 2
    assert m + b < 2 * m
    assert m + b < 3 * m

    # B2 a unit: b=m, c2=m-1, and A1*C2 is uniquely lowest in row 3.
    b = m
    c2 = m - 1
    assert c2 >= 3
    assert c2 < b
    assert c2 < m + 1

    # The three putative violations of ord(A1)+ord(C3)>=2 are all
    # valuation-inconsistent with row 3 and the first bracket row.
    for c2 in range(3, 40, 2):
        b = (m + 1 + c2) // 2
        lhs = b + 1  # ord(B1*B2), with B2 in (u)
        for a, c3 in ((0, 0), (0, 1), (1, 0)):
            right = [a + c2, m + 1 + c3]
            if (a, c3) == (0, 0) and c2 == m + 1:
                # In this one tie, the A1 group in E1 is uniquely lowest.
                assert 2 * m < m + b
                continue
            rmin = min(right)
            assert rmin != lhs or right.count(rmin) == 2
            assert rmin < lhs or rmin > lhs
            assert right.count(rmin) == 1

print("beta5 a=12 shared-root closure: exact replay passed")
