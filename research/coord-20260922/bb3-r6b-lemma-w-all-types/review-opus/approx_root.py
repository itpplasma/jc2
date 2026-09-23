"""Reviewer check: level a2 = deg_t G(p,q) with G the approximate square root (in Y) of the monic
minimal equation F(x,Y) of q over C(p); AM/CAP-SI predict deg = 20 - j (j = 3 here, so 17).
Since G(p(t),q(t)) is a nonzero polynomial in t, a2 = 20 - j >= 1 for every birational (4,10) curve."""
import sympy as sp
t, x, Y = sp.symbols('t x Y')
from cusp_oracle_data import curves
for N, (A, B, qs) in curves.items():
    p = t**2 + A*t**3 + B*t**4; q = sp.sympify(qs, locals={'t': t})
    F = sp.Poly(sp.resultant(p - x, q - Y, t), Y)
    F = sp.Poly(sp.expand(F.as_expr() / F.LC()), Y)
    a = [F.coeff_monomial(Y**k) for k in (3, 2)]
    b1 = a[0] / 2; b0 = sp.expand((a[1] - b1**2) / 2)
    G = Y**2 + b1*Y + b0
    Gt = sp.Poly(sp.expand(G.subs({x: p, Y: q})), t)
    print(f"N={N}: deg_Y F={F.degree()}, deg_t G(p,q) = {Gt.degree()}")
