#!/usr/bin/env python3
"""Exact replay for the monomial-D one-active C0 closure."""

import sympy as sp


def gbinom(a, n):
    out = sp.Rational(1)
    for i in range(n):
        out *= a - i
        out /= i + 1
    return sp.factor(out)


def check_beta(beta):
    delta = beta - 1
    index = 3 * delta - 3
    carrier_factor = gbinom(sp.Rational(index, 4), delta)
    pre_factor = gbinom(sp.Rational(index, 4), delta - 1)

    if index % 4 == 0:
        assert carrier_factor == 0
        assert pre_factor == 0
    else:
        assert carrier_factor != 0
        assert pre_factor != 0

    phi_delta = 3 * delta + (delta + beta - 1) // beta
    phi_previous = 3 * (delta - 1) + (delta - 1 + beta - 1) // beta
    assert phi_delta - 4 == index
    assert phi_previous - 1 == index


def main():
    for beta in range(3, 101):
        check_beta(beta)
    print("monomial-D one-active C0 closure: exact replay passed")
    print("beta=3..100: carrier/pre-scalar index collision checked")
    print("multiple-of-four polynomial stratum retained")


if __name__ == "__main__":
    main()
