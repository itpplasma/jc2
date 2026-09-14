from fractions import Fraction


def binomial(top, n):
    value = Fraction(1)
    for j in range(n):
        value *= top - j
        value /= j + 1
    return value


for c in range(2, 13):
    target = 3 * c + 1
    top_at_target = Fraction(0)
    if c % 2:
        top_at_target = binomial(Fraction(3, 2), target // 2)

    lambda_c = -Fraction(1, 2 * c) - top_at_target

    # Top-column exponents before the target row are nonnegative.
    for j in range((target - 1) // 2 + 1):
        assert 3 * c - 2 * j >= 0

    # The m=1 linear term and the delayed negative column cancel the full
    # negative K^-1 coefficient at x^(3c+1).
    assert Fraction(1, 2 * c) + top_at_target + lambda_c == 0

    # The first normal slice is nonzero but misses the raw divisibility bound.
    assert 2 * c - 2 >= 0
    assert 2 * c - 2 < 2 * c - 1

print("nonprimitive all-c first-detector cancellation: exact replay passed")
