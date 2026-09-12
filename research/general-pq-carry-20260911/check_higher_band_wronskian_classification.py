from fractions import Fraction


def lambda_for(m, n):
    if n == 27 * m:
        raise ValueError("degenerate denominator")
    return Fraction(-200 * (n + 3 * m), 3 * (27 * m - n))


for m in range(1, 8):
    for n in range(0, 10):
        if n == 27 * m:
            continue
        coefficient = ((200 - 3 * lambda_for(m, n)) * n
                       + 3 * m * (200 + 27 * lambda_for(m, n)))
        assert coefficient == 0

# A beta=5 source-compatible monomial instance: alpha=1, u=z, h2=z^2.
# Here U=u^3=z^3, so the Wronskian equation uses the exponent 3*m.
alpha, m, n = 1, 1, 2
assert (3 * m - 3 * alpha) % 5 == 0
assert (n - 2 * alpha) % 5 == 0

# Degenerate A=0 stratum: U and L constant leaves h2 unconstrained by (3).
assert 200 * 1 - 3 * Fraction(200, 3) == 0
assert 200 * 0 + 27 * 0 == 0

print("higher-band Wronskian classification: exact replay passed")
