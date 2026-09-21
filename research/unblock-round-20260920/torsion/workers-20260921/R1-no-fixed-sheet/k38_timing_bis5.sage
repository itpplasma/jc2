import time, sys, signal
from sage.schemes.curves.zariski_vankampen import conjugate_positive_form
S.<xi> = QQ[]
p = 4*xi^3 - 3*xi; q = 16*xi^8 - 32*xi^7 + 8*xi^5 + 14*xi^4 - 8*xi^2 + xi
Rr.<u,v> = QQ[]; T.<uu,vv,x> = QQ[]
F1 = Rr((uu - p(x)).resultant(vv - q(x), x)(u, v, 0))
C = Curve(F1); bm = C.braid_monodromy(); n = 3
B = BraidGroup(n); FG = FreeGroup(n)
def alarm(sec):
    def h(s, f): raise TimeoutError()
    signal.signal(signal.SIGALRM, h); signal.alarm(sec)
for i, b in enumerate(bm):
    cpf = conjugate_positive_form(b)
    for alpha, glist in cpf:
        gam = prod(glist) if glist else B.one()
        print(i, "gamma len", len(gam.Tietze()), "alpha", alpha, flush=True)
        t0 = time.time()
        try:
            alarm(20); Xg = [FG.gen(a - 1) * gam^-1 for a in range(1, n+1)]; signal.alarm(0)
            print("   X via gamma^-1: lengths", [len(xg.Tietze()) for xg in Xg], f"{time.time()-t0:.1f}s", flush=True)
        except TimeoutError:
            print("   X via gamma^-1: TIMEOUT 20s", flush=True)
    t0 = time.time()
    try:
        alarm(20); ws = [FG.gen(j) * b for j in range(n)]; signal.alarm(0)
        print("   g_j * b: lengths", [len(w.Tietze()) for w in ws], f"{time.time()-t0:.1f}s", flush=True)
    except TimeoutError:
        print("   g_j * b: TIMEOUT 20s", flush=True)
