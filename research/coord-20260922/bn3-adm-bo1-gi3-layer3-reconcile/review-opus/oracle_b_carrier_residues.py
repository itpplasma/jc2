# Oracle B: extract a,b,c2 from the actual polynomial (corrected control),
# then residues over B=0 by exact Fraction Laurent series (no sympy.residue).
import sympy as sp
from fractions import Fraction as F
x, y, t, B = sp.symbols('x y t B')
Bx = x**3*y**2
S = x*(1-Bx) + (x**2*y)**3*(Bx-1)**2
P = sp.expand(S**2 - y + sp.Rational(3, 2)*x**4*y*(Bx-1)**4)
Pc = sp.expand(P.subs({x: B/t**2, y: t**3/B}))
lay = {k: sp.factor(Pc.coeff(t, k)) for k in (-6, -5, -4)}
print("layers t^-6,-5,-4:", lay)
a, b, c2 = lay[-6], lay[-5], lay[-4]
h = sp.cancel(b/(B**3*(B-1)**3)); j = sp.cancel(c2/(B**2*(B-1)**2))
print("h =", h, " j =", j)
# GI3 object: v3 = u^3(p2/6-p1^2/24), u^3=B^3(B-1)^2 (rational in B)
v3 = sp.cancel(B**3*(B-1)**2*(c2/a/6 - (b/a)**2/24))
print("v3 (GI3) =", v3, "; residue of v3/B at B=0:",
      sp.Poly(sp.expand(v3*B**3), B).coeff_monomial(B**3))  # [B^-1] of v3/B = [B^0] v3
# bo1 object: u*(p2/6-5p1^2/72) = w^2 B * (...), with w^6=(B-1)^2 -> w^-4 * R(B),
# R(B) = B*(B-1)^2*(p2/6-5p1^2/72)*... ; compute R = bo1/(w^2) * w^6/(B-1)^2 ... directly:
R = sp.cancel(B*(B-1)**2*(c2/a/6 - sp.Rational(5, 72)*(b/a)**2))  # bo1 = w^2*R/(B-1)^2 = w^-4 R
Rn = sp.Poly(sp.expand(R*B**5), B)          # R = Rn/B^5 (check)
assert sp.cancel(R*B**5 - Rn.as_expr()) == 0
# near B=0 on branch w0: w = w0 (1-B)^(1/3)*(-1)?  w^3=B-1 => w = w0*(1-B)^(1/3), w0^3=-1
# residue of w^-4 R/B dB at B=0 = w0^-4 [B^5] (1-B)^(-4/3) Rn(B)
def binom_series(al, n):
    c, out = F(1), []
    for k in range(n):
        out.append(c*(-1)**k); c = c*(al-k)/(k+1)
    return out
g = binom_series(F(-4, 3), 7)
rn = [F(int(Rn.coeff_monomial(B**k))) if Rn.coeff_monomial(B**k).is_Integer
      else F(str(Rn.coeff_monomial(B**k))) for k in range(7)]
res = sum(g[k]*rn[5-k] for k in range(6))  # R/B = Rn/B^6
print("bo1 residue at B=0 branch w0 = w0^-4 *", res, " (w0=-1:", res, ")")
