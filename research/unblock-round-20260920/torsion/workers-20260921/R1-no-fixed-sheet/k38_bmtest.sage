import time
from sage.schemes.curves.zariski_vankampen import braid_monodromy
S.<xi> = QQ[]
p = 4*xi^3 - 3*xi; q = 16*xi^8 - 32*xi^7 + 8*xi^5 + 14*xi^4 - 8*xi^2 + xi
Rr.<u,v> = QQ[]; T.<uu,vv,x> = QQ[]
F1 = Rr((uu - p(x)).resultant(vv - q(x), x)(u, v, 0))
S2.<t> = QQ[]; p2 = S2(str(p).replace("xi","t")); q2 = S2(str(q).replace("xi","t"))
T2.<tt,xx,yy> = QQ[]
F2 = Rr((p2(tt) - xx).resultant(q2(tt) - yy, tt)(0, u, v))
print("F1 == F2:", F1 == F2, "  F1 == -F2:", F1 == -F2)
C = Curve(F1); t0 = time.time(); bm = C.braid_monodromy(); print(f"C.braid_monodromy(): {len(bm)} braids, {time.time()-t0:.1f}s")
t0 = time.time(); bm2 = braid_monodromy(F1); print(f"braid_monodromy(F1): {len(bm2[0])} braids, {time.time()-t0:.1f}s")
