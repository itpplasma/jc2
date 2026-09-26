# Exact product check on the saved ZvK presentation: every [c,d] (c in C-gens, d in D-gens) is a relator,
# so G = <C | C-projections> x <D | D-projections>. Compare factors with G_C (B_3) and G_D.
import sys
G, dic = load(sys.argv[1])
F = G.free_group(); n = len(G.gens())
Cg = sorted(set(i for m in dic[0] for (i, e) in [(abs(k)-1, 0) for k in m.Tietze()] if len(m.Tietze()) == 1))
Dg = sorted(set(abs(m.Tietze()[0])-1 for m in dic[1] if len(m.Tietze()) == 1))
print('pure C-gens', Cg, 'pure D-gens', Dg, 'all gens covered', sorted(Cg+Dg) == list(range(n)))
rels = [r.Tietze() for r in G.relations()]
comm = set()
for r in rels:
    if len(r) == 4 and r[0] == -r[2] and r[1] == -r[3]: comm.add(frozenset([abs(r[0])-1, abs(r[1])-1]))
need = set(frozenset([c, d]) for c in Cg for d in Dg)
print('all [c,d] present as relators:', need <= comm)
proj = lambda r, S: tuple(k for k in r if abs(k)-1 in S)
Crels = [proj(r, Cg) for r in rels if frozenset(abs(k)-1 for k in r) not in need]
Drels = [proj(r, Dg) for r in rels if frozenset(abs(k)-1 for k in r) not in need]
FC = FreeGroup(n); GCf = FC / ([FC(list(r)) for r in Crels if r] + [FC.gen(i) for i in Dg]); GDf = FC / ([FC(list(r)) for r in Drels if r] + [FC.gen(i) for i in Cg])
GCs = GCf.simplified(); GDs = GDf.simplified()
print('C-factor:', GCs); print('D-factor:', GDs)
g = GCs.gap(); print('C-factor abelian inv', libgap.AbelianInvariants(g), 'LI<=6',
      [len([K for K in libgap.LowIndexSubgroupsFpGroup(g, 6) if libgap.Index(g, K) == k]) for k in range(1, 7)])
d = GDs.gap(); print('D-factor abelian inv', libgap.AbelianInvariants(d), 'LI<=6',
      [len([K for K in libgap.LowIndexSubgroupsFpGroup(d, 6) if libgap.Index(d, K) == k]) for k in range(1, 7)])
