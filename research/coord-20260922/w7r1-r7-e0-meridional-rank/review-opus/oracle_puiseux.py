#!/usr/bin/env python3
"""Reviewer oracle (different code path from nn_d.py): Puiseux characteristic of
the branch at infinity + Enriques/Euclid multiplicity sequence of its minimal
good resolution; d = 3n - 1 - sum m_P (valid when sum m_P > n, so the line at
infinity is separated before the last centre)."""
from fractions import Fraction as Fr
from math import gcd
import sys

def smul(a, b, N):
    r = [Fr(0)]*N
    for i in range(N):
        if a[i]:
            for j in range(N-i):
                if b[j]:
                    r[i+j] += a[i]*b[j]
    return r

def sinv(a, N):
    r = [Fr(0)]*N; r[0] = 1/a[0]
    for k in range(1, N):
        r[k] = -sum(a[j]*r[k-j] for j in range(1, k+1)) / a[0]
    return r

def spow_unit(a, e, N):  # a[0]=1, a^e by J.C.P. Miller recurrence
    r = [Fr(0)]*N; r[0] = Fr(1)
    for k in range(1, N):
        r[k] = sum((e*j - (k-j))*a[j]*r[k-j] for j in range(1, k+1)) / k
    return r

def compose(f, g, N):  # f(g(w)), g[0]=0
    r = [Fr(0)]*N; p = [Fr(1)] + [Fr(0)]*(N-1)
    for i in range(N):
        if i:
            p = smul(p, g, N)
        if f[i]:
            r = [r[k] + f[i]*p[k] for k in range(N)]
    return r

def germ(pc, qc, N):
    """x, y Laurent polys in t (dict exp->coeff); deg q > deg p. Series in s=1/t."""
    dp, dq = max(pc), max(qc)
    P = [Fr(0)]*N; Q = [Fr(0)]*N
    for e, c in pc.items():
        if dp-e < N: P[dp-e] += Fr(c)
    for e, c in qc.items():
        if dq-e < N: Q[dq-e] += Fr(c)
    iQ = sinv(Q, N)          # 1/q = s^dq * iQ ; p/q = s^(dq-dp) * P*iQ
    return smul(P, iQ, N), dq-dp, iQ, dq   # X = s^A * U, Z = s^n * V

def char_exponents(pc, qc, N=120):
    U, A, V, n = germ(pc, qc, N)
    c = U[0]; Un = [u/c for u in U]            # X = c * (s*v)^A, v = Un^(1/A)
    v = spow_unit(Un, Fr(1, A), N)
    # w = s*v(s); invert: s = w*h(w), h = 1/v(s(w)); fixed point iteration
    h = [Fr(1)] + [Fr(0)]*(N-1)
    for _ in range(N):
        sw = [Fr(0)] + h[:N-1]
        hn = sinv(compose(v, sw, N), N)
        if hn == h: break
        h = hn
    sw = [Fr(0)] + h[:N-1]
    Zw = compose(V, sw, N)                      # Z = s^n V(s) = w^n h^n V
    Zw = smul(spow_unit([x/h[0] for x in h], Fr(n), N), Zw, N)
    exps = [n + i for i in range(N - n) if Zw[i] != 0] if False else \
           [n + i for i in range(N) if Zw[i] != 0 and n + i < N]
    beta, e = [], A
    for ex in exps:
        if ex % e:
            beta.append(ex); e = gcd(e, ex)
            if e == 1: break
    assert e == 1, "truncation too low"
    return A, n, beta

def enriques(A, beta):
    seq, prev, e = [], 0, A
    for b in beta:
        a, r = b - prev, e
        while r:
            q, rr = divmod(a, r); seq += [r]*q; a, r = r, rr
        e = a; prev = b
    return seq

def d_of(pc, qc, N=120):
    A, n, beta = char_exponents(pc, qc, N)
    seq = enriques(A, beta)
    assert sum(seq) > n
    return 3*n - 1 - sum(seq), A, beta, seq

if __name__ == "__main__":
    p = {6: 1, 2: -2}; q = {9: 2, 6: 1, 5: -6, 2: -2, 1: 3}
    d, A, b, seq = d_of(p, q, 60)
    print("exact (6,9) member: local char", (A, b), "sum", sum(seq), "delta", sum(m*(m-1)//2 for m in seq), "d", d)
    for m, k in [(3, 3), (5, 3), (7, 3), (5, 5), (3, 5), (11, 3)]:
        N = 3*k*m + 10
        d, A, b, seq = d_of({2*m: 1}, {k*m: 1, 2-k*m: 1}, N)
        print("model m=%d k=%d local char" % (m, k), (A, b), "sum", sum(seq), "d", d, "2+m(2-k)", 2+m*(2-k))
