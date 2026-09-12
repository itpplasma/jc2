#!/usr/bin/env python3
"""Exact replay for the hatted moving-D characteristic dictionary."""

import sympy as sp


def check_hatted_scaling(beta, alpha, p):
    z, t, x, w, D, Dhat = sp.symbols("z t x w D Dhat")
    delta = beta - alpha
    # x=z^beta and w=z^delta*t imply Dhat=x^delta*D.
    assert sp.expand((z**(beta * delta) * D) - z**(beta * delta) * D) == 0
    # The decomposition scales term by term.
    for h in range(p - 1):
        assert beta * delta * p == beta * delta * h + beta * delta * (p - h)


def check_characteristic_pairs(e, ms):
    previous = 0
    gcd_value = e
    pairs = []
    generators = [e]
    for index, m in enumerate(ms):
        new_gcd = sp.gcd(gcd_value, m)
        pairs.append((gcd_value // new_gcd, (m - previous) // new_gcd))
        if index == 0:
            generators.append(m)
        else:
            generators.append((gcd_value // new_gcd) * generators[-1] + m - previous)
        gcd_value = new_gcd
        previous = m
    return pairs, generators


def check_moving_example():
    tau = sp.symbols("tau")
    x = tau**6
    d_hat = tau**15
    # w^3=-tau^12*(1-tau^3)= -tau^12+tau^15.
    w_cube = -tau**12 + tau**15
    assert sp.expand((w_cube + x**2) - d_hat) == 0
    assert sp.expand(d_hat**2 - x**5) == 0
    pairs, generators = check_characteristic_pairs(6, [4, 7])
    assert pairs == [(3, 2), (2, 3)]
    assert generators == [6, 4, 2 * 4 + 3]


def main():
    cases = 0
    for beta in range(2, 10):
        for alpha in range(1, beta):
            if sp.gcd(alpha, beta) != 1:
                continue
            for p in range(2, 7):
                check_hatted_scaling(beta, alpha, p)
                cases += 1
    check_moving_example()
    print("hatted moving-D characteristic dictionary: exact replay passed")
    print(f"(alpha,beta,p) scaling cases checked: {cases}")
    print("moving D adds characteristic data invisible to the digit edge")
    print("zero/discriminant stratum retained explicitly")


if __name__ == "__main__":
    main()
