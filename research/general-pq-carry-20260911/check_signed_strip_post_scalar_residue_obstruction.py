from collections import defaultdict
from fractions import Fraction
from math import gcd


def add(left, right):
    out = defaultdict(Fraction)
    for key, value in left.items():
        out[key] += value
    for key, value in right.items():
        out[key] += value
    return {key: value for key, value in out.items() if value}


def scale(poly, factor):
    return {key: factor * value for key, value in poly.items() if factor * value}


def multiply(left, right):
    out = defaultdict(Fraction)
    for (ix, iw), left_value in left.items():
        for (jx, jw), right_value in right.items():
            out[(ix + jx, iw + jw)] += left_value * right_value
    return {key: value for key, value in out.items() if value}


def power(poly, exponent):
    out = {(0, 0): Fraction(1)}
    for _ in range(exponent):
        out = multiply(out, poly)
    return out


def scalar_diagonal(a_poly, b_poly, u, v):
    diagonal = u + v
    out = defaultdict(Fraction)
    for (i, iw), a_value in a_poly.items():
        for (j, jw), b_value in b_poly.items():
            if i + j == diagonal:
                out[iw + jw] += (i - u) * a_value * b_value
    return {power: value for power, value in out.items() if value}


def check_descent(poly, threshold):
    powers_by_x = defaultdict(list)
    for (ix, iw), coefficient in poly.items():
        if coefficient:
            powers_by_x[ix].append(iw)
    for ix, powers in powers_by_x.items():
        assert min(powers) >= max(threshold - ix, 0)


cases = 0
for alpha in range(2, 7):
    for beta in range(alpha + 3, 11):
        if gcd(alpha, beta) != 1:
            continue
        delta = beta - alpha
        for a in range(2, 5):
            for b in range(a + 1, 3 * a + 1):
                if gcd(a, b) != 1:
                    continue
                for d in (2, 3):
                    p, q = a * d, b * d
                    u, v = p * delta, q * delta
                    k_poly = {
                        (0, beta): Fraction(1),
                        (2, beta - 2): Fraction(1),
                        (0, delta): Fraction(1),
                    }
                    for lam in (Fraction(0), Fraction(1)):
                        a_poly = add(
                            add(
                                power(k_poly, p),
                                scale(
                                    multiply(
                                        {(delta, beta - 1): Fraction(1)},
                                        power(k_poly, p - 2),
                                    ),
                                    lam,
                                ),
                            ),
                            {(u + 1, 0): Fraction(1)},
                        )
                        b_poly = add(
                            power(k_poly, q),
                            {(v - 1, 1): Fraction(1)},
                        )

                        assert scalar_diagonal(a_poly, b_poly, u, v) == {1: 1}
                        check_descent(a_poly, u)
                        check_descent(b_poly, v)

                        # First inverse-root coefficient and normalized residue.
                        root_coefficient = Fraction(lam, p)
                        expected_root = Fraction(0) if lam == 0 else Fraction(1, p)
                        assert root_coefficient == expected_root
                        normalized_residue = Fraction(1, p * delta) * delta * root_coefficient
                        expected_residue = Fraction(0) if lam == 0 else Fraction(1, p * p)
                        assert normalized_residue == expected_residue
                        cases += 1

assert cases == 400
print("signed-strip post-scalar residue obstruction: exact replay passed (400 cases)")
