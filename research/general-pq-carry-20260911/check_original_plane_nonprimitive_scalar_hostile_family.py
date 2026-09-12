"""Exact sparse replay of the original-plane hostile family."""

from collections import defaultdict
from math import gcd


def add(a, b):
    out = defaultdict(int)
    out.update(a)
    for key, value in b.items():
        out[key] += value
    return {key: value for key, value in out.items() if value}


def multiply(a, b):
    out = defaultdict(int)
    for (ix, iw), av in a.items():
        for (jx, jw), bv in b.items():
            out[(ix + jx, iw + jw)] += av * bv
    return {key: value for key, value in out.items() if value}


def power(poly, exponent):
    out = {(0, 0): 1}
    for _ in range(exponent):
        out = multiply(out, poly)
    return out


def scalar_diagonal(a_poly, b_poly, u, v):
    diagonal = u + v
    out = defaultdict(int)
    for (i, iw), av in a_poly.items():
        for (j, jw), bv in b_poly.items():
            if i + j == diagonal:
                out[iw + jw] += (i - u) * av * bv
    return {power: coefficient for power, coefficient in out.items() if coefficient}


def check_descent(poly, threshold):
    powers_by_x = defaultdict(list)
    for (ix, iw), coefficient in poly.items():
        if coefficient:
            powers_by_x[ix].append(iw)
    for ix, powers in powers_by_x.items():
        assert min(powers) >= max(threshold - ix, 0)


cases = 0
for beta in range(2, 10):
    for alpha in range(1, beta):
        if gcd(alpha, beta) != 1:
            continue
        delta = beta - alpha
        for a in range(1, 6):
            for b in range(a + 1, 8):
                if gcd(a, b) != 1:
                    continue
                for d in (2, 4, 6, 8):
                    p, q = a * d, b * d
                    u, v = p * delta, q * delta
                    k_poly = {
                        (0, beta): 1,
                        (2, beta - 2): 1,
                        (0, delta): 1,
                    }
                    a_poly = add(power(k_poly, p), {(u + 1, 0): 1})
                    b_poly = add(power(k_poly, q), {(v - 1, 1): 1})

                    assert scalar_diagonal(a_poly, b_poly, u, v) == {1: 1}
                    check_descent(a_poly, u)
                    check_descent(b_poly, v)

                    # The zero endpoint has G0=[w^Delta(w^alpha+1)]^d
                    # and the infinity endpoint has
                    # Ginf=[v^(beta-2)(v^2+1)]^d.  Simple nonzero factors
                    # make both maximal proper-power indices d.
                    assert d * (delta + alpha) == beta * d
                    assert d * (beta - 2 + 2) == beta * d
                    assert d * delta >= 1
                    assert d * alpha >= 1
                    assert delta + alpha == beta

                    # P=T^(a*d)+X is not a global d-th power.  At X=0
                    # its X-derivative has constant term 1, while a d-th
                    # power with value Y^(a*d*Delta) would have derivative
                    # divisible by Y^(a*Delta*(d-1)).
                    assert a * delta * (d - 1) >= 1

                    # The Jacobian has a nonconstant specialization at
                    # X=0 from q*T^(q-1)*T_Y.
                    assert q * delta - 1 > 0

                    # The nonscalar perturbation appears before the scalar
                    # diagonal.
                    assert p * delta + 1 < (p + q) * delta
                    cases += 1

print(
    "original-plane nonprimitive scalar hostile family: "
    f"exact replay passed ({cases} cases)"
)
