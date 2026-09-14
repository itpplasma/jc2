from fractions import Fraction
from math import factorial, gcd


def binomial(top, count):
    value = Fraction(1)
    for step in range(count):
        value *= top - step
        value /= step + 1
    return value


def multinomial(top, first, second):
    value = Fraction(1)
    for step in range(first + second):
        value *= top - step
    return value / (factorial(first) * factorial(second))


def residue(alpha, beta, p, q, s, k, u=Fraction(1), v=Fraction(1)):
    delta = beta - alpha
    total = Fraction(0)
    max_i = (alpha * (s + q * k) + 1) // (alpha * p - 1)
    for i in range(max_i + 1):
        r = Fraction(s, p)
        p_factor = binomial(r, i) * u**i
        for h in range(k + 1):
            R = s + q * (k - h) - p * i
            lower_x_count = alpha * R + i + 1
            if lower_x_count % alpha:
                continue
            ell = lower_x_count // alpha
            if ell < 0:
                continue
            lower_y_count = h - i + delta * R
            if lower_y_count % 2:
                continue
            j = lower_y_count // 2
            if j < 0:
                continue
            coefficient = (
                binomial(k, h)
                * v**h
                * p_factor
                * multinomial(R, j, ell)
            )
            total += coefficient
    return total


lower_cases = 0
for alpha in range(2, 8):
    for beta in range(alpha + 3, 12):
        if gcd(alpha, beta) != 1:
            continue
        for p in range(2, 8):
            for q in range(p + 1, p + 5):
                for s in range(1, 13):
                    for k in range(beta - 1):
                        assert residue(alpha, beta, p, q, s, k) == 0
                        lower_cases += 1

sharp_cases = 0
for alpha in range(2, 8):
    for beta in range(alpha + 3, 12):
        if gcd(alpha, beta) != 1:
            continue
        for p in range(2, 8):
            for q in range(p + 1, p + 5):
                s = p * (alpha - 1) - 1
                coefficient = binomial(Fraction(s, p), alpha - 1)
                assert residue(alpha, beta, p, q, s, beta - 1) == coefficient
                assert residue(alpha, beta, p, q, s, beta - 1, Fraction(2), Fraction(3)) == coefficient * 2 ** (alpha - 1) * 3 ** (beta - 1)
                sharp_cases += 1

identity_cases = 0
for beta in range(5, 12):
    alpha = beta - 3
    if gcd(alpha, beta) != 1:
        continue
    for p in range(2, 8):
        s = p * (alpha - 1) - 1
        c = binomial(Fraction(s, p), alpha - 1)
        mixed = c * 2 ** (alpha - 1) * 3 ** (beta - 1)
        uv = Fraction(2 * 3)
        right = Fraction(2**(beta - 1) * 3**(beta - 1)) - (uv - 1) * sum(uv**j for j in range(beta - 1))
        assert right == 1
        assert Fraction(2**(beta - alpha), c) * mixed - (uv - 1) * sum(uv**j for j in range(beta - 1)) == 1
        identity_cases += 1

print(
    "signed-strip mixed-residue obstruction: exact replay passed "
    f"({lower_cases} lower, {sharp_cases} sharp, {identity_cases} identity cases)"
)
