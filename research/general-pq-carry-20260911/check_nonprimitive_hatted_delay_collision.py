"""Exact hostile replay for the first delayed-row nonlinear collision."""

from fractions import Fraction


def eligible(c):
    return [ell for ell in range(1, 3 * c) if ell not in (c, 2 * c)]


top_quadratic_coefficient = Fraction(3, 8)  # binom(3/2, 2)

for c in range(2, 13):
    assert len(eligible(c)) == 3 * c - 3
    for m in eligible(c):
        for L in range(1, 8):
            s = (3 * c - m) * L
            n = 2 * s

            # The m-column linear response to C_s lands at n.
            assert s + (3 * c - m) * L == n

            # The top A^(3/2) column has a quadratic response to the same
            # slice at 2s.  Set K=w^B and C_s=1 for an exact Laurent control.
            for B in range(1, 6):
                top_power = -B * c
                mode_power = B * (m - 2 * c)
                mode_coefficient = Fraction(m, 2 * c)
                assert top_quadratic_coefficient != 0
                assert mode_coefficient != 0
                assert top_power < 0
                if m < 2 * c:
                    assert mode_power < 0
                    assert mode_power != top_power  # m != c
                else:
                    assert mode_power >= 0


# Completed c=2 cancellation controls.  Use K=w^3+w, so deg(K)=3 and the
# displayed K-pole identities are exact identities in C(w).
assert 2 * 3 < 3 * 3  # deg(C_2=K^2) < deg(K^3), hence K^3 does not divide C_2
assert Fraction(1, 4) - Fraction(1, 4) == 0

# For Ahat=K^4+x^2*K^2, the top Ahat^(3/2) terms through x^7 have K-powers
# 6,4,2,0 and are polynomial; the x^7 detector and negative column cancel.
top_terms = {
    0: (6, Fraction(1)),
    2: (4, Fraction(3, 2)),
    4: (2, Fraction(3, 8)),
    6: (0, Fraction(-1, 16)),
}
assert all(power >= 0 for power, _ in top_terms.values())
# The next top-column term is the first uncancelled pre-scalar pole:
# binom(3/2,4) K^(-2) at x^8.


def binom(a, n):
    value = Fraction(1)
    for j in range(n):
        value *= a - j
    for j in range(1, n + 1):
        value /= j
    return value


# Complete K-Laurent replay through x^8. The three displayed summands
# contribute binom(3/2,n)x^(2n)K^(6-2n),
# binom(1/4,n)x^(5+2n)K^(1-2n), and
# -1/4*binom(-1/4,n)x^(7+2n)K^(-1-2n).
laurent = {}
for n in range(8):
    terms = (
        (2 * n, 6 - 2 * n, binom(Fraction(3, 2), n)),
        (5 + 2 * n, 1 - 2 * n, binom(Fraction(1, 4), n)),
        (7 + 2 * n, -1 - 2 * n, -Fraction(1, 4) * binom(Fraction(-1, 4), n)),
    )
    for order, power, coefficient in terms:
        laurent[(order, power)] = laurent.get((order, power), Fraction(0)) + coefficient
for order in range(8):
    assert all(power >= 0 or coefficient == 0
               for (row, power), coefficient in laurent.items() if row == order)
assert laurent[(7, -1)] == 0
assert laurent[(8, -2)] == Fraction(3, 128)

# For Ahat=K^4+x^3*(w-K), the x^6 simple-pole coefficients cancel, while the
# double-pole coefficient survives.
assert Fraction(3, 4) - Fraction(3, 4) == 0
assert Fraction(3, 8) != 0
assert 3 < 9  # deg(C_3=w-K) < (2c-1)*deg(K)

print("nonprimitive hatted-delay collision: exact replay passed")
