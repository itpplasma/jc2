"""Exact elimination on the fixed line pair from collision-full-support-control."""
import sympy as S

x, y = S.symbols("x y")
p = lambda z: z**4 + z**3 - z + S.Rational(31, 64)
q = lambda z: (
    z**6 + S.Rational(3, 2) * z**5 + S.Rational(3, 8) * z**4
    - S.Rational(25, 16) * z**3 + z / S.Integer(16)
)

# These are the exact divided differences; saturation by x-y defines the
# off-diagonal collision scheme after localizing at x-y.
F = S.cancel((p(x) - p(y)) / (x - y))
G = S.cancel((q(x) - q(y)) / (x - y))
# D differs from this numerator only by the invertible factor -(x-y)^-2.
E = S.diff(p(x), x) * S.diff(q(y), y) - S.diff(q(x), x) * S.diff(p(y), y)

basis = S.groebner([F, G, E], x, y, order="lex", domain=S.QQ)
assert len(basis.polys) == 1 and basis.polys[0].as_expr() == 1
print("Groebner basis of (F,G,E) over QQ: [1]")
print("Therefore no complex pair (x,y), diagonal or off-diagonal, solves F=G=E=0.")
