"""Exact orbit replay for full-element Kummer stabilizer descent."""

from math import gcd

from sympy import I, Rational, binomial, cancel, limit, series, symbols


def orbit_and_stabilizer(T, Y, N):
    orbit = []
    stabilizer = []
    for k in range(N):
        transformed = cancel(T.subs(Y, I**k * Y))
        if transformed == cancel(T):
            stabilizer.append(k)
        if transformed not in orbit:
            orbit.append(transformed)
    return orbit, stabilizer


def projection(T, Y, N, j):
    return cancel(
        sum(I ** (-j * k) * T.xreplace({Y: I**k * Y}) for k in range(N)) / N
    )


def main():
    Y = symbols("Y")
    N = 4

    cases = (
        (Y**6 + Y**2, (2, 2), (6, 2)),
        (Y**6 + Y**5, (1, 4), (6, 5)),
        (Y**2 + 1 / Y, (1, 4), (2, -1)),
    )
    for T, (stabilizer_size, orbit_size), support in cases:
        orbit, stabilizer = orbit_and_stabilizer(T, Y, N)
        assert len(stabilizer) == stabilizer_size
        assert len(orbit) == orbit_size
        assert len(stabilizer) * len(orbit) == N
        assert len(stabilizer) == gcd(N, *support)

    # The even-support case descends to Y^2: both A=Y^4 and T=Y^6+Y^2
    # are invariant under Y -> -Y, while Y itself is not.
    T_even = Y**6 + Y**2
    assert cancel(T_even.subs(Y, -Y) - T_even) == 0
    assert cancel(Y.subs(Y, -Y) - Y) == -2 * Y

    # Independent source-root action: x=z^2, w=z*t, (z,t)->(-z,-t).
    z, t, w = symbols("z t w")
    source_T = w + Y**6
    source_chart = source_T.subs(w, z * t)
    source_transformed = source_chart.subs({z: -z, t: -t})
    assert cancel(source_transformed - source_chart) == 0
    deck_values = [cancel(source_T.subs(Y, I**k * Y)) for k in range(N)]
    pi_0 = cancel(sum(deck_values) / N)
    pi_2 = cancel(sum((-1) ** k * deck_values[k] for k in range(N)) / N)
    assert pi_0 == w
    assert pi_2 == Y**6

    # Hostile family: regular on the affine Kummer curve, but with an
    # infinite negative Laurent tail on one selected infinity branch.
    N, m, d, L = 4, 1, 2, 3
    x, u, z = symbols("x u z")
    Q = sum(binomial(-Rational(m, N), ell) * u**ell for ell in range(L + 1))
    T_hostile = (Y**m * x ** (N * d * L) * Q.subs(u, x ** (-N * d))).expand()
    assert T_hostile.as_poly(x, Y) is not None
    assert cancel(T_hostile.xreplace({Y: I * Y}) - I * T_hostile) == 0
    infinity_branch = T_hostile.xreplace(
        {x: 1 / u, Y: u ** (-d) * (1 + u ** (N * d)) ** Rational(1, N)}
    )
    infinity_series = series(
        infinity_branch, u, 0, d * (N - m) + 1
    ).removeO().expand()
    assert infinity_series.coeff(u, -(N * d * L + d * m)) == 1
    assert infinity_series.coeff(u, d * (N - m)) == -binomial(
        -Rational(m, N), L + 1
    )
    zero_branch = T_hostile.xreplace(
        {Y: (1 + x ** (N * d)) ** Rational(1, N)}
    )
    assert limit(zero_branch, x, 0) == binomial(-Rational(m, N), L)
    # x=z^2 and (z,t)->(-z,-t), with Y fixed, is a commuting source lift.
    assert cancel(T_hostile.xreplace({x: z**2}).subs(z, -z) - T_hostile.xreplace({x: z**2})) == 0
    assert projection(T_hostile, Y, N, m) == T_hostile

    # Genuine rational Laurent tail: endpoint regularity without affine pole
    # cancellation leaves its nontrivial character intact.
    R = Y / (1 - Y**N) ** 3
    assert cancel(R.xreplace({Y: I * Y}) - I * R) == 0
    assert series(R, Y, 0, 6).removeO().expand().coeff(Y, 1) == 1
    assert series(R.xreplace({Y: 1 / u}), u, 0, 12).removeO().expand().coeff(u, 11) == -1
    assert cancel(projection(R, Y, N, 1) - R) == 0
    assert (1 - Y**N).subs(Y, 1) == 0
    assert Y.subs(Y, 1) != 0

    print("full Kummer stabilizer descent: exact orbit replay passed")
    print("N=4 cases: stabilizer/orbit sizes (2,2), (1,4), (1,4)")
    print("source-invariant hostile example: Pi_0=w, Pi_2=Y^6")
    print("regular-on-affine hostile tail: N=4,m=1,d=2,L=3, first infinity tail x^-6")
    print("rational hostile tail: Y/(1-Y^4)^3, Pi_1=R, affine poles retained")
    print("finite Laurent support and exact rational-tail actions both checked")


if __name__ == "__main__":
    main()
