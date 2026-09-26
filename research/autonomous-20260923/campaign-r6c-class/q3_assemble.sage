# Stage 3: assemble braid monodromy exactly as Sage's braid_monodromy does, then pi_1.
import sys
name=sys.argv[1]; ri=int(sys.argv[2]); coeffs=[QQ(c) for c in sys.argv[3:]]
A.<z> = QQ[]; mp=A(coeffs); r0=mp.roots(ComplexField(200))[ri][0]
K.<a> = NumberField(mp, embedding=r0)
from sage.schemes.curves.zariski_vankampen import fundamental_group_from_braid_mon
glist, segs, geombasis, segkeys, d = load("st1_%s.sobj"%name)
sb={}
for i,(u,v) in enumerate(segs):
    b=load("seg_%s_%d.sobj"%(name,i))
    k0=(QQ(u.real()),QQ(u.imag())); k1=(QQ(v.real()),QQ(v.imag()))
    sb[(k0,k1)]=b; sb[(k1,k0)]=b.inverse()
B=BraidGroup(d); bm=[]
for path in geombasis:
    bp=B.one()
    for i in range(len(path)-1):
        bp=bp*sb[(tuple(path[i].vector()),tuple(path[i+1].vector()))]
    bm.append(bp)
save(bm,"bm_%s.sobj"%name)
print(name,"braids",len(bm),"expsums",sorted(b.exponent_sum() for b in bm),"total",sum(b.exponent_sum() for b in bm))
G=fundamental_group_from_braid_mon(bm, projective=False).simplified()
print(name,"G:",G," abelian inv:",G.abelian_invariants())
# independent group check in GAP: index of <g1> via Todd-Coxeter
H=G.subgroup([G.gen(0)]) if G.ngens()>0 else None
if H is not None: print(name,"[G:<g1>] =", G.gap().Index(G.gap().Subgroup([G.gap().GeneratorsOfGroup()[0]])))
