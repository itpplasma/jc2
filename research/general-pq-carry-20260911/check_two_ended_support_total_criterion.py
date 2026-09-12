"""Exact arithmetic replay for the total two-ended support criterion.

This checks only the integer support count and its monotonicity. It is replay
evidence for the stated combinatorial lemma, not certification of JC2.
"""

from fractions import Fraction
from math import gcd


def floor_fraction(x: Fraction) -> int:
    return x.numerator // x.denominator


def support_count(k: int, rho0: int, theta: Fraction) -> int:
    lower = rho0 - k
    upper = -floor_fraction(theta * k) - 1
    return max(0, upper - lower + 1)


def formula_count(k: int, rho0: int, theta: Fraction) -> int:
    return max(0, k - rho0 - floor_fraction(theta * k))


def main() -> None:
    tested = 0
    criterion_cases = 0
    for beta in range(2, 8):
        for alpha in range(1, beta):
            if gcd(alpha, beta) != 1:
                continue
            for d in range(1, 5):
                g = beta * d
                # Enumerate a bounded exact slice of the nonmonomial deck
                # slopes. The proof uses only 0<=theta<1; h<=g is checked on
                # every tested slope in this slice.
                for h in range(1, min(g, 8) + 1):
                    for a in range(0, h):
                        if gcd(a, h) != 1:
                            continue
                        theta = Fraction(a, h)
                        if not (0 <= theta < Fraction(alpha, beta)):
                            continue
                        for rho0 in range(0, 2 * g + 3):
                            counts = []
                            for k in range(g + 1, 2 * g + 1):
                                direct = support_count(k, rho0, theta)
                                formula = formula_count(k, rho0, theta)
                                assert direct == formula
                                counts.append(formula)
                            assert all(
                                counts[i] <= counts[i + 1]
                                for i in range(len(counts) - 1)
                            )
                            if rho0 + floor_fraction(2 * g * theta) >= 2 * g:
                                criterion_cases += 1
                                assert all(value == 0 for value in counts)
                            tested += 1
    assert tested > 0
    assert criterion_cases > 0
    # The endpoint balance window is strictly below the support-emptying
    # threshold for every primitive alpha<beta pair.
    for beta in range(2, 12):
        for alpha in range(1, beta):
            for d in range(1, 9):
                g = beta * d
                delta = d * (beta - alpha)
                assert Fraction(5 * delta, 3) + 2 * d * alpha < 2 * g
    print(
        f"checked {tested} exact (alpha,beta,d,theta,rho0) cases; "
        f"criterion activated in {criterion_cases} cases"
    )


if __name__ == "__main__":
    main()
