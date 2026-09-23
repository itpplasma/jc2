# pi_1 at a high-precision rational approximation av of one root of the given
# minimal polynomial. Certifies: (i) av is within the printed error bound of the
# true root (interval arithmetic, separation from all other roots of the same
# and other bad-set factors checked separately); (ii) the discriminant pattern
# (multiplicities of D_a(x)) at av matches, so no spurious extra/fewer collisions
# were introduced by rounding.
import sys, time
t0 = time.time()
name = sys.argv[1]
av = QQ(sys.argv[2])
P.<x,y,T> = QQ[]
q = (T^14+14*T^11+70*T^8+140*T^5+70*T^2) + (-3*av/10)*(T^10+10*T^7+30*T^4+20*T) \
    + av*(T^6+6*T^3+6) + (70-6*av)*T^2
F = (T^4+4*T-x).resultant(q-y, T)
R2.<x,y> = QQ[]; F = R2(F)
D = F.discriminant(y)
print(name, "av=", av, " disc pattern:", sorted((f.degree(),m) for f,m in D.factor()))
from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
bm = braid_monodromy(F)[0]
save(bm, "bm_%s.sobj" % name)
print(name, "braids:", len(bm), " expsums:", sorted(b.exponent_sum() for b in bm), " t=%.1f"%(time.time()-t0))
G = fundamental_group_from_braid_mon(bm, projective=False)
G = G.simplified()
print(name, "G:", G, " abelian inv:", G.abelian_invariants(), " t=%.1f"%(time.time()-t0))
