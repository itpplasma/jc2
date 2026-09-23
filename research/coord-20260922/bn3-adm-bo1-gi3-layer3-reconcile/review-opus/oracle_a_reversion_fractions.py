# Oracle A (no sympy): exact power-series reversion over Q at random rational
# (u,p1,p2,p3). Z = (u/t)(1+p1 t+p2 t^2+p3 t^3)^(1/6); W=1/Z; solve t(W) by
# fixed point t = W*u*(1+p1 t+...)^(1/6) truncated, compare with closed forms.
from fractions import Fraction as F
import random
N = 5  # truncation order in W
def mul(A, Bs):
    C = [F(0)]*N
    for i, x in enumerate(A):
        if x:
            for j, y in enumerate(Bs):
                if i+j < N: C[i+j] += x*y
    return C
def binom_pow(X, alpha):
    # (1+X)^alpha for series X with X[0]=0, truncated
    out = [F(0)]*N; out[0] = F(1); term = [F(1)]+[F(0)]*(N-1); c = F(1)
    for k in range(1, N):
        c = c*(alpha-(k-1))/k; term = mul(term, X)
        out = [o+c*s for o, s in zip(out, term)]
    return out
random.seed(7)
for trial in range(5):
    u, p1, p2, p3 = [F(random.randint(-9, 9), random.randint(1, 7)) for _ in range(4)]
    t = [F(0)]*N
    for _ in range(N+1):
        t2 = mul(t, t); t3 = mul(t2, t)
        X = [p1*a+p2*b+p3*c for a, b, c in zip(t, t2, t3)]
        R = binom_pow(X, F(1, 6))
        t = [F(0)] + [u*x for x in R[:N-1]]   # t = u*W*R(t)
    v3 = t[3]
    gi3 = u**3*(p2/6 - p1**2/24)
    bo1 = u*(p2/6 - F(5, 72)*p1**2)
    fwd = [F(0)]*N  # forward coefficient of t^1 in Z: u*[T^2](1+pT..)^(1/6)
    print(trial, "v3==GI3:", v3 == gi3, " v3==bo1:", v3 == bo1,
          " v2==u^2p1/6:", t[2] == u**2*p1/6)
