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


def poly_add(*polys):
    out = {}
    for poly in polys:
        for exponent, value in poly.items():
            out[exponent] = out.get(exponent, Fraction(0)) + value
    return {e: v for e, v in out.items() if v}


def poly_scale(poly, value):
    return {e: value * v for e, v in poly.items() if value * v}


def poly_mul(left, right):
    out = {}
    for (i, j), left_value in left.items():
        for (k, ell), right_value in right.items():
            exponent = (i + k, j + ell)
            out[exponent] = out.get(exponent, Fraction(0)) + left_value * right_value
    return {e: v for e, v in out.items() if v}


def poly_power(poly, exponent):
    result = {(0, 0): Fraction(1)}
    for _ in range(exponent):
        result = poly_mul(result, poly)
    return result


def poly_dx(poly):
    return {
        (i - 1, j): i * value
        for (i, j), value in poly.items()
        if i * value
    }


def poly_dw(poly):
    return {
        (i, j - 1): j * value
        for (i, j), value in poly.items()
        if j * value
    }


def poly_xdx(poly):
    return {
        (i, j): i * value
        for (i, j), value in poly.items()
        if i * value
    }


def weighted_bracket(c, m, L, K_degree, F_coefficients):
    s = (3 * c - m) * L
    K = {(0, K_degree): Fraction(1)}
    top = poly_power(K, 2 * c)
    z = {(s, K_degree * (m - 3 * c)): Fraction(1)}
    A = poly_add(top, poly_mul(top, z))

    B = {}
    for n, coefficient_value in enumerate(F_coefficients):
        exponent = (n * s, K_degree * (3 * c + n * (m - 3 * c)))
        B[exponent] = B.get(exponent, Fraction(0)) + coefficient_value

    u = 2 * c * L
    v = 3 * c * L
    return poly_add(
        poly_mul(poly_add(poly_xdx(A), poly_scale(A, -u)), poly_dw(B)),
        poly_scale(
            poly_mul(poly_dw(A), poly_add(poly_xdx(B), poly_scale(B, -v))),
            -1,
        ),
    )


# The delayed ansatz has zero weighted hatted bracket for arbitrary formal F,
# not merely through its scalar-depth negative-tail rows.
for c, m, L in ((3, 4, 1), (3, 4, 2), (4, 5, 1), (6, 8, 3), (8, 11, 2)):
    for K_degree in (1, 2, 3):
        for coefficients in (
            [Fraction(1), Fraction(2), Fraction(-3), Fraction(5)],
            [coefficient(Fraction(m, 2 * c), n) for n in range(7)],
        ):
            assert weighted_bracket(c, m, L, K_degree, coefficients) == {}, (
                c,
                m,
                L,
                K_degree,
            )

print("nonprimitive all-c delayed jet cancellation: exact replay passed")
