# Implementation 1: constructive, from arXiv:1708.07936v1 Prop 3.2 + Def 3.3 (p.20-22)
# Given a final corner A = (a<>l, b) and k in I(A), build the (m,n)-family via the
# Bezout construction described immediately after Prop 3.2 (p.21) and the m'/n' -> m/n
# adjustment rule right after Def 3.3 (p.22).
from fractions import Fraction
from math import gcd

def bezout(b, c):
    # find integer M,N with N minimal >=1 s.t. M*b - N*c == 1  (b,c coprime, c>0)
    # extended gcd of b, c
    old_r, r = b, c
    old_s, s = 1, 0
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
    # old_r == gcd(b,c) == 1 (assumed), old_s*b + t*c = 1 for some t
    assert old_r == 1, (b, c, old_r)
    M0 = old_s
    t = (1 - M0 * b) // c
    N0 = -t
    # general solution M = M0 + j*c, N = N0 + j*b ; want minimal N>=1
    if N0 >= 1:
        j = 0
        while N0 - b >= 1:
            N0 -= b; M0 -= c
        # step forward if N0<1
    while N0 < 1:
        N0 += b; M0 += c
    while N0 - b >= 1:
        N0 -= b; M0 -= c
    return M0, N0

def mn_family(a, l, b, k, jmax=6):
    """Return list of (m,n) for j=0..jmax-1 from the k-th (m,n)-family of final corner
    A=(a<>l,b), equation (3.17): (m+n)*b*k - n*(b*l-a) = k, ek=gcd(k,bl-a)."""
    bl_a = b*l - a
    ek = gcd(k, bl_a)
    c = bl_a // ek
    assert gcd(b, c) == 1, "admissibility gcd(b,(bl-a)/ek)=1 fails"
    Mk, Nk = bezout(b, c)
    # m'_{k,j} = Mk + j*c - (Nk+j*b)*k/ek ; n'_{k,j} = (Nk+j*b)*k/ek
    def mp(j):
        return Mk + j*c - (Nk + j*b)*k//ek
    def npr(j):
        return (Nk + j*b)*k//ek
    m0p, n0p = mp(0), npr(0)
    shift = 0 if (m0p > 1 and n0p > 1) else 1
    out = []
    for j in range(jmax):
        m = mp(j+shift); n = npr(j+shift)
        out.append((m, n, gcd(m, n)))
    return out

if __name__ == "__main__":
    # G16 row F1: A1 = (7 <> 4, 3), k = 1
    fam = mn_family(a=7, l=4, b=3, k=1, jmax=6)
    print("A1=(7|4,3), k=1 -> (m,n,gcd) for j=0..5:")
    for j, (m, n, g) in enumerate(fam):
        print(f"  j={j}: m={m} n={n} gcd={g}  expected m=2j+3={2*j+3} n=3j+4={3*j+4}")
    ok = all(m == 2*j+3 and n == 3*j+4 and g == 1 for j, (m, n, g) in enumerate(fam))
    print("MATCHES PRINTED FAMILY (2j+3,3j+4) FOR ALL j:", ok)
