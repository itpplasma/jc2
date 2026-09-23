"""Independent geometric oracle (bb2) for (I1'), M.cl(A_2)=L and (E1') in the general form
delta = chi(X) + sum a_q, on an explicit finite map with Y=C^2 smooth, f=1:
F^(z,w)=(z^3+wz, w) (Whitney fold cusp), C1 = discriminant cusp 4y^3+27x^2=0, M = Crit = {w=-3z^2} (e=2),
X = C^2 - M (chi 0), C2 = tangent line y=x-1 at (-2,-3) (tangency i=2 plus one transverse point).
Everything is recomputed from the map: intersection numbers by exact resultant/Groebner counts, fibre points exactly."""
import sympy as sp
z, w, x, y = sp.symbols('z w x y')
Fx, Fy = z**3 + w*z, w
c1 = 4*y**3 + 27*x**2; c2 = y - x + 1
P1 = sp.expand(c1.subs({x: Fx, y: Fy})); P2 = sp.expand(c2.subs({x: Fx, y: Fy}))
crit = w + 3*z**2
print('F^*C1 factors:', sp.factor_list(P1)); print('F^*C2 factors:', sp.factor_list(P2))
res = [f for f, m in sp.factor_list(P1)[1] if sp.simplify(f/crit) != 1 and sp.Poly(f, z, w).total_degree() > 0 and sp.rem(f, crit, z) != 0][0]
def inum(f, g):  # global affine intersection count with multiplicity (all points affine here)
    return _vdim(sp.groebner([f, g], z, w, order='grevlex'))
def _vdim(G):  # dimension of C[z,w]/I via standard monomials (grevlex)
    lead = [sp.Poly(g, z, w).monoms(order='grevlex')[0] for g in G.exprs]
    cnt = 0
    for i in range(40):
        for j in range(40):
            if not any(i >= a and j >= b for a, b in lead): cnt += 1
    return cnt
L = sp.Poly(sp.resultant(c1, c2, y), x).degree()
mu, e, d1 = 3, 2, 1          # d1 = deg(Res -> C1); d2 = mu (C2 not in branch locus)
d2 = 3; delta = d1 + d2 - mu
print('L =', L, 'delta =', delta)
print('cl(A1).cl(A2) =', inum(res, P2), ' L*delta =', L*delta)
print('M.cl(A2)      =', inum(crit, P2), ' L =', L)
print('M.cl(A1)      =', inum(crit, res), '(informational, not claimed: M meets its own retained sheet only at the cusp Z-point)')
# fibre data over the special points p: cusp (0,0), tangency (-2,-3), transverse (1/4,-3/4)
pts = {'cusp': (0, 0), 'tan': (-2, -3), 'tr': (sp.Rational(1, 4), sp.Rational(-3, 4))}
chiX = 0; sum_a = 0; E1 = 0
for nm, (px, py) in pts.items():
    sols = sp.solve([Fx - px, Fy - py], [z, w], dict=True)
    nX = sum(1 for s in sols if sp.simplify(crit.subs(s)) != 0)
    print(f'  {nm}: preimages {[(s[z], s[w]) for s in sols]}  n_p={nX}')
    E1 += nX
# a_q at the cusp: points over a nearby smooth point of C1 inside the small ball, minus e
s0 = sp.Rational(1, 100); qx, qy = -2*s0**3, -3*s0**2
near = sp.Poly(sp.expand((z**3 + qy*z - qx)), z).nroots()
a_cusp = sum(1 for r in near if abs(r) < 0.1) - e
print('local degree at cusp over a nearby C1 point:', sum(1 for r in near if abs(r) < 0.1), ' a_cusp =', a_cusp)
# raw (E1): chi(X) = mu chi(A2-D) + d1 chi(C1-P) + d2 chi(C2-P) + sum n_p ; C1 cuspidal (chi 1), C2 line (chi 1), #(C1 n C2)=2
chiD = 1 + 1 - 2; raw = mu*(1 - chiD) + d1*(1 - 3) + d2*(1 - 2) + E1
print('raw (E1) value =', raw, ' chi(X) =', chiX, '| delta - sum a =', delta - a_cusp)
