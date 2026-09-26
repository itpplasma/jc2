#!/usr/bin/env python3
"""Direct c=0 source substitution oracle using finite Laurent maps only."""
from fractions import Fraction

# Each coefficient is a pair (constant, kappa coefficient), in Q[kappa].
def add_poly(dst, src, scale=1):
    for degree, (const, kap) in src.items():
        old = dst.get(degree, (Fraction(0), Fraction(0)))
        dst[degree] = (old[0] + scale * const, old[1] + scale * kap)
    return {d: pair for d, pair in dst.items() if pair != (0, 0)}

def direct_h0(source_coefficients):
    """Set s=1/u, t=(c-1/u)u^3, then take the c^0 coefficient."""
    out = {}
    for t_degree, source_poly in source_coefficients.items():
        for s_degree, coefficient in source_poly.items():
            # At c=0, t=-u^2, so s^a*t^m maps to (-1)^m*u^(2m-a).
            exponent = 2*t_degree - s_degree
            scale = -1 if t_degree % 2 else 1
            old = out.get(exponent, (Fraction(0), Fraction(0)))
            out[exponent] = (old[0] + scale*coefficient[0],
                             old[1] + scale*coefficient[1])
    return {e: x for e, x in out.items() if x != (0, 0)}

P = {
    0: {1: (Fraction(0), Fraction(1))},
    1: {2: (Fraction(1), Fraction(0))},
    3: {4: (Fraction(1), Fraction(0)), 3: (Fraction(-2), Fraction(0)),
        2: (Fraction(1), Fraction(0))},
    4: {8: (Fraction(1), Fraction(0)), 7: (Fraction(-2), Fraction(0)),
        6: (Fraction(1), Fraction(0))},
}
Q = {
    0: {0: (Fraction(0), Fraction(1)), 1: (Fraction(0), Fraction(-1))},
    1: {2: (Fraction(1), Fraction(0)), 1: (Fraction(-2), Fraction(0)),
        0: (Fraction(1), Fraction(0))},
    4: {4: (Fraction(3, 8), Fraction(0)), 3: (Fraction(-9, 8), Fraction(0)),
        2: (Fraction(9, 8), Fraction(0)), 1: (Fraction(-3, 8), Fraction(0))},
    5: {7: (Fraction(3, 2), Fraction(0)), 6: (Fraction(-3), Fraction(0)),
        5: (Fraction(3, 2), Fraction(0))},
    6: {12: (Fraction(1), Fraction(0)), 11: (Fraction(-3), Fraction(0)),
        10: (Fraction(3), Fraction(0)), 9: (Fraction(-1), Fraction(0))},
}

expected = {
    "P": {-1: (Fraction(0), Fraction(1)), 4: (Fraction(-1), Fraction(0)),
          3: (Fraction(2), Fraction(0)), 1: (Fraction(-2), Fraction(0))},
    "Q": {-1: (Fraction(0), Fraction(-1)), 0: (Fraction(0), Fraction(1)),
          7: (Fraction(-3, 8), Fraction(0)), 6: (Fraction(9, 8), Fraction(0)),
          5: (Fraction(-21, 8), Fraction(0)), 4: (Fraction(27, 8), Fraction(0)),
          3: (Fraction(-5, 2), Fraction(0)), 2: (Fraction(2), Fraction(0)),
          1: (Fraction(-1), Fraction(0))},
}
for name, coeffs in (("P", P), ("Q", Q)):
    row = direct_h0(coeffs)
    assert row == expected[name], (name, row, expected[name])
    print(f"{name}: direct substitution gives {row[-1][1]}*kappa/u plus polynomial terms")
