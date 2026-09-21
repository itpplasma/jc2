# psl3.py -- n = 3 reduction: B_3 -> SL(2,Z), factors as parabolics P_v^k (v primitive slope vector),
# Hurwitz moves on slope tuples, cleanliness of the two cusp slopes = |det| == 1 (Farey neighbours).
import sys, math
from math import gcd
S = {1: ((1, 1), (0, 1)), 2: ((1, 0), (-1, 1))}
def mm(A, B):
    return ((A[0][0]*B[0][0]+A[0][1]*B[1][0], A[0][0]*B[0][1]+A[0][1]*B[1][1]),
            (A[1][0]*B[0][0]+A[1][1]*B[1][0], A[1][0]*B[0][1]+A[1][1]*B[1][1]))
def minv(A):
    return ((A[1][1], -A[0][1]), (-A[1][0], A[0][0]))
I = ((1, 0), (0, 1))
def braid_mat(word):
    M = I
    for a in word:
        M = mm(M, S[abs(a)] if a > 0 else minv(S[abs(a)]))
    return M
def P(v, k=1):
    a, b = v
    return ((1 - k*a*b, k*a*a), (-k*b*b, 1 + k*a*b))
def slope_of(M):
    """if M = P_v^k (k>0) return (v, k) with v primitive, v normalised (first nonzero coordinate > 0)."""
    if M[0][0] + M[1][1] != 2:
        return None
    N = ((M[0][0]-1, M[0][1]), (M[1][0], M[1][1]-1))
    # N = k * [[-ab, a^2],[-b^2, ab]]
    a2, b2 = N[0][1], -N[1][0]
    if a2 < 0 or b2 < 0:
        return None
    k = gcd(gcd(abs(a2), abs(b2)), abs(N[0][0]))
    if k == 0:
        return None
    # find a, b with k a^2 = a2, k b^2 = b2, -k a b = N[0][0]
    for kk in sorted([d for d in range(1, k+1) if k % d == 0], reverse=True):
        aa, bb = a2 // kk, b2 // kk
        ra, rb = math.isqrt(aa), math.isqrt(bb)
        if ra*ra == aa and rb*rb == bb and aa*kk == a2 and bb*kk == b2:
            for sa in (1, -1):
                a, b = sa*ra, rb
                if -kk*a*b == N[0][0]:
                    if a < 0 or (a == 0 and b < 0): a, b = -a, -b
                    return ((a, b), kk)
    return None
def apply(M, v):
    return (M[0][0]*v[0]+M[0][1]*v[1], M[1][0]*v[0]+M[1][1]*v[1])
def norm(v):
    a, b = v
    g = gcd(abs(a), abs(b)); a //= g; b //= g
    if a < 0 or (a == 0 and b < 0): a, b = -a, -b
    return (a, b)
def det(v, w):
    return v[0]*w[1] - v[1]*w[0]
def hurwitz(tup, pos, sign):
    """tup: list of (v, k). sign=+1: (a,b)->(b, b^-1 a b): slope of a becomes B^-1 v_a."""
    t = list(tup)
    (va, ka), (vb, kb) = t[pos], t[pos+1]
    if sign > 0:
        t[pos], t[pos+1] = (vb, kb), (norm(apply(minv(P(vb, kb)), va)), ka)
    else:
        t[pos], t[pos+1] = (norm(apply(P(va, ka), vb)), kb), (va, ka)
    return tuple(t)
def product(tup):
    M = I
    for v, k in tup:
        M = mm(M, P(v, k))
    return M
def clean(tup):
    c = [v for v, k in tup if k == 3]
    return abs(det(c[0], c[1])) == 1
def height(tup):
    return max(abs(x) for v, k in tup for x in v)
