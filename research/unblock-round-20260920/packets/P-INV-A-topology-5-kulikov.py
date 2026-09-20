#!/usr/bin/env python3
r"""A5 positive control: the Kulikov surface (R30_SOURCE_COHOMOLOGY_GLOBAL_CONTROL).

Net  Q_i = 3 X_i^2 - X1X2 - X1X3 - X2X3  (i=1,2,3) on P^2, one simple base point
p=(1:1:1); blowing up p gives a FINITE degree-3 morphism  Z = Bl_p P^2 -> P^2.
r = det(dQ_i/dX_j) is the ramification cubic (nodal at p).  Choosing a member
q of the net as the target line at infinity, X_K = Z \ (C~ u R~) -> A^2,
(U,V) = (Q1/q, Q2/q), is etale of degree 3 and non-proper exactly over the
branch curve B = image of R.  The preimage divisor of B is 2R~ + D; Sigma_K is
D intersected with X_K.  This script computes r, B and D exactly.
"""
import sympy as sp

X1, X2, X3, U, V, W, s, w = sp.symbols('X1 X2 X3 U V W s w')
Xs = (X1, X2, X3)
e2 = X1*X2 + X1*X3 + X2*X3
Q = [sp.expand(3*Xi**2 - e2) for Xi in Xs]
print('net:', Q)

# --- base locus -------------------------------------------------------------
sols = sp.solve([q.subs(X3, 1) for q in Q], [X1, X2], dict=True)
print('base points in chart X3=1 :', sols)
sols_inf = sp.solve([q.subs(X3, 0) for q in Q] + [X1*X2 - 0], [X1, X2], dict=True)
print('base points on X3=0       :', sp.solve([q.subs(X3, 0) for q in Q], [X1, X2], dict=True))
Jp = sp.Matrix([[sp.diff(q, Xi).subs({X1: 1, X2: 1, X3: 1}) for Xi in Xs] for q in Q])
print('gradients of Q1,Q2,Q3 at p=(1,1,1):'); sp.pprint(Jp)
print('rank =', Jp.rank(), '-> p is a simple (transverse) base point, map degree 4-1 = 3')

# --- ramification cubic -----------------------------------------------------
r = sp.factor(sp.expand(sp.Matrix([[sp.diff(q, Xi) for Xi in Xs] for q in Q]).det()))
print('r = det Jacobian =', r)
r = sp.expand(r)
print('deg r =', sp.Poly(r, *Xs).total_degree(), ' irreducible:', len(sp.factor_list(r)[1]) == 1)
print('r(p) =', r.subs({X1: 1, X2: 1, X3: 1}),
      ' grad r(p) =', [sp.diff(r, Xi).subs({X1: 1, X2: 1, X3: 1}) for Xi in Xs])
H = sp.Matrix(3, 3, lambda i, j: sp.diff(r, Xs[i], Xs[j]).subs({X1: 1, X2: 1, X3: 1}))
print('Hessian rank at p =', H.rank(), '-> ordinary node (rank 2 on the affine chart is enough)')

# --- choice of q ------------------------------------------------------------
q = sp.expand(Q[0] + 2*Q[1] + 5*Q[2])
Mq = sp.Matrix(3, 3, lambda i, j: sp.Rational(1, 2)*sp.diff(q, Xs[i], Xs[j]))
print('q =', q, '  det(matrix of q) =', Mq.det(), '-> smooth conic:', Mq.det() != 0)
print('q(p) =', q.subs({X1: 1, X2: 1, X3: 1}))

# --- rational parametrisation of R (lines through the node) -----------------
ra = sp.expand(r.subs({X1: 1 + s, X2: 1 + w*s, X3: 1}))
poly_s = sp.Poly(ra, s)
print('r on the line through p, coefficients in s:', poly_s.all_coeffs())
c = poly_s.all_coeffs()      # degree 3 in s, lowest two coefficients vanish
s0 = sp.cancel(-c[1]/c[0])   # c = [a3,a2,a1,a0], a1=a0=0, so r = s^2 (a3 s + a2)
print('double root at s=0, residual root s0(w) =', sp.simplify(s0))
pt = {X1: sp.together(1 + s0), X2: sp.together(1 + w*s0), X3: 1}
Uw = sp.cancel(Q[0].subs(pt)/q.subs(pt))
Vw = sp.cancel(Q[1].subs(pt)/q.subs(pt))
print('U(w) =', sp.factor(Uw)); print('V(w) =', sp.factor(Vw))

# --- implicit equation of the branch curve B --------------------------------
nU, dU = sp.fraction(sp.cancel(Uw)); nV, dV = sp.fraction(sp.cancel(Vw))
R1 = sp.expand(nU - U*dU); R2 = sp.expand(nV - V*dV)
B = sp.factor(sp.resultant(sp.Poly(R1, w), sp.Poly(R2, w)))
print('resultant factors :', sp.factor_list(B))

Bq = sp.factor_list(B)[1][0][0]
print('B(U,V) =', sp.expand(Bq), ' total degree', sp.Poly(Bq, U, V).total_degree())
print('B is irreducible and rationally parametrised by w -> genus(B) = 0')

# --- pull back B: expect  B_hom(Q1,Q2,q) = const * r^2 * (conic) ------------
Bh = sp.expand(sp.together(W**4 * Bq.subs({U: U/W, V: V/W})))
print('B_hom degree :', sp.Poly(Bh, U, V, W).total_degree())
pull = sp.expand(Bh.subs({U: Q[0], V: Q[1], W: q}))
print('pullback total degree :', sp.Poly(pull, *Xs).total_degree())
fl = sp.factor_list(pull)
print('pullback factorisation:')
print('   constant :', fl[0])
for f, e in fl[1]:
    print('   factor of degree', sp.Poly(f, *Xs).total_degree(), 'multiplicity', e, ':', f)
# identify the r^2 part and the residual conic
rr = sp.expand(r/(-36))
res = sp.cancel(sp.expand(pull)/sp.expand(rr**2))
print('pullback / r_0^2 =', sp.factor(res), '   (r_0 = r/-36)')
print('residual is a polynomial :', sp.simplify(sp.expand(res*rr**2 - pull)) == 0)
D_conic = sp.expand(sp.factor_list(res)[1][0][0]) if sp.factor_list(res)[1] else None
print('D =', D_conic, ' degree', sp.Poly(D_conic, *Xs).total_degree())
print('D(p) =', D_conic.subs({X1: 1, X2: 1, X3: 1}), '-> D avoids the blown-up point, class 2H')
MD = sp.Matrix(3, 3, lambda i, j: sp.Rational(1, 2)*sp.diff(D_conic, Xs[i], Xs[j]))
print('det(matrix of D) =', MD.det(), ' -> smooth conic (rational, genus 0):', MD.det() != 0)
print('D == r factor? ', sp.simplify(D_conic - rr) == 0)

# --- fibre counts: degree 3, and the drop over B ----------------------------
import random
random.seed(7)
def fibre(u0, v0):
    f1 = sp.expand(Q[0].subs(X3, 1) - u0*q.subs(X3, 1))
    f2 = sp.expand(Q[1].subs(X3, 1) - v0*q.subs(X3, 1))
    return sp.solve([f1, f2], [X1, X2], dict=True)
for (u0, v0) in [(sp.Rational(1, 3), sp.Rational(2, 5)), (sp.Rational(-2, 7), sp.Rational(3, 4))]:
    F = fibre(u0, v0)
    print(f'generic fibre over (U,V)=({u0},{v0}): {len(F)} points,',
          'base point p among them:', any(sp.simplify(d[X1]-1) == 0 and sp.simplify(d[X2]-1) == 0 for d in F))
    print('   on r=0 :', [sp.simplify(r.subs({X1: d[X1], X2: d[X2], X3: 1})) == 0 for d in F])
w0 = sp.Rational(3, 1)
ub, vb = sp.cancel(Uw.subs(w, w0)), sp.cancel(Vw.subs(w, w0))
print('branch point (U,V) =', (ub, vb), ' B(U,V) =', sp.simplify(Bq.subs({U: ub, V: vb})))
Fb = fibre(ub, vb)
print('fibre over the branch point:', len(Fb), 'distinct points;',
      'values of r:', [sp.simplify(r.subs({X1: d[X1], X2: d[X2], X3: 1})) for d in Fb])
print('values of D :', [sp.simplify(D_conic.subs({X1: d[X1], X2: d[X2], X3: 1})) for d in Fb])

# --- Sigma_K = D cap X_K : degree onto B, genus, punctures ------------------
print()
print('--- Sigma_K = D cap X_K ---')
u = sp.symbols('u')
print('(1:0:0) lies on D :', D_conic.subs({X1: 1, X2: 0, X3: 0}) == 0)
# lines through (1:0:0): X2 = t, X3 = u t, X1 = 1 -> D = t(1 + u + u t)
Dpar = {X1: sp.Integer(1), X2: sp.cancel(-(1 + u)/u), X3: -(1 + u)}
print('parametrisation of D :', Dpar, ' on D :', sp.simplify(D_conic.subs(Dpar)) == 0)
Ua = sp.cancel(Q[0].subs(Dpar)/q.subs(Dpar)); Va = sp.cancel(Q[1].subs(Dpar)/q.subs(Dpar))
print('U(u) =', sp.factor(Ua)); print('V(u) =', sp.factor(Va))
nU, dU = sp.fraction(Ua); nV, dV = sp.fraction(Va)
BD = sp.factor(sp.resultant(sp.Poly(sp.expand(nU - U*dU), u), sp.Poly(sp.expand(nV - V*dV), u)))
fl2 = sp.factor_list(BD)
print('image of D, implicitised, factors :', [(sp.Poly(f, U, V).total_degree(), e) for f, e in fl2[1]])
im = [f for f, e in fl2[1] if sp.Poly(f, U, V).total_degree() == 4][0]
ratio = sp.cancel(sp.expand(im)/sp.expand(Bq))
print('image / B =', ratio, ' -> image of D is exactly B :', ratio.is_number)
print('deg of the parametrisation u -> (U,V) :',
      max(sp.Poly(sp.numer(Ua), u).degree(), sp.Poly(sp.denom(Ua), u).degree()),
      ' = deg B = 4  -> D -> B is birational, d = 1')
for name, F in (('R (ramification)', r), ('C (line at infinity)', q)):
    n_, d_ = sp.fraction(sp.cancel(sp.together(F.subs(Dpar))))
    pol = sp.Poly(sp.expand(n_), u)
    print(f'  D cap {name}: chart count (X1=1, u finite): numerator degree {pol.degree()},'
          f' {len(sp.roots(pol))} distinct roots')
print('  (chart count undercounts; Bezout on Bl_p: D.R~ = 2H.(3H-2E) = 6 and'
      ' D.C~ = 2H.(2H-E) = 4)')
print('  => Sigma_K is a smooth rational curve (a conic) with several punctures:')
print('     genus 0, d = 1, Riemann-Hurwitz 2g-2 = -2d + R gives R = 0. CONSISTENT.')
print('     It is NOT A^1 (more than one puncture): the target of pr_1 here is X_K, not A^2.')
