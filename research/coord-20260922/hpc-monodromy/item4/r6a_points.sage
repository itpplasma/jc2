# R6(a') special (4,6) two-cusp family C_(s,m,k): p' = 4(t^2-st+m)(t+s),
# q' = (t^2-st+m)(6t^3+6st^2+(6s^2-6m)t+k), p(0)=q(0)=0 (bb6-r6a-i2-46-instance s.1;
# same curve construction as bm3-bm3-r6a-genuine-e-strata-pi1/review-opus/zvk_rev.sage).
# Sample points on the E stratum id (E13_final.sobj of bb8-r6a-E-strata-zvk, list position = id):
# s = 1, m (= c) runs through a fixed list of small rationals, k = one root of each Q-irreducible
# factor of E_id(1,m,k) (if E_id does not involve k: k rational, m a root); a point is kept only
# if no other E_j vanishes there (generic on its stratum). Two samples per id.
# usage: sage r6a_points.sage IDX SAMPLE SHEAR OUT   (IDX 0..12, SAMPLE 0/1, SHEAR a: X -> X + a*Y)
import sys
from sage.all import *
from sage.schemes.curves import zariski_vankampen as zvk
idx, smp, a_sh, outf = int(sys.argv[1]), int(sys.argv[2]), QQ(sys.argv[3]), sys.argv[4]
E13 = load('/home/ert/jc2-hpc-mono/item4/E13_final.sobj')
Q = E13[0].parent(); s_, m_, k_ = Q.gens()[:3]
vals = [QQ(v) for v in ['3', '-5/2', '7/3', '-7', '11/5', '5', '-13/4', '17/3', '-19/2', '23/7']]
def ok_point(P):
    return all(E13[j](*(list(P) + [0] * (Q.ngens() - 3))) != 0 for j in range(len(E13)) if j != idx)
pts = []
E = E13[idx]
for v in vals:
    if len(pts) > smp: break
    uses_k = E.degree(k_) > 0
    if uses_k:
        R1 = PolynomialRing(QQ, 'z'); z = R1.gen()
        f = R1(E(*([1, v, z] + [0] * (Q.ngens() - 3))))
    else:
        R1 = PolynomialRing(QQ, 'z'); z = R1.gen()
        f = R1(E(*([1, z, v] + [0] * (Q.ngens() - 3))))
    if f.degree() <= 0: continue
    for fac, _ in f.factor():
        r = fac.roots(QQbar)[0][0]
        Fld, (rr,), phi = number_field_elements_from_algebraics([r], minimal=True, embedded=True)
        P = (Fld(1), Fld(v), rr) if uses_k else (Fld(1), rr, Fld(v))
        if ok_point(P): pts.append((P, Fld, str(fac))); break
if len(pts) <= smp: print('no generic sample', idx, smp); sys.exit(3)
(sv, mv, kv), Fld, fac = pts[smp]
T = PolynomialRing(Fld, 'u'); u = T.gen()
p = (4*(u**2 - sv*u + mv)*(u + sv)).integral(); q = ((u**2 - sv*u + mv)*(6*u**3 + 6*sv*u**2 + (6*sv**2 - 6*mv)*u + kv)).integral()
S = PolynomialRing(Fld, 'X,Y'); X, Y = S.gens()
Rt = PolynomialRing(S, 't'); t = Rt.gen()
F = (p.change_ring(S)(t) - X).resultant(q.change_ring(S)(t) - Y)
F = S(F)
Fs = F(X + a_sh*Y, Y)
G, dic = zvk.fundamental_group_arrangement([Fs], projective=False, puiseux=False)
names = [str(g) for g in G.gens()]
merw = [str(w) for w in dic[0]]  # meridians of the curve as words in the generators
with open(outf, 'w') as fh:
    fh.write('# id %d sample %d: (s,m,k)=(%s,%s,%s) field %s factor %s shear %s\n' % (idx, smp, sv, mv, kv, Fld, fac, a_sh))
    fh.write('# abelian invariants %s\n' % (G.abelian_invariants(),))
    fh.write('F := FreeGroup(%s);;\n' % ','.join('"%s"' % n for n in names))
    for i, n in enumerate(names): fh.write('%s := F.%d;;\n' % (n, i + 1))
    fh.write('G := F / [%s];;\n' % ', '.join([str(r) for r in G.relations()] or ['One(F)']))
    fh.write('MERW := [%s];;\nstrandC := [];; strandD := [];; LOC := [];;\n' % ', '.join(merw))
print('id', idx, 'sample', smp, 'point', (sv, mv, kv), 'ngens', len(names), 'abinv', G.abelian_invariants())
