# Instrumented copy of bb7's stage1 for the single real Q4 root.
import sys, time
t0=time.time()
coeffs=[QQ(c) for c in sys.argv[1:]]
A.<z> = QQ[]; mp=A(coeffs)
rts=mp.roots(ComplexField(200)); r0=rts[0][0]
print("roots ready",len(rts),CC(r0),"seconds",time.time()-t0,flush=True)
K.<a> = NumberField(mp, embedding=r0)
P.<x,y,T> = K[]
q=(T^14+14*T^11+70*T^8+140*T^5+70*T^2)+(-3*a/10)*(T^10+10*T^7+30*T^4+20*T)+a*(T^6+6*T^3+6)+(70-6*a)*T^2
print("number field and q ready","seconds",time.time()-t0,flush=True)
F0=(T^4+4*T-x).resultant(q-y,T)
print("implicit resultant ready","seconds",time.time()-t0,flush=True)
R2.<x,y> = K[]; f=R2(F0)
from sage.schemes.curves.zariski_vankampen import *
from sage.schemes.curves.zariski_vankampen import fieldI
FI=fieldI(f.base_ring()); f=f.change_ring(FI)
x,y=f.parent().gens()
print("QQbar coefficient conversion ready","seconds",time.time()-t0,flush=True)
glist=(f,)  # reviewed finite-birational source proves this image equation irreducible
d=f.degree(y)
print("degree",d,"before discriminant points","seconds",time.time()-t0,flush=True)
disc=discrim(glist)
print("discriminant points",len(disc),"seconds",time.time()-t0,flush=True)
V=corrected_voronoi_diagram(tuple(disc))
G,E,p,EC,DG,VR=voronoi_cells(V,vertical_lines=frozenset())
geombasis,vd=geometric_basis(G,E,EC,p,DG,vertical_regions=VR)
segs_set=set()
for path in geombasis:
    for s0,s1 in zip(path[:-1],path[1:]):
        if (s1,s0) not in segs_set: segs_set.add((s0,s1))
I0=QQbar.gen()
segs=[(u[0]+I0*u[1],v[0]+I0*v[1]) for u,v in segs_set]
save((glist,segs,geombasis,[(tuple(u),tuple(v)) for u,v in segs_set],d),"st1_q4.sobj")
print("segments",len(segs),"seconds",time.time()-t0,flush=True)
