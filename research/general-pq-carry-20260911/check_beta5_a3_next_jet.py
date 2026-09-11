#!/usr/bin/env python3
"""Exact coefficient replay for the beta5 a=3 next-jet identity."""

import sympy as sp

x, w = sp.symbols("x w")
G, h, n, m, q, k, r = [sp.Function(name)(w) for name in "G h n m q k r".split()]
Hhat = G + x * h
Nhat = x * n + x**2 * m
Qhat = x**2 * q + x**3 * k
Rhat = x**3 * r
square = sp.expand(Nhat**2 - Hhat * Qhat - Rhat)

assert sp.expand(square).coeff(x, 2) == n**2 - G * q
assert sp.expand(square).coeff(x, 3) == 2 * n * m - G * k - h * q - r
print("beta5 a=3 next jet: exact replay passed")
