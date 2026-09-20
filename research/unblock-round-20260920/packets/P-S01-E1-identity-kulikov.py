#!/usr/bin/env python3
"""(E1-gen) tested on the Kulikov etale degree-3 control (chi(source) = 4).

Source data taken from the repository node R30_SOURCE_COHOMOLOGY_GLOBAL_CONTROL
(research/.../07-strong-global-control-and-second-cohomology.md, sections 2-4):
quadratic net  Q_i = 3 X_i^2 - X1X2 - X1X3 - X2X3 (i=1,2,3),
q = Q1 + 2Q2 + 3Q3,  Z = Bl_p(P^2) with p = (1:1:1),
X_K = Z \\ (R~ u C~) with R = {Jacobian cubic}, C = {q = 0},
Phi = (U,V) = (Q1/q, Q2/q) : X_K -> A^2.

Tested identity:
  sum_{p in Sp} (mu - n_p) = (mu - chi(X)) - sum_i m_i (chi_i - beta_i).
"""
import sympy as sp
import itertools

X1, X2, X3 = sp.symbols('X1 X2 X3')
a, b, s, w, U, V = sp.symbols('a b s w U V')
Qh = [3*X1**2 - X1*X2 - X1*X3 - X2*X3,
      3*X2**2 - X1*X2 - X1*X3 - X2*X3,
      3*X3**2 - X1*X2 - X1*X3 - X2*X3]
qh = sp.expand(Qh[0] + 2*Qh[1] + 3*Qh[2])
rh = sp.expand(sp.Matrix([[sp.diff(Qi, Xj) for Xj in (X1, X2, X3)] for Qi in Qh]).det())
rh = sp.factor_list(rh)[1][0][0]          # primitive Jacobian cubic

print('1. NET AND RAMIFICATION CUBIC')
print('   q  =', qh)
print('   r  =', sp.expand(rh))
print('   r irreducible :', sp.Poly(rh, X1, X2, X3).is_irreducible)
ra = sp.expand(rh.subs({X1: a, X2: b, X3: 1}))
print('   r(p)=%s, grad r(p)=%s, Hess r(p)=%s, det Hess=%s  -> ordinary node'
      % (ra.subs({a: 1, b: 1}),
         [sp.diff(ra, t).subs({a: 1, b: 1}) for t in (a, b)],
         sp.hessian(ra, (a, b)).subs({a: 1, b: 1}).tolist(),
         sp.hessian(ra, (a, b)).subs({a: 1, b: 1}).det()))
qa = sp.expand(qh.subs({X1: a, X2: b, X3: 1}))
print('   q(p)=%s, grad q(p)=%s ; C smooth (groebner of q,q_a,q_b): %s'
      % (qa.subs({a: 1, b: 1}), [sp.diff(qa, t).subs({a: 1, b: 1}) for t in (a, b)],
         list(sp.groebner([qa, sp.diff(qa, a), sp.diff(qa, b)], a, b, order='lex').exprs)))
print('   base locus of the net :',
      list(sp.groebner(Qh, X1, X2, X3, order='lex').exprs))
gQ1 = sp.Matrix([sp.diff(qa*0 + Qh[0].subs({X1: a, X2: b, X3: 1}), t) for t in (a, b)]).subs({a: 1, b: 1})
gQ2 = sp.Matrix([sp.diff(Qh[1].subs({X1: a, X2: b, X3: 1}), t) for t in (a, b)]).subs({a: 1, b: 1})
print('   grad Q1(p)=%s, grad Q2(p)=%s, det=%s -> p is a SIMPLE base point,'
      ' deg Phi = 2*2 - 1 = 3' % (gQ1.T.tolist(), gQ2.T.tolist(),
                                  sp.Matrix([[gQ1[0], gQ1[1]], [gQ2[0], gQ2[1]]]).det()))

print()
print('2. BRANCH TANGENTS AT p AND TRANSVERSALITY OF C')
tt = sp.symbols('tt')
quad = sp.expand(sp.Rational(1, 2)*(sp.hessian(ra, (a, b)).subs({a: 1, b: 1})[0, 0]*tt**2
      + 2*sp.hessian(ra, (a, b)).subs({a: 1, b: 1})[0, 1]*tt
      + sp.hessian(ra, (a, b)).subs({a: 1, b: 1})[1, 1]))
print('   branch tangent equation (direction tt = da/db) :', sp.factor(quad),
      ' roots of', sp.factor(sp.simplify(quad/(-72))))
print('   tangent of C at p : da = 0  (grad q(p) = (-6,0)), tt = 0,'
      ' not a root of tt^2-tt+1 -> C transverse to BOTH branches')

print()
print('3. PARAMETRISATION OF R BY LINES THROUGH THE NODE, AND D = Phi(R)')
rr = sp.expand(ra.subs({a: 1 + s, b: 1 + s*w}))
co = sp.Poly(rr, s).all_coeffs()
c2, c3 = sp.factor(co[-3]), sp.factor(co[-4])
sval = sp.cancel(-c2/c3)
A_, B_ = sp.cancel(1 + sval), sp.cancel(1 + sval*w)
print('   s(w) =', sval, ' a(w) =', sp.factor(A_), ' b(w) =', sp.factor(B_))
print('   r(a(w),b(w)) =', sp.simplify(ra.subs({a: A_, b: B_})))
Q1a = Qh[0].subs({X1: a, X2: b, X3: 1}); Q2a = Qh[1].subs({X1: a, X2: b, X3: 1})
Uw = sp.cancel(sp.simplify(Q1a.subs({a: A_, b: B_})/qa.subs({a: A_, b: B_})))
Vw = sp.cancel(sp.simplify(Q2a.subs({a: A_, b: B_})/qa.subs({a: A_, b: B_})))
g = sp.factor(sp.denom(sp.cancel(Uw)))
print('   U(w) =', sp.factor(Uw), '   V(w) =', sp.factor(Vw))
print('   g(w) = denominator =', g, '  squarefree:',
      sp.degree(sp.gcd(g, sp.diff(g, w)), w) == 0, ' deg =', sp.degree(g, w))
print('   q(a(w),b(w)) =', sp.factor(sp.cancel(sp.simplify(qa.subs({a: A_, b: B_})))))
print('   -> on Z the strict transforms R~ and C~ meet exactly over the 4 simple')
print('      roots of g (the factor w^2-w+1 is the pair R~ ^ E, where q-pullback')
print('      as a section of Phi^*(line) = C~ does NOT vanish: U,V finite there).')
Dpoly = sp.factor_list(sp.expand(sp.resultant(sp.expand(U*g - sp.numer(sp.cancel(Uw))),
                                              sp.expand(V*g - sp.numer(sp.cancel(Vw))), w)))[1][0][0]
Dpoly = sp.expand(Dpoly)
print('   implicit equation of D (degree %d, irreducible: %s):'
      % (sp.Poly(Dpoly, U, V).total_degree(), sp.Poly(Dpoly, U, V).is_irreducible))
print('     ', Dpoly)
print('   deg D = 4 = [R~].[Phi^*line] = (3H-2E).(2H-E)  ->  Phi|_R~ is BIRATIONAL')

print()
print('4. SINGULAR LOCUS OF D IN A^2')
GS = sp.groebner([Dpoly, sp.diff(Dpoly, U), sp.diff(Dpoly, V)], U, V, order='lex')
print('   groebner(D, D_U, D_V) =', list(GS.exprs))
sing = sp.solve([Dpoly, sp.diff(Dpoly, U), sp.diff(Dpoly, V)], [U, V], dict=True)
sing = [(sp.nsimplify(d[U]), sp.nsimplify(d[V])) for d in sing]
print('   Sing(D) ^ A^2 =', sing)

print()
print('5. FIBRES OF Phi IN Z AND IN X_K')
def fibre(U0, V0, label):
    """All points of P^2 with Q1 = U0 q, Q2 = V0 q; plus the E-test."""
    A0 = sp.expand(Q1a - U0*qa); B0 = sp.expand(Q2a - V0*qa)
    pts = []
    for d in sp.solve([A0, B0], [a, b], dict=True):
        if len(d) == 2:
            pts.append(('aff', sp.nsimplify(d[a]), sp.nsimplify(d[b])))
    # points on the source line at infinity X3 = 0
    A1 = sp.expand((Qh[0] - U0*qh).subs({X3: 0})); B1 = sp.expand((Qh[1] - V0*qh).subs({X3: 0}))
    for (c1, c2) in [(1, sp.Symbol('z')), (0, 1)]:
        if c1 == 1:
            z = sp.Symbol('z')
            rts = sp.solve([A1.subs({X1: 1, X2: z}), B1.subs({X1: 1, X2: z})], [z], dict=True)
            for d in rts:
                pts.append(('inf', sp.Integer(1), sp.nsimplify(d[z])))
        else:
            if sp.simplify(A1.subs({X1: 0, X2: 1})) == 0 and sp.simplify(B1.subs({X1: 0, X2: 1})) == 0:
                pts.append(('inf', sp.Integer(0), sp.Integer(1)))
    onE = sp.simplify(1 + 2*U0 + V0) == 0
    out = []
    for (kind, c1, c2) in pts:
        if kind == 'aff':
            isp = (sp.simplify(c1 - 1) == 0 and sp.simplify(c2 - 1) == 0)
            onR = sp.simplify(ra.subs({a: c1, b: c2})) == 0
            nm = 'affine (a,b)=(%s,%s)' % (c1, c2)
            if len(nm) > 44:
                nm = 'affine point, algebraic of degree > 1 (expression suppressed)'
            out.append((nm, isp, onR))
        else:
            onR = sp.simplify(rh.subs({X1: c1, X2: c2, X3: 0})) == 0
            out.append(('infinity (%s:%s:0)' % (c1, c2), False, onR))
    print('   fibre over %-28s (U,V)=(%s,%s)' % (label, U0, V0))
    print('      1+2U+V = %s  ->  extra point on E: %s' % (sp.nsimplify(1+2*U0+V0), onE))
    nk = 0
    for (nm, isp, onR) in out:
        tag = 'BASE POINT p (not in the residual fibre)' if isp else \
              ('on R~  -> DELETED from X_K' if onR else 'in X_K')
        print('      %-34s %s' % (nm, tag))
        if (not isp) and (not onR):
            nk += 1
    if onE:
        print('      one residual point on E; E is retained in X_K unless it is on R~')
    print('      distinct residual points in X_K : n_p = %d' % nk)
    return nk

gen = (sp.Rational(1, 21), sp.Rational(4, 21))
print('   D(1/21,4/21) =', sp.simplify(Dpoly.subs({U: gen[0], V: gen[1]})), '(w = 2 on R~)')
n_gen = fibre(gen[0], gen[1], 'GENERIC point of D')
n_off = fibre(sp.Rational(1, 3), sp.Rational(1, 7), 'a point OFF D')
ns = {}
for pt in [(sp.Integer(0), sp.Integer(0)), (sp.Integer(1), sp.Integer(0)),
           (sp.Integer(0), sp.Rational(1, 2))]:
    ns[pt] = fibre(pt[0], pt[1], 'SINGULAR point of D')

print()
print('6. EULER DATA AND THE IDENTITY')
mu = 3
chiZ = 4                      # chi(Bl_p P^2) = chi(P^2) + 1
chiB = 2 + 2 - 4              # R~ u C~ : two P^1 meeting in 4 points
chiXK = chiZ - chiB
print('   chi(Z) = %d, chi(R~ u C~) = 2+2-4 = %d, chi(X_K) = %d' % (chiZ, chiB, chiXK))
print('   S\' = D (one component). Phi|_R~ birational and INJECTIVE (a fibre of a')
print('   degree-3 map cannot contain two points of the ramification divisor),')
print('   so D is unibranch everywhere and D^nu = R~ minus the 4 points of R~ ^ C~.')
chi1 = 2 - 4
print('   chi_1 = chi(D^nu ^ A^2) = chi(P^1) - 4 = %d' % chi1)
d1 = n_gen; m1 = mu - d1
Sp = sorted(ns.items(), key=lambda kv: str(kv[0]))
beta1 = len(Sp)               # unibranch: one branch of R~ over each special point
lhs = sum(mu - n for (_, n) in Sp)
rhs = (mu - chiXK) - m1*(chi1 - beta1)
print('   mu = %d, d_1 = %d, m_1 = %d, beta_1 = %d, |Sp| = %d' % (mu, d1, m1, beta1, len(Sp)))
print('   Sp with n_p :', [(str(k), v) for k, v in Sp])
print('   LHS = sum (mu - n_p)                    = %d' % lhs)
print('   RHS = (mu - chi(X_K)) - m_1(chi_1-beta_1) = %d' % rhs)
print('   -> %s' % ('IDENTITY HOLDS' if lhs == rhs else 'IDENTITY FAILS'))
print()
print('   cross-check, unstratified master form  chi(X_K) - chi(Sigma) = mu (1 - chi(S\')):')
chiD = chi1 - beta1 + len(Sp)          # D unibranch: normalisation is a homeomorphism
chiSig = sum(d1 for _ in range(0)) + d1*(chi1 - beta1) + sum(n for (_, n) in Sp)
print('     chi(D) = %d, chi(Sigma) = %d, LHS = %d, RHS = %d -> %s'
      % (chiD, chiSig, chiXK - chiSig, mu*(1 - chiD),
         'HOLDS' if chiXK - chiSig == mu*(1 - chiD) else 'FAILS'))
print()
print('   MUTATION: if chi(X_K) were replaced by chi(A^2) = 1 (i.e. if the source')
print('   were wrongly taken to be the plane), RHS = %d != LHS = %d -> detected.'
      % ((mu - 1) - m1*(chi1 - beta1), lhs))
print('   MUTATION: chi_1 = 1 (D^nu wrongly taken to be A^1): RHS = %d -> detected.'
      % ((mu - chiXK) - m1*(1 - beta1)))
