# Stage 1 of Sage's braid_monodromy (verbatim steps), timed, at one root of a given Q-poly.
# Usage: sage stage1.sage <name> <root index> <coeffs low..high>
import sys, time, pickle
t0=time.time()
name=sys.argv[1]; ri=int(sys.argv[2]); coeffs=[QQ(c) for c in sys.argv[3:]]
A.<z> = QQ[]; mp=A(coeffs)
rts = mp.roots(ComplexField(200)); r0=rts[ri][0]
K.<a> = NumberField(mp, embedding=r0)
P.<x,y,T> = K[]
q = (T^14+14*T^11+70*T^8+140*T^5+70*T^2) + (-3*a/10)*(T^10+10*T^7+30*T^4+20*T) + a*(T^6+6*T^3+6) + (70-6*a)*T^2
F0 = (T^4+4*T-x).resultant(q-y, T)
R2.<x,y> = K[]; f = R2(F0)
from sage.schemes.curves.zariski_vankampen import *
from sage.schemes.curves.zariski_vankampen import fieldI
FI = fieldI(f.base_ring()); I1 = FI(QQbar.gen()); f = f.change_ring(FI)
x,y = f.parent().gens()
glist = tuple(fc[0] for fc in f.factor()); g = f.parent()(prod(glist)); d = g.degree(y)
print("a=",CC(r0)," factors",len(glist)," d",d, " t=%.1f"%(time.time()-t0))
disc = discrim(glist); print("disc pts",len(disc)," t=%.1f"%(time.time()-t0))
V = corrected_voronoi_diagram(tuple(disc))
G, E, p, EC, DG, VR = voronoi_cells(V, vertical_lines=frozenset())
geombasis, vd = geometric_basis(G, E, EC, p, DG, vertical_regions=VR)
segs_set=set()
for pp in geombasis:
    for s0,s1 in zip(pp[:-1],pp[1:]):
        if (s1,s0) not in segs_set: segs_set.add((s0,s1))
I0=QQbar.gen()
segs=[(u[0]+I0*u[1], v[0]+I0*v[1]) for u,v in segs_set]
print("segments",len(segs)," t=%.1f"%(time.time()-t0))
save((glist, segs, geombasis, [ (tuple(u),tuple(v)) for u,v in segs_set], d), "st1_%s.sobj"%name)
