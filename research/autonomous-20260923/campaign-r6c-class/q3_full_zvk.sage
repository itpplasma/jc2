# pi_1(A^2 \ C_a) by sirocco braid monodromy (x-projection) at an algebraic a,
# a a root of the given minimal polynomial (one representative per Galois orbit).
# Usage: sage pi1_nf.sage <name> <coeffs of min poly, low to high, as fractions>
import sys, time
t0 = time.time()
name = sys.argv[1]
coeffs = [QQ(c) for c in sys.argv[2:]]
A.<z> = QQ[]
minpoly = A(coeffs)
K.<a> = NumberField(minpoly, embedding=minpoly.roots(ComplexField(200))[0][0])
P.<x,y,T> = K[]
q = (T^14+14*T^11+70*T^8+140*T^5+70*T^2) + (-3*a/10)*(T^10+10*T^7+30*T^4+20*T) \
    + a*(T^6+6*T^3+6) + (70-6*a)*T^2
F = (T^4+4*T-x).resultant(q-y, T)
R2.<x,y> = K[]; F = R2(F)
D = F.discriminant(y)
print(name, "a approx", CC(a), " disc pattern:", sorted((f.degree(),m) for f,m in D.factor()))
from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
bm = braid_monodromy(F)[0]
save(bm, "bm_%s.sobj" % name)
print(name, "braids:", len(bm), " expsums:", sorted(b.exponent_sum() for b in bm), " t=%.1f"%(time.time()-t0))
G = fundamental_group_from_braid_mon(bm, projective=False)
G = G.simplified()
print(name, "G:", G, " abelian inv:", G.abelian_invariants(), " t=%.1f"%(time.time()-t0))
