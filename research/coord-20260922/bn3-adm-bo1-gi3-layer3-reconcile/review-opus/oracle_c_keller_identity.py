# Oracle C (positive control on a GENUINE Keller pair, pure Python Fractions):
# check the reviewed identity q_(-r-n)' = (kappa n/r) v_n/B with v_n the
# REVERSION coefficient t=sum v_n Z^-n, and test bo1's forward coefficient.
# Automorphism Y=y+x+x^2, P=x+Y^3+Y^2, Q=Y, J_xy(P,Q)=1 (checked by hand:
# dP^dQ=dx^dY=dx^dy).  Chart m=1: t=xy, B=x^2y, x=B/t, y=t^2/B,
# dt^dB=-B dx^dy  =>  P_t Q_B-P_B Q_t=-1/B, kappa=1, r=6, a=B^6, u=B.
from fractions import Fraction as F
from collections import defaultdict
M = 13
def lp_add(a, b, c=F(1)):
    d = defaultdict(F, a)
    for e, x in b.items(): d[e] += c*x
    return {e: x for e, x in d.items() if x}
def lp_mul(a, b):
    d = defaultdict(F)
    for e1, x1 in a.items():
        for e2, x2 in b.items(): d[e1+e2] += x1*x2
    return {e: x for e, x in d.items() if x}
def s_mul(A, C):
    D = [{} for _ in range(M)]
    for i, ai in enumerate(A):
        if ai:
            for k in range(M-i):
                if C[k]: D[i+k] = lp_add(D[i+k], lp_mul(ai, C[k]))
    return D
def s_pow1p(X, al):  # (1+X)^al, X[0]=0
    out = [{0: F(1)}]+[{} for _ in range(M-1)]; term = list(out); c = F(1)
    for k in range(1, M):
        c = c*(al-k+1)/k; term = s_mul(term, X)
        out = [lp_add(o, s_, c) for o, s_ in zip(out, term)]
    return out
# P in chart: x=B t^-1; Y = t^2/B + B t^-1 + B^2 t^-2.  Build P as {t_exp: laurent}
Yt = {2: {-1: F(1)}, -1: {1: F(1)}, -2: {2: F(1)}}
def tmul(a, b):
    d = {}
    for e1, x1 in a.items():
        for e2, x2 in b.items(): d[e1+e2] = lp_add(d.get(e1+e2, {}), lp_mul(x1, x2))
    return d
Y2 = tmul(Yt, Yt); Y3 = tmul(Y2, Yt)
Pt = {}
for part in (Y3, Y2, {-1: {1: F(1)}}):
    for e, x in part.items(): Pt[e] = lp_add(Pt.get(e, {}), x)
a = Pt[-6]; assert a == {6: F(1)}
p = [{e-6: x for e, x in Pt.get(k-6, {}).items()} for k in range(M)]  # p_k = layer/B^6
print("p1 =", p[1], " p2 =", p[2])
u = {1: F(1)}
T = [{}, u]+[{} for _ in range(M-2)]
for _ in range(M):
    X = [{} for _ in range(M)]; Tk = [{0: F(1)}]+[{} for _ in range(M-1)]
    for k in range(1, M):
        Tk = s_mul(Tk, T)
        if p[k]: X = [lp_add(xx, lp_mul(p[k], tk)) for xx, tk in zip(X, Tk)]
    R = s_pow1p(X, F(1, 6)); T = [{}]+[lp_mul(u, rr) for rr in R[:M-1]]
v = T
print("v1 =", v[1], " v2 =", v[2], " v3 =", v[3])
# Q = t^2/B + B t^-1 + B^2 t^-2 with t = B W (1+s)
s = [{}]+[lp_mul(v[k+1], {-1: F(1)}) for k in range(1, M-1)]+[{}]
tinv, tinv2, t2 = s_pow1p(s, F(-1)), s_pow1p(s, F(-2)), s_mul(T, T)
Qc = defaultdict(dict)
for i, c in enumerate(tinv2): Qc[i-2] = lp_add(Qc[i-2], c)          # B^2/B^2
for i, c in enumerate(tinv): Qc[i-1] = lp_add(Qc[i-1], c)           # B/B
for i, c in enumerate(t2): Qc[i] = lp_add(Qc[i], lp_mul(c, {-1: F(1)}))
dB = lambda L: {e-1: e*x for e, x in L.items() if e != 0}
for n in (1, 2, 3):
    lhs = dB(Qc[6+n]); rhs = {e-1: F(n, 6)*x for e, x in v[n].items()}
    print(f"n={n}: q'={lhs}  (n/6)v_n/B={rhs}  equal={lhs == rhs}")
inv = lambda L: {-e: 1/x for e, x in L.items()} if len(L) == 1 else None
bo1 = lp_mul(u, lp_add({e: x/6 for e, x in p[2].items()}, lp_mul(p[1], p[1]), F(-5, 72)))
print("bo1 'v3' =", bo1, "; equals v3?", bo1 == v[3],
      "; residue of bo1/B at B=0 =", bo1.get(0, 0), "; of v3/B =", v[3].get(0, 0))
