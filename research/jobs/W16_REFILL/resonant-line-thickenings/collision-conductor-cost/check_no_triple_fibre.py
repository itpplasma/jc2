"""Exact check that the resonant parametrization has no triple affine fibre.

Uses only rational coefficients.  Saturating by the Vandermonde means the
three parameters are pairwise distinct; the unit Groebner basis then rules out
three distinct parameters with the same (p,q)-image.
"""
import sympy as sp

t, u, v, w = sp.symbols("t u v w")

def p(x):
    return x**4 + x**3 - x + sp.Rational(31, 64)

def q(x):
    return (x**6 + sp.Rational(3, 2) * x**5 + sp.Rational(3, 8) * x**4
            - sp.Rational(25, 16) * x**3 + x / 16)

pair_eqs = []
for x, y in ((t, u), (t, v), (u, v)):
    pair_eqs.extend((sp.cancel((p(x) - p(y)) / (x - y)),
                     sp.cancel((q(x) - q(y)) / (x - y))))

vandermonde = (t - u) * (t - v) * (u - v)
basis = sp.groebner(pair_eqs + [w * vandermonde - 1], t, u, v, w,
                    order="lex")
assert len(basis.polys) == 1 and basis.polys[0].as_expr() == 1
print("No three pairwise-distinct parameters have the same affine image.")
