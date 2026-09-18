#!/usr/bin/env python3
"""Exact combinatorial checks for note 25 simple-root filtration."""

from itertools import product
import sympy as sp


def p_ord(n):
    return max(0, 3 - n // 5)


def h_ord(n):
    return 1 - n // 5


# 1. Literal monomial support formula agrees with ceil((15-n)/5), truncated at zero.
for n in range(0, 80):
    ceil_formula = max(0, -((n - 15) // 5))  # ceil((15-n)/5)
    assert p_ord(n) == ceil_formula

# 2. Floor subadditivity needed by the cube-root induction.
for n in range(0, 37):
    for a in range(n + 1):
        for b in range(n - a + 1):
            d = n - a - b
            assert a // 5 + b // 5 + d // 5 <= n // 5
            assert h_ord(a) + h_ord(b) + h_ord(d) >= 3 - n // 5

# 3. Every endpoint dependent mode has local order at least -2.
for k in range(8):
    m = 5 - k
    N = 36 - 5 * k
    bound = m - N // 5
    assert bound == -2

# 4. Sensitivity exponent is independent of k and late bands n>=22 are regular.
for n in range(0, 37):
    Q = (36 - n) // 5
    expected = 2 - Q
    for k in range(8):
        j = 36 - 5 * k - n
        if j < 0:
            continue
        m = 4 - k
        coeff_bound = m - j // 5
        after_c2 = coeff_bound - 2
        assert after_c2 == expected
    if n >= 22:
        assert expected >= 0

# 5. beta_5 mode cannot contribute to t^36 because h^0=1 occurs only at t^0.
assert 36 - 5 * 5 == 11
# derivative factor (5-k) also vanishes identically at k=5.
assert 5 - 5 == 0

# 6. Exact inverse-series coefficients needed for beta_6,beta_7.
t = sp.symbols("t")
c, h1, h2, h3, h4, h5, h6 = sp.symbols("c h1 h2 h3 h4 h5 h6", nonzero=True)
h = c + h1*t + h2*t**2 + h3*t**3 + h4*t**4 + h5*t**5 + h6*t**6
inv1 = sp.series(1/h, t, 0, 7).removeO().expand()
inv2 = sp.series(1/h**2, t, 0, 2).removeO().expand()
coef6 = sp.expand(inv1.coeff(t, 6))
coef1m2 = sp.expand(inv2.coeff(t, 1))
assert sp.simplify(coef1m2 + 2*h1/c**3) == 0

# In coef6, the only h5/h6 terms are -h6/c^2 + 2 h1 h5/c^3.
hi = sp.expand(coef6.coeff(h6) * h6 + coef6.coeff(h5) * h5)
assert sp.simplify(hi - (-h6/c**2 + 2*h1*h5/c**3)) == 0

print("F2 simple-root filtration: 6/6 PASS")
