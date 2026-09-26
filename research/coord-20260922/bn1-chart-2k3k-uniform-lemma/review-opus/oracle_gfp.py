"""Independent reviewer oracle (no sympy): GF(P) linear algebra on coefficient arrays.
Forms of degree n are lists f[i] = coeff of x^i y^(n-i).  For random root data
S = x^e prod (y-u_i x)^m_i (u_i random mod P, plus hyperplane-tuned T3 points),
decide solvability and kernel of  J(S,rho) = x S^2  (rho degree k+3) and of
J(S,L) = k x S (L cubic), and compare with the reviewer's own re-derivation
of the rule (written from the ODE g'+g*sum lam_i/(u-u_i)=1, not copied)."""
import random, itertools
from math import gcd
from functools import reduce
P = 1000003
def mul(f, g):
    h = [0]*(len(f)+len(g)-1)
    for i, a in enumerate(f):
        if a:
            for j, b in enumerate(g):
                h[i+j] = (h[i+j] + a*b) % P
    return h
def dx(f):  # deg n -> n-1 ; x^i y^(n-i) -> i x^(i-1) y^(n-i)
    return [(i*f[i]) % P for i in range(1, len(f))]
def dy(f):
    n = len(f)-1
    return [((n-i)*f[i]) % P for i in range(0, n)]
def jac(f, g):
    a, b = mul(dx(f), dy(g)), mul(dy(f), dx(g))
    return [(s-t) % P for s, t in zip(a, b)]
def rank_solve(cols, rhs):
    """cols: list of column vectors; return (rank(M), rank([M|rhs]))"""
    n = len(rhs); M = [[c[r] for c in cols] + [rhs[r]] for r in range(n)]
    def rk(ncol):
        A = [row[:ncol] for row in M]; r = 0
        for c in range(ncol):
            piv = next((i for i in range(r, n) if A[i][c]), None)
            if piv is None: continue
            A[r], A[piv] = A[piv], A[r]; inv = pow(A[r][c], P-2, P)
            A[r] = [v*inv % P for v in A[r]]
            for i in range(n):
                if i != r and A[i][c]:
                    t = A[i][c]; A[i] = [(v - t*w) % P for v, w in zip(A[i], A[r])]
            r += 1
        return r
    return rk(len(cols)), rk(len(cols)+1)
def test(S, k, deg, rhs):
    cols = []
    for i in range(deg+1):
        b = [0]*(deg+1); b[i] = 1; cols.append(jac(S, b))
    r0, r1 = rank_solve(cols, rhs)
    return r0 == r1, deg+1-r0
def rule(k, e, us, ms):  # reviewer's own derivation
    N = len(us); lam1 = [k - 3*m for m in ms]   # k*(1+lam_i)
    if e + N < 2: return False
    if e == 0:
        if N == 2: return all(v != 0 for v in lam1)
        if N == 3:
            return all(v != 0 for v in lam1) and sum(v*u for v, u in zip(lam1, us)) % P == 0
        return False
    ok = False
    if N == 1 and k - 3*ms[0] != 0: ok = True          # d=1
    if 3*e == k and N == 1: ok = True                   # d=2, N=1
    if 3*e == k and N == 2 and all(v != 0 for v in lam1): ok = True  # d=2, N=2
    return ok
random.seed(7); tot = bad = solv = badL = 0
for k in range(2, 11):
    for e in range(0, k+1):
        for N in range(0, 6):
            for ms in itertools.combinations_with_replacement(range(1, k+1), N):
                if e + sum(ms) != k or reduce(gcd, [e]+list(ms)) != 1 or e+N < 2: continue
                trials = [random.sample(range(1, P), N)]
                if N == 3 and (k-3*ms[2]) % P:
                    u1, u2 = random.sample(range(1, P), 2)
                    u3 = (-(k-3*ms[0])*u1 - (k-3*ms[1])*u2) * pow(k-3*ms[2], P-2, P) % P
                    trials.append([u1, u2, u3])
                for us in trials:
                    if len(set(us)) < N: continue
                    S = [0]*e + [1]
                    for u, m in zip(us, ms):
                        for _ in range(m): S = mul(S, [1, (-u) % P])
                    xS2 = [0] + mul(S, S)
                    s1, ker = test(S, k, k+3, xS2)
                    xS = [0] + [(k*v) % P for v in S]
                    sL, _ = test(S, k, 3, xS)
                    rl = rule(k, e, us, ms); tot += 1; solv += s1
                    if s1 != rl: bad += 1; print("DISAGREE", k, e, ms, us, s1, rl)
                    if s1 != sL: badL += 1; print("LF vs L-eq mismatch", k, e, ms)
                    exp_ker = 1 if k == 3 else 0
                    if ker != exp_ker: print("kernel", k, e, ms, ker)
# G44: S=y^3(y-a x)^8, k=11; closed form L=y(y-a x)(y-(13/11) a x) must give J(S,L)=const*x*S
a = 987654; th = 13*pow(11, P-2, P) % P; S = [1]
for u, m in ((0, 3), (a, 8)):
    for _ in range(m): S = mul(S, [1, (-u) % P])
L = mul(mul([0, 1][::-1], [1, (-a) % P]), [1, (-th*a) % P])
JL = jac(S, L); xS = [0] + S
c = JL[1]*pow(xS[1], P-2, P) % P if xS[1] else None
nz = [i for i in range(len(xS)) if xS[i]][0]; c = JL[nz]*pow(xS[nz], P-2, P) % P
print("G44 closed form J(S,L)==c*x*S:", all((JL[i]-c*xS[i]) % P == 0 for i in range(len(xS))), "c!=0:", c != 0,
      "LF solvable,kernel:", test(S, 11, 14, [0]+mul(S, S)))
print(f"shapes={tot} disagree={bad} solvable={solv} LF/L mismatch={badL}")
