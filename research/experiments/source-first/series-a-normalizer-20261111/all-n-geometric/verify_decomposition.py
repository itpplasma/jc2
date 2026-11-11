# Symbolic check of the even/odd (symmetric + shear) decomposition of a cubic-quadratic pair
#   P = a r w^3 + A2 w^2 + a U w + A0,  Q = b r w^2 + C0,   A2 = b r m(r),  C0' = -b V.
# Claims checked (U, V, m, alpha arbitrary polynomials with symbolic coefficients):
#  (1) P = Pm + Pp with Pm = a w (r w^2 + U) odd in w, Pp = alpha(r) + m(r) Q, alpha = A0 - m C0.
#  (2) J(Pm,Q) = a b [ -r w^4 + (2 r U' - U + 3 r V) w^2 + U V ]              (even in w)
#      J(Pp,Q) = 2 b r w ( alpha' + m' Q )                                     (odd in w)
#  (3) with beta := b r m'/(2a) and alpha' := a beta (2 r beta^2 + 1)/r - m' C0 the odd part equals the
#      odd part of -a b ( r (w-beta)^4 + (w-beta)^2 - 1 ), and the even part of that quartic is
#      r w^4 + (6 g + 1) w^2 + (g^2 + g)/r - 1 with g = r beta^2.
#  (4) (I),(II) for (U,V,g) imply (III): 3 (K^2 - K - r) = 2 U (r U - r)',  K = U - g
#      (identity: 3(K^2-K-r) - 2U(rU-r)' = -U*dII + 3*r*dI with dI, dII the defects below).
#  (5) Jacobian of the symmetrised map (r,W) -> (Pm^2, Q), W = w^2.
import sympy as sp
r, w, a, b = sp.symbols('r w a b')
def poly(name, lo, hi): return sum(sp.Symbol('%s%d' % (name, k)) * r**k for k in range(lo, hi + 1))
U = 1 + poly('u', 1, 3); V = poly('v', 0, 2); m = poly('m', 0, 2); alpha = poly('al', 0, 4)
C0 = -b * sp.integrate(V, r) + sp.Symbol('c00')
Q = b * r * w**2 + C0
Pm = a * w * (r * w**2 + U)
Pp = alpha + m * Q
P = sp.expand(Pm + Pp)
J = lambda f, g_: sp.expand(sp.diff(f, r) * sp.diff(g_, w) - sp.diff(f, w) * sp.diff(g_, r))
# (1) shape
Pw = sp.Poly(P, w)
print('(1) w^3 coeff = a r:', sp.expand(Pw.coeff_monomial(w**3) - a * r) == 0,
      '; w^2 coeff = b r m:', sp.expand(Pw.coeff_monomial(w**2) - b * r * m) == 0,
      '; w coeff = a U:', sp.expand(Pw.coeff_monomial(w) - a * U) == 0)
# (2)
ev = a * b * (-r * w**4 + (2 * r * sp.diff(U, r) - U + 3 * r * V) * w**2 + U * V)
od = 2 * b * r * w * (sp.diff(alpha, r) + sp.diff(m, r) * Q)
print('(2) J(Pm,Q) even formula:', sp.expand(J(Pm, Q) - ev) == 0, '; J(Pp,Q) odd formula:', sp.expand(J(Pp, Q) - od) == 0)
# (3)
m3 = poly('m', 0, 3)
beta = sp.expand(b * r * sp.diff(m3, r) / (2 * a))
g = sp.expand(r * beta**2)
alpha_p = sp.expand(a * beta * (2 * r * beta**2 + 1) / r - sp.diff(m3, r) * C0)
od3 = sp.expand(2 * b * r * w * (alpha_p + sp.diff(m3, r) * Q))
jq = sp.expand(r * (w - beta)**4 + (w - beta)**2 - 1)
jq_odd = sp.expand((jq - jq.subs(w, -w)) / 2); jq_even = sp.expand((jq + jq.subs(w, -w)) / 2)
print('(3) odd part matches:', sp.expand(od3 + a * b * jq_odd) == 0,
      '; even part of quartic:', sp.expand(jq_even - (r * w**4 + (6 * g + 1) * w**2 + sp.cancel((g**2 + g) / r) - 1)) == 0)
# (4)
gg = poly('g', 1, 3)
K = U - gg
dI = sp.expand(r * U * V - (r - gg - gg**2))                              # r*(I)
dII = sp.expand(2 * r * sp.diff(U, r) - U + 3 * r * V + 6 * gg + 1)       # (II)
III = sp.expand(3 * (K**2 - K - r) - 2 * U * sp.diff(r * U - r, r))
print('(4) III = 3*dI - U*dII :', sp.expand(III - (3 * dI - U * dII)) == 0)
# (5)
W = sp.Symbol('W')
s_ = a**2 * W * (r * W + U)**2; q_ = b * r * W + C0
Jb = sp.expand(sp.diff(s_, r) * sp.diff(q_, W) - sp.diff(s_, W) * sp.diff(q_, r))
target = sp.expand(a**2 * b * (r * W + U) * (-r * W**2 + (2 * r * sp.diff(U, r) - U + 3 * r * V) * W + U * V))
print('(5) Jacobian of (Pm^2,Q) in (r,W):', sp.expand(Jb - target) == 0)
