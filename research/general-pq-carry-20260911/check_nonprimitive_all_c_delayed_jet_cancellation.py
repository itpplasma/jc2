from fractions import Fraction


def binomial(top, n):
    value = Fraction(1)
    for j in range(n):
        value *= top - j
        value /= j + 1
    return value


def coefficient(theta, n):
    value = binomial(Fraction(3, 2), n)
    if n >= 1:
        value -= Fraction(1, 2) / theta * binomial(theta, n - 1)
    if n >= 2:
        value += Fraction(1, 8) * binomial(2 * theta - Fraction(3, 2), n - 2)
    return value


checked = 0
for c in range(3, 13):
    for d_multiple in range(1, 4):
        d = c * d_multiple
        for Delta in range(1, 4):
            L = Fraction(d * Delta, c)
            for m in range(c + 1, 3 * c):
                if 2 * m >= 3 * c:
                    continue
                theta = Fraction(m, 2 * c)
                assert coefficient(theta, 2) == 0
                assert coefficient(theta, 3) == 0
                assert coefficient(theta, 4) == (
                    (8 * theta - 5) * (8 * theta - 7) / 384
                )

                s = (3 * c - m) * L
                assert (5 * c * L / s).numerator // (5 * c * L / s).denominator <= 3
                assert 4 * s > 5 * c * L
                assert 2 * c * L - s == (m - c) * L
                assert 2 * m - 3 * c < 0
                checked += 1

assert checked == 270
print("nonprimitive all-c delayed jet cancellation: exact replay passed")
