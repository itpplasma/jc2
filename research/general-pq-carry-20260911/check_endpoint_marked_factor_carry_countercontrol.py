#!/usr/bin/env python3
"""Exact hostile control for coefficientwise marked-factor divisibility."""


def add(a, b):
    out = [0] * max(len(a), len(b))
    for i, value in enumerate(a):
        out[i] += value
    for i, value in enumerate(b):
        out[i] += value
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def scale(a, c):
    return [c * value for value in a]


def multiply(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, left in enumerate(a):
        for j, right in enumerate(b):
            out[i + j] += left * right
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def power(a, n):
    out = [1]
    for _ in range(n):
        out = multiply(out, a)
    return out


def monomial(degree, coefficient=1):
    return [0] * degree + [coefficient]


for beta in range(3, 13):
    H = add(monomial(beta), monomial(1))
    G1 = [1]
    G0 = monomial(1, -1)

    reconstructed = add(power(H, 3), add(multiply(G1, H), G0))
    direct = add(power(H, 3), monomial(beta))
    marked = add(power(H, 3), monomial(beta))

    assert reconstructed == direct == marked
    assert len(reconstructed) - 1 == 3 * beta
    assert all(coefficient == 0 for coefficient in reconstructed[:3])
    assert reconstructed[3] != 0
    assert len(G1) - 1 < beta
    assert len(G0) - 1 < beta
    assert G1[0] != 0  # w^2 does not divide G1
    assert G0[1] != 0  # w^3 does not divide G0
    assert add(multiply(G1, H), G0) == monomial(beta)


for d in range(2, 7):
    for beta in range(d + 1, d + 7):
        H = monomial(beta)
        G0 = monomial(d)
        reconstructed = add(power(H, d), G0)

        assert len(reconstructed) - 1 == beta * d
        assert all(coefficient == 0 for coefficient in reconstructed[:d])
        assert reconstructed[d] != 0
        assert len(G0) - 1 == d < beta
        assert G0[d] != 0  # w^d divides G0, but G0 is nonzero


print("endpoint marked-factor carry countercontrol: exact replay passed")
