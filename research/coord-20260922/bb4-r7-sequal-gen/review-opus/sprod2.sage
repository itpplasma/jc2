# S= oracle with a NONABELIAN G_D: C={y^2=x^3}, D=(P(t),Q(t)) of type (4,6), kappa_D=4, translated by w,
# after a linear shear x->x+c*y. (N) checks, Sage/sirocco ZvK, exact split test (all [c,d] relators present).
import sys, time
from sage.schemes.curves.zariski_vankampen import fundamental_group_arrangement
Pt, Qt, w1, w2, c = sys.argv[1], sys.argv[2], QQ(sys.argv[3]), QQ(sys.argv[4]), QQ(sys.argv[5])
R.<x,y> = QQ[]; S.<t,X,Y> = QQ[]; T.<u> = QQ[]
P = T(sage_eval(Pt, locals={'t': u})); Q = T(sage_eval(Qt, locals={'t': u}))
h = (Q + w2)^2 - (P + w1)^3
sing = P.derivative().gcd(Q.derivative())
print('deg h', h.degree(), 'lc', h.leading_coefficient(), 'squarefree', h.gcd(h.derivative()).degree() == 0,
      'no root at D-singular params', h.gcd(sing).degree() == 0, 'misses cusp', (P + w1).gcd(Q + w2).degree() == 0)
FC = y^2 - x^3
FD = R(S(sage_eval(Pt, locals={'t': t}) + w1 - X).resultant(S(sage_eval(Qt, locals={'t': t}) + w2 - Y), t).subs(X=x, Y=y))
sh = lambda F: F.subs(x=x + c*y)
t0 = time.time(); G, dic = fundamental_group_arrangement([sh(FC), sh(FD)], projective=False)
print('time %.1f ngens %d nrels %d' % (time.time()-t0, len(G.gens()), len(G.relations())))
n = len(G.gens())
Cg = sorted(set(abs(m.Tietze()[0])-1 for m in dic[0] if len(m.Tietze()) == 1))
Dg = sorted(set(abs(m.Tietze()[0])-1 for m in dic[1] if len(m.Tietze()) == 1))
print('pure C-gens', Cg, 'pure D-gens', Dg, 'cover all', sorted(Cg + Dg) == list(range(n)))
rels = [r.Tietze() for r in G.relations()]
comm = set(frozenset([abs(r[0])-1, abs(r[1])-1]) for r in rels if len(r) == 4 and r[0] == -r[2] and r[1] == -r[3])
need = set(frozenset([a, b]) for a in Cg for b in Dg)
print('all [c,d] relators present:', need <= comm, ' missing:', len(need - comm))
proj = lambda r, Sx: [k for k in r if abs(k)-1 in Sx]
F = FreeGroup(n)
GCf = F / ([F(proj(r, Cg)) for r in rels] + [F.gen(i) for i in Dg])
GDf = F / ([F(proj(r, Dg)) for r in rels] + [F.gen(i) for i in Cg])
li = lambda g: [len([K for K in libgap.LowIndexSubgroupsFpGroup(g, 5) if libgap.Index(g, K) == k]) for k in range(1, 6)]
print('C-factor', GCf.simplified(), 'LI', li(GCf.gap()))
print('D-factor LI', li(GDf.gap()), 'H1', libgap.AbelianInvariants(GDf.gap()))
