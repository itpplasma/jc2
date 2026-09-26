# pi_1(A^2 \ C) for the family member (s,m,k) (x-projection, fibre B_4) by sirocco braid monodromy.
# Usage: sage pi1_at.sage s m k   (rationals). Saves braids to bm_<s>_<m>_<k>.sobj for the independent oracle.
import sys, time
from sage.schemes.curves.zariski_vankampen import braid_monodromy, fundamental_group_from_braid_mon
sv, mv, kv = [QQ(a) for a in sys.argv[1:4]]; tag = "_".join(a.replace("/","o").replace("-","n") for a in sys.argv[1:4])
E = load('E_factors.sobj'); Cr = E[0].parent()
print("E values at sample:", [e(sv,mv,kv,0) for e in E if e.degree(Cr.gens()[3])==0])
R.<T> = QQ[]
p = T^4 + (-2*sv^2 + 2*mv)*T^2 + 4*sv*mv*T
q = T^6 + (-2*sv^3 + 4*sv*mv + kv/3)*T^3 + (3*sv^2*mv - 3*mv^2 - sv*kv/2)*T^2 + mv*kv*T
g = gcd(p.derivative(), q.derivative()); print("gcd(p',q') =", g, " disc of gcd:", g.discriminant())
P.<x,y> = QQ[]; S3.<X,Y,TT> = QQ[]
F = P((p(TT) - X).resultant(q(TT) - Y, TT)(x, y, 0))
D = F.discriminant(y); print("disc pattern (deg,mult):", sorted((f.degree(),e) for f,e in D.factor()), "deg", D.degree(), "distinct roots", sum(f.degree() for f,e in D.factor()))
t0=time.time(); bm = braid_monodromy(F)[0]; save(bm, "bm_%s.sobj" % tag)
print("braids:", len(bm), "expsums:", sorted(b.exponent_sum() for b in bm), "t=%.1f"%(time.time()-t0))
G = fundamental_group_from_braid_mon(bm, projective=False).simplified()
print("G:", G, " abelian inv:", G.abelian_invariants(), " t=%.1f"%(time.time()-t0))
