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

    print("full Kummer stabilizer descent: exact orbit replay passed")
    print("N=4 cases: stabilizer/orbit sizes (2,2), (1,4), (1,4)")
    print("finite Laurent support and exact rational-tail actions both checked")


if __name__ == "__main__":
    main()
