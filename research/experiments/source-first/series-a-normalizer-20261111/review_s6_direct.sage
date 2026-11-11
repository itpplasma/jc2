# Independent review, scope S6: the two-variable equation (K) directly, without sections 5-6.
#   P = A3 v^3 + A2 v^2 + A1 v + A0,  Q = B2 v^2 + B1 v + B0,  deg_r A_i <= DA, deg_r B_j <= DB,
#   membership in A by Lemma 3 only (A3(0)=A2(0)=0, A3'(0)=A1(0), B2(0)=B1(0)=0),
#   J_(r,v)(P,Q) = kappa (r v^4 + c2 v^2 + c0),  kappa invertible.
# No normalization of leading coefficients, no use of A3 = a r, B2 = b r, no degree equalities:
# every pair inside the box is covered, including the proportional case and lower degrees.
# Control: (c2, c0) = (1, 0) contains P = a r v^3 + a v, Q = b r v^2 and must be consistent.
# Run: sage review_s6_direct.sage DA DB [c2 c0]
import sys, time
DA = int(sys.argv[1]); DB = int(sys.argv[2])
c2 = QQ(sys.argv[3]) if len(sys.argv) > 3 else QQ(1)
c0 = QQ(sys.argv[4]) if len(sys.argv) > 4 else QQ(-1)
names = []
def mk(pref, lo, hi):
    ns = ['%s_%d' % (pref, k) for k in range(lo, hi + 1)]; names.extend(ns); return (lo, ns)
spec = {'A0': mk('a0', 1, DA), 'A1': mk('a1', 0, DA), 'A2': mk('a2', 1, DA), 'A3': mk('a3', 1, DA),
        'B0': mk('b0', 1, DB), 'B1': mk('b1', 1, DB), 'B2': mk('b2', 1, DB)}
names += ['kap', 'kinv']
S = PolynomialRing(QQ, names, order='degrevlex'); g = S.gens_dict()
T.<r, v> = PolynomialRing(S, 2)
def poly(key):
    lo, ns = spec[key]; return sum(g[n]*r^(lo + i) for i, n in enumerate(ns))
A0, A1, A2, A3, B0, B1, B2 = [poly(k) for k in ('A0', 'A1', 'A2', 'A3', 'B0', 'B1', 'B2')]
P = A3*v^3 + A2*v^2 + A1*v + A0; Q = B2*v^2 + B1*v + B0
J = P.derivative(r)*Q.derivative(v) - P.derivative(v)*Q.derivative(r) - g['kap']*(r*v^4 + c2*v^2 + c0)
eqs = list(J.coefficients()) + [g['kap']*g['kinv'] - 1, g['a3_1'] - g['a1_0']]
I = S.ideal(eqs)
t0 = time.time()
G = I.groebner_basis('libsingular:slimgb')
unit = (list(G) == [S(1)])
print('box deg_r (P,Q) <= (%d,%d), j = r v^4 + (%s) v^2 + (%s): %d unknowns, %d equations, unit ideal = %s, %.1fs'
      % (DA, DB, c2, c0, len(names), len(eqs), unit, time.time() - t0))
if not unit:
    print('   dimension of the solution set:', S.ideal(G).dimension())
