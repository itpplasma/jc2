"""Special-infinity birational (4,10) curves with a finite (2,N) cusp, exact over Q (truncated series).
p = t^2 + A t^3 + B t^4, q = sum_{k=1..10} c_k t^k.  Route 1 (conditions): sigma = involution with
p(sigma(t)) = p(t), sigma = -t + ... (Newton); require q - q o sigma = O(t^N); special infinity: the
coefficient of u^{-9} in q, u = p^{-1/4}, vanishes.  Route 2 (independent check): s = t sqrt(1+At+Bt^2),
invert to t(s), expand q(t(s)); the (2,N) type means odd s-coefficients below N vanish, d_N != 0.
Birationality: gcd(p(t)-p(t0), q(t)-q(t0)) = t - t0.  Usage: cusp410.py N seed"""
import sys, random
from fractions import Fraction as Fr
import sympy as sp
N = int(sys.argv[1]); random.seed(int(sys.argv[2])); L = N + 3
def mul(a, b):
    r = [Fr(0)] * L
    for i, ai in enumerate(a):
        if ai:
            for j in range(L - i): r[i + j] += ai * b[j]
    return r
def pw(a, k):
    r = [Fr(1)] + [Fr(0)] * (L - 1)
    for _ in range(k): r = mul(r, a)
    return r
def comp(poly, a):  # poly: list of coefficients (index = degree), a: series with a[0]=0
    r = [Fr(0)] * L; pk = [Fr(1)] + [Fr(0)] * (L - 1)
    for k, ck in enumerate(poly):
        if k: pk = mul(pk, a)
        if ck: r = [ri + ck * pi for ri, pi in zip(r, pk)]
    return r
def binom_series(a, alpha):  # (1 + a)^alpha, a[0] = 0
    r = [Fr(0)] * L; term = [Fr(1)] + [Fr(0)] * (L - 1); coef = Fr(1)
    for k in range(L):
        r = [ri + coef * ti for ri, ti in zip(r, term)]
        term = mul(term, a); coef = coef * (alpha - k) / (k + 1)
    return r
A = Fr(random.randint(1, 9), random.randint(1, 9)); B = Fr(random.randint(1, 9), random.randint(2, 9))
P = [0, 0, Fr(1), A, B]
# Route 1: sigma via fixed point: p(sigma)=p(t), sigma = -t*(1+A sigma+B sigma^2)^(-1/2)*(1+At+Bt^2)^(1/2)
tser = [Fr(0), Fr(1)] + [Fr(0)] * (L - 2)
sig = [Fr(0), Fr(-1)] + [Fr(0)] * (L - 2)
rt = binom_series([Fr(0), A, B] + [Fr(0)] * (L - 3), Fr(1, 2))
for _ in range(L + 2):
    inner = [x + y for x, y in zip([A * v for v in sig], [B * v for v in mul(sig, sig)])]
    sig = [-v for v in mul(mul(tser, rt), binom_series(inner, Fr(-1, 2)))]
assert comp(P, sig)[:L] == comp(P, tser)[:L], "sigma check"
rows = []
for n in range(1, N):
    rows.append([comp([0] * k + [1], sig)[n] - (1 if n == k else 0) for k in range(1, 11)])
# special infinity: T = 1/t, v = T*(1 + (A/B) T + T^2/B)^(-1/4); invert T(v); q = sum c_k T^-k;
# q * v^10 = sum c_k (v/T)^k v^(10-k); coefficient of v^1 = coefficient of u^-9 up to a unit
w = [Fr(0), A / B, 1 / B] + [Fr(0)] * (L - 3)
Tv = tser[:]
for _ in range(L + 2):
    Tv = mul(tser, binom_series(comp(w, Tv), Fr(1, 4)))
ratio = [Tv[i + 1] for i in range(L - 1)] + [Fr(0)]           # T/v
inv = binom_series([Fr(0)] + ratio[1:], Fr(-1))                  # v/T (ratio[0]=1)
qinf = [[Fr(0)] * L for _ in range(10)]
row_inf = []
for k in range(1, 11):
    ser = mul(pw(inv, k), [Fr(0)] * (10 - k) + [Fr(1)] + [Fr(0)] * (L - 11 + k))
    qinf[k - 1] = ser
row_inf = [qinf[k - 1][1] for k in range(1, 11)]
M = sp.Matrix([[sp.Rational(x.numerator, x.denominator) for x in r] for r in rows + [row_inf]])
ns = M.nullspace()
print(f"N={N} A={A} B={B} conditions={M.rows} rank={M.rank()} nullity={len(ns)}")
cs = [sp.Rational(0)] * 10
for v in ns:
    lam = sp.Rational(random.randint(1, 9), random.randint(1, 4))
    cs = [ci + lam * vi for ci, vi in zip(cs, v)]
t = sp.symbols('t'); p = t**2 + sp.Rational(A.numerator, A.denominator)*t**3 + sp.Rational(B.numerator, B.denominator)*t**4
q = sum(cs[k - 1] * t**k for k in range(1, 11))
print("deg q =", sp.degree(q, t), " q =", q)
t0 = sp.Rational(3, 7)
print("birationality gcd:", sp.factor(sp.gcd(sp.expand(p - p.subs(t, t0)), sp.expand(q - q.subs(t, t0)))))
# Route 2: t(s) with s = t*sqrt(1+At+Bt^2); invert
ts = tser[:]
for _ in range(L + 2):
    ts = mul(tser, binom_series(comp([0, A, B], ts), Fr(-1, 2)))
qc = [Fr(int(sp.numer(c)), int(sp.denom(c))) for c in [0] + cs]
qs = comp(qc, ts)
odd = [(k, qs[k]) for k in range(1, L, 2) if qs[k] != 0]
print("route 2: first nonzero odd s-coefficient at s^%d" % odd[0][0] if odd else "route 2: no odd term in range")
qi = [sum(qc[k] * qinf[k - 1][j] for k in range(1, 11)) for j in range(L)]
oi = [j for j in range(1, min(L, 20), 2) if qi[j] != 0]
print("first odd infinity exponent kappa =", oi[0] if oi else None, "-> a_2 =", 20 - oi[0] if oi else None)
if len(sys.argv) > 3:
    print("M*cs =", list(M * sp.Matrix(cs)))
    r1 = [sum(qc[k] * (comp([0] * k + [1], sig)[n] - (1 if n == k else 0)) for k in range(1, 11)) for n in range(L)]
    print("route1 residual q o sigma - q coefficients:", [str(x) for x in r1[:N + 1]])
    print("qs:", [str(x) for x in qs[:N + 1]])
