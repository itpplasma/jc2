# k38_fg.sage : timing control — the torsion lane's exact call (Curve(F).fundamental_group()) on the normalized (3,8) member
import time
S.<xi> = QQ[]
p = 4*xi^3 - 3*xi; q = 16*xi^8 - 32*xi^7 + 8*xi^5 + 14*xi^4 - 8*xi^2 + xi
Rr.<u,v> = QQ[]; T.<uu,vv,x> = QQ[]
F = Rr((uu - p(x)).resultant(vv - q(x), x)(u, v, 0))
print("deg F", F.degree(), "deg_v", F.degree(v), "lc_v", F.coefficient({v: F.degree(v)}))
C = Curve(F); t0 = time.time()
G = C.fundamental_group(simplified=False)
print(f"fundamental_group(simplified=False): {G.ngens()} gens {len(G.relations())} rels, {time.time()-t0:.0f}s")
print(G.relations())
