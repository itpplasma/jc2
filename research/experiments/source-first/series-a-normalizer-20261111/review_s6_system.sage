# Independent review, scope S6: the system (I),(II) set up from the statement of Theorem 5.
#   (I)  U V = -(c0 + c2 beta^2 + r beta^4),   (II) 2 r U' - U + 3 r V + 6 r beta^2 + c2 = 0
# for the quartic j = r v^4 + c2 v^2 + c0.  The packet's case is (c2, c0) = (1, -1).
# Controls: (c2, c0) = (1, 0) has the solution (U, V, beta) = (1, 0, 0) (P = a r w^3 + a w,
# Q = b r w^2), so the solver must report it consistent; a planted random solution likewise.
# Run: sage review_s6_system.sage
import time

def setup(n, c2, c0, eliminate_V):
    names = ['be%d' % i for i in range(1, n+1)] + ['u%d' % i for i in range(0, 2*n+2)]
    if not eliminate_V:
        names += ['v%d' % i for i in range(0, 2*n+1)]
    S = PolynomialRing(QQ, names, order='degrevlex'); g = S.gens_dict()
    T.<r> = PolynomialRing(S)
    be = sum(g['be%d' % i]*r^i for i in range(1, n+1))
    U = sum(g['u%d' % i]*r^i for i in range(0, 2*n+2))
    if eliminate_V:
        # 3 r V = U - c2 - 2 r U' - 6 r beta^2 ; needs U(0) = c2 ; then 3 r * (I)
        threerV = U - c2 - 2*r*U.derivative() - 6*r*be^2
        eqs = [threerV[0]] + (U*threerV + 3*r*(c0 + c2*be^2 + r*be^4)).coefficients()
    else:
        V = sum(g['v%d' % i]*r^i for i in range(0, 2*n+1))
        eqs = (U*V + (c0 + c2*be^2 + r*be^4)).coefficients() \
            + (2*r*U.derivative() - U + 3*r*V + 6*r*be^2 + c2).coefficients()
    return S, eqs

for (c2, c0, label) in [(1, -1, 'packet system'), (1, 0, 'control c0 = 0')]:
    for n in (1, 2, 3):
        for elim in (True, False):
            S, eqs = setup(n, c2, c0, elim)
            t0 = time.time()
            G = S.ideal(eqs).groebner_basis('libsingular:std')
            print('%-16s n=%d %-13s %2d unknowns %2d equations: unit ideal = %-5s  %.1fs'
                  % (label, n, 'V eliminated' if elim else 'full', S.ngens(), len(eqs), list(G) == [S(1)], time.time() - t0))
            if c0 == 0:
                g = S.gens_dict()
                pt = {v: 0 for v in S.gens()}; pt[g['u0']] = 1
                assert all(e.subs(pt) == 0 for e in eqs), 'planted control solution must satisfy the equations'

# planted-solution control: add to (I),(II) the defects of a random triple, n = 2
set_random_seed(7)
n = 2
names = ['be%d' % i for i in range(1, n+1)] + ['u%d' % i for i in range(0, 2*n+2)] + ['v%d' % i for i in range(0, 2*n+1)]
S = PolynomialRing(QQ, names, order='degrevlex'); g = S.gens_dict()
T.<r> = PolynomialRing(S)
be = sum(g['be%d' % i]*r^i for i in range(1, n+1))
U = sum(g['u%d' % i]*r^i for i in range(0, 2*n+2)); V = sum(g['v%d' % i]*r^i for i in range(0, 2*n+1))
val = {v: ZZ.random_element(-3, 4) for v in S.gens()}
e1 = U*V - (1 - be^2 - r*be^4); e2 = 2*r*U.derivative() - U + 3*r*V + 6*r*be^2 + 1
d1 = e1.map_coefficients(lambda c: c.subs(val)); d2 = e2.map_coefficients(lambda c: c.subs(val))
I = S.ideal((e1 - d1).coefficients() + (e2 - d2).coefficients())
print('planted control n=2: unit ideal = %s, planted point lies on the variety = %s'
      % (I.groebner_basis('libsingular:std') == [S(1)], all(f.subs(val) == 0 for f in I.gens())))

# n = 1 by elimination with resultants (no Groebner basis): unknowns b1, u1, u2, u3
S, eqs = setup(1, 1, -1, True)
g = S.gens_dict(); b1, u0, u1, u2, u3 = [g[k] for k in ('be1', 'u0', 'u1', 'u2', 'u3')]
print('n=1 equations (V eliminated):')
for e in eqs: print('   ', e)
# solve the triangular part by hand: u0 = 1, then r^1, r^2, r^3 coefficients give u1, u2, u3
sub = {u0: QQ(1)}
E = [e.subs(sub) for e in eqs[1:]]
E = [e for e in E if e != 0]
R1.<B, U1, U2, U3> = PolynomialRing(QQ)
conv = {b1: B, u1: U1, u2: U2, u3: U3, u0: 1}
E = [R1(e.subs(conv)) for e in E]
E.sort(key=lambda e: e.degree())
lin = {}
rest = []
for e in E:
    e = e.subs(lin)
    done = False
    for var in (U1, U2, U3):
        if var not in lin and e.degree(var) == 1 and e.coefficient({var: 1}).is_constant() and e.coefficient({var: 1}) != 0:
            cst = e.coefficient({var: 1}).constant_coefficient()
            lin[var] = (var*cst - e)/cst
            lin = {k: val.subs(lin) for k, val in lin.items()}
            done = True
            break
    if not done:
        rest.append(e)
rest = [e.subs(lin) for e in rest]
rest = [e for e in rest if e != 0]
print('n=1 after solving for u1, u2, u3:', lin)
RB.<Bv> = QQ[]
rest1 = [RB(e.subs({B: Bv, U1: 0, U2: 0, U3: 0})) for e in rest]
print('n=1 remaining conditions in beta_1:', [e.factor() for e in rest1])
print('n=1 gcd of the remaining conditions:', gcd(rest1))
