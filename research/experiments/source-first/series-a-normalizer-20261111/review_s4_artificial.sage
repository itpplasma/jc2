# Independent review, scope S4: attack on the LOGIC of Proposition 4 with artificial right sides.
# The proof uses of (K) only that, for every weight (a,b) with a,b > 0, the leading form of
# J(P,Q) is kappa r v^4, and of membership only A3(0) = B2(0) = 0.  So it proves the same
# conclusion for every pair (P,Q), cubic and quadratic in v, with
#       J(P,Q) = kappa r v^4 + sum_{i<=1, j<=4, (i,j)!=(1,4)} g_ij r^i v^j,   g_ij ARBITRARY.
# Here the g_ij are free: we impose only that every coefficient of J at r^i v^j with i >= 2
# vanishes, A3(0) = B2(0) = 0, kappa != 0.  Inside the box deg_r P <= 4, deg_r Q <= 3 the
# generalized proposition predicts:
#   case 1  A3 = a r, B2 = b r:  (deg_r P, deg_r Q) in {(1,1), (4,3)}, and for (4,3) the supports
#           lie under the edges (1,3)-(4,0) and (1,2)-(3,0), with both r-axis vertices present;
#   case 2  (deg A3, deg B2) = (3,2):  deg_r P = 3 and deg_r Q = 2;
#   no other (deg A3, deg B2).
# Each line tests one prediction: "empty=True" means the locus violating it is empty
# (Rabinowitsch, Groebner basis = 1).  A prediction that FAILS would be a counterexample to
# the logic of the proof.  Unlike (K) itself, this artificial problem HAS solutions in both
# cases (controls), so the tests are not vacuous.
# Symmetries used for the slices: P -> cP, Q -> dQ, r -> lambda r, v -> v + gamma, P -> P + gamma' Q;
# all preserve the hypotheses and the tested degree statements.
# Run: sage review_s4_artificial.sage
import sys, time
DA, DB = 4, 3
names = []
def mk(pref, lo, hi):
    ns = ['%s_%d' % (pref, k) for k in range(lo, hi + 1)]; names.extend(ns); return (lo, ns)
spec = {'A0': mk('a0', 1, DA), 'A1': mk('a1', 0, DA), 'A2': mk('a2', 0, DA), 'A3': mk('a3', 1, DA),
        'B0': mk('b0', 1, DB), 'B1': mk('b1', 0, DB), 'B2': mk('b2', 1, DB)}
names += ['s']
S = PolynomialRing(QQ, names, order='degrevlex'); g = S.gens_dict(); s = g['s']
T.<r, v> = PolynomialRing(S, 2)
def poly(key):
    lo, ns = spec[key]; return sum(g[n]*r^(lo + i) for i, n in enumerate(ns))
A0, A1, A2, A3, B0, B1, B2 = [poly(k) for k in ('A0', 'A1', 'A2', 'A3', 'B0', 'B1', 'B2')]
P = A3*v^3 + A2*v^2 + A1*v + A0; Q = B2*v^2 + B1*v + B0
J = P.derivative(r)*Q.derivative(v) - P.derivative(v)*Q.derivative(r)
base = [c for e, c in zip(J.exponents(), J.coefficients()) if e[0] >= 2]
kappa = J.coefficient({r: 1, v: 4})
assert kappa == -g['a3_1']*g['b2_1']
G = lambda *ks: [g[k] for k in ks]
def P_r(i): return [g['a%d_%d' % (j, i)] for j in range(4) if 'a%d_%d' % (j, i) in g]
def Q_r(i): return [g['b%d_%d' % (j, i)] for j in range(3) if 'b%d_%d' % (j, i) in g]
def gb(extra, nonzero):
    return S.ideal(base + extra + [nonzero*s - 1]).groebner_basis('libsingular:slimgb')
def empty(extra, nonzero):
    return list(gb(extra, nonzero)) == [S(1)]

bad = 0
def report(label, res, expect):
    global bad
    status = 'ok' if res == expect else 'PREDICTION FAILS'
    bad += status != 'ok'
    print('%-74s %-6s %s' % (label, res, status), flush=True)

case1 = G('a3_2', 'a3_3', 'a3_4', 'b2_2', 'b2_3')
print('controls (the artificial problem has solutions): empty expected False')
report('case 1, deg_r (P,Q) = (1,1)', empty(case1 + P_r(2) + P_r(3) + P_r(4) + Q_r(2) + Q_r(3), kappa), False)
sl1 = case1 + [g['a3_1'] - 1, g['b2_1'] - 1, g['a0_4'] - 1, g['b1_1'], g['a2_1']]
report('case 1, deg_r (P,Q) = (4,3) (slice a3_1 = b2_1 = a0_4 = 1, b1_1 = a2_1 = 0)', empty(sl1, g['b0_3']), False)
sl2 = [g['a3_4'], g['b2_3'], g['a3_3'] - 1, g['a3_1'] - 1, g['b2_2'] - 1, g['b1_2'], g['a2_2']]
G2 = gb(sl2, g['b2_1'])
report('case 2, (deg A3, deg B2) = (3,2) (slice a3_3 = a3_1 = b2_2 = 1, b1_2 = a2_2 = 0)', list(G2) == [S(1)], False)

print('case 1 predictions: empty expected True')
for c in ('a2_3', 'a2_4', 'a1_4', 'b1_3'):
    report('coefficient %s outside the edges vanishes' % c, empty(case1, kappa*g[c]), True)
for c in P_r(4):
    report('deg_r Q <= 2 forces %s = 0' % c, empty(case1 + Q_r(3), kappa*c), True)
for c in Q_r(3):
    report('deg_r P <= 3 forces %s = 0' % c, empty(case1 + P_r(4), kappa*c), True)
for c in P_r(3) + Q_r(2):
    report('deg_r P <= 3, deg_r Q <= 2 forces %s = 0' % c, empty(case1 + P_r(4) + Q_r(3), kappa*c), True)
for c in P_r(2):
    report('deg_r P <= 2, deg_r Q <= 1 forces %s = 0' % c,
           empty(case1 + P_r(4) + Q_r(3) + P_r(3) + Q_r(2), kappa*c), True)
report('deg_r P = 4 forces b0_3 != 0 (vertex of Q on the r-axis)', all(empty(case1 + G('b0_3'), kappa*c) for c in P_r(4)), True)
report('deg_r Q = 3 forces a0_4 != 0 (vertex of P on the r-axis)', all(empty(case1 + G('a0_4'), kappa*c) for c in Q_r(3)), True)

print('case 2 predictions (on the slice): nilpotent modulo the ideal expected True')
I2 = S.ideal(G2)
for c in ('a0_4', 'a1_4', 'a2_4', 'b0_3', 'b1_3'):
    report('%s = 0, i.e. 2 deg_r P = 3 deg_r Q' % c, any(g[c]^k in I2 for k in range(1, 8)), True)

print('no other degrees of A3, B2: empty expected True')
report('deg A3 = 4', empty([], kappa*g['a3_4']), True)
report('deg B2 = 3', empty([], kappa*g['b2_3']), True)
report('deg A3 = 2', empty(G('a3_3', 'a3_4'), kappa*g['a3_2']), True)
report('deg A3 = 3 and deg B2 = 1', empty(G('a3_4', 'b2_2', 'b2_3'), kappa*g['a3_3']), True)
report('deg A3 = 1 and deg B2 = 2', empty(G('a3_2', 'a3_3', 'a3_4', 'b2_3'), kappa*g['b2_2']), True)
print('number of tests not confirming the generalized proposition:', bad)
