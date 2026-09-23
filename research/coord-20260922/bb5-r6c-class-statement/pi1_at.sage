# pi_1(A^2 \ C_a) by sirocco braid monodromy (x-projection, fibre B_4) at rational a3.
import sys, time
from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
t0=time.time(); av = QQ(sys.argv[1])
P.<x,y,T> = QQ[]
q = (T^14+14*T^11+70*T^8+140*T^5+70*T^2) + (-3*av/10)*(T^10+10*T^7+30*T^4+20*T) \
    + av*(T^6+6*T^3+6) + (70-6*av)*T^2
F = (T^4+4*T-x).resultant(q-y, T)
R2.<x,y> = QQ[]; F = R2(F)
D = F.discriminant(y); print("a3=",av," disc pattern:", sorted((f.degree(),m) for f,m in D.factor()))
bm = braid_monodromy(F)[0]; save(bm, "bm_%s.sobj" % sys.argv[1].replace("/","_"))
print("braids:", len(bm), " expsums:", sorted(b.exponent_sum() for b in bm), " t=%.1f"%(time.time()-t0))
G = fundamental_group_from_braid_mon(bm, projective=False)
G = G.simplified()
print("G:", G, " abelian inv:", G.abelian_invariants(), " t=%.1f"%(time.time()-t0))
if len(G.gens())>1:
    print("low-index classes 1..5:", [len(G.gap().LowIndexSubgroupsFpGroup(n)) for n in [5]])
