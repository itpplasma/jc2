"""Exact orbit replay for full-element Kummer stabilizer descent."""

from math import gcd

from sympy import I, cancel, symbols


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

    print("full Kummer stabilizer descent: exact orbit replay passed")
    print("N=4 cases: stabilizer/orbit sizes (2,2), (1,4), (1,4)")
    print("source-invariant hostile example: Pi_0=w, Pi_2=Y^6")
    print("finite Laurent support and exact rational-tail actions both checked")


if __name__ == "__main__":
    main()
